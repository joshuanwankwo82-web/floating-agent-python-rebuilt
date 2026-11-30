"""Model adapters: one per wire dialect, each doing exactly ONE model call
per `complete()` -- the harness loop (loop.py) owns everything else.

  OpenAICompatAdapter  -- .../chat/completions with native `tools`:
                          Groq, Mistral, OpenAI, OpenRouter, DeepSeek, any
                          "+ Add Model" OpenAI-compatible connection
  GeminiAdapter        -- Gemini REST generateContent with function
                          declarations; nothing runs automatically
                          (the old SDK automatic-function-calling path is
                          gone)
  AnthropicAdapter     -- /v1/messages with native tool_use blocks

Every adapter also has a text mode for models with no function calling:
the tool list goes into the system prompt and calls come back as markup
(parsed by markup.extract_calls). A connection that refuses `tools` is
switched to text mode automatically and remembered for this session.

Adapters render the harness's canonical history (loop.History) into their
own message format, so a run can fail over between dialects mid-task and
the next model sees the work already done instead of starting again.
"""
from __future__ import annotations

import json
import re
import threading
import time
import uuid

CONNECTIVITY_ERROR_TAG = "🔌 No internet connection detected"

CONNECT_TIMEOUT_S = 10
READ_TIMEOUT_S = 90
RETRIES_PER_MODEL = 2
RETRY_BACKOFF_S = 1.5
MAX_RETRY_WAIT_S = 10

GROQ_BASE = "https://api.groq.com/openai/v1"
MISTRAL_BASE = "https://api.mistral.ai/v1"
GEMINI_BASE = "https://generativelanguage.googleapis.com/v1beta"

# (base_url-or-kind, model) -> True once a connection refused native tools
_TEXT_MODE_CACHE: dict = {}
_cache_lock = threading.Lock()


class Stopped(Exception):
    """The user pressed Stop while a model call was in flight."""


class ProviderError(Exception):
    """A model call failed. `kind` drives the loop's next move:
    auth|not_found|credits|rate_limit|quota|server|connectivity|timeout|
    tools_unsupported|context_overflow|media|bad_request|blocked|other."""

    def __init__(self, kind, detail="", status=None, retry_after=None):
        super().__init__(detail or kind)
        self.kind = kind
        self.detail = str(detail or "")
        self.status = status
        self.retry_after = retry_after

    def friendly(self, label: str) -> str:
        d = re.sub(r"\s+", " ", self.detail).strip()[:220]
        k = self.kind
        if k == "auth":
            return f"🔑 {label}: API key problem — check this entry's key in Settings → Keys & Connect."
        if k == "not_found":
            return (f"🔍 {label}: model not found or retired — edit or remove it in "
                    f"Settings → Keys & Connect." + (f" ({d})" if d else ""))
        if k == "credits":
            return f"💳 {label}: out of credits or quota" + (f" — {d}" if d else ".")
        if k == "quota":
            return (f"⏳ {label}: the free daily quota is used up — it resets later "
                    "(Gemini: midnight Pacific time).")
        if k == "rate_limit":
            wait = f" (~{int(self.retry_after)}s)" if self.retry_after else ""
            return f"⏳ {label} rate limit hit{wait}."
        if k == "server":
            return f"⚠️ {label}'s servers are having issues. Try again shortly."
        if k == "connectivity":
            return f"{CONNECTIVITY_ERROR_TAG} ({label})."
        if k == "timeout":
            return f"⏱ {label} took too long to answer."
        if k == "blocked":
            return f"🚫 {label} refused to answer this request" + (f": {d}" if d else ".")
        status = f"HTTP {self.status}" if self.status else "error"
        return f"⚠️ {label} {status}" + (f" — {d}" if d else ".")


_TOOLS_UNSUPPORTED_RE = re.compile(
    r"support(?:s|ing)? (?:for )?(?:tool|function)|tool[ _-]?(?:use|call(?:ing)?|choice)s? "
    r"(?:is |are )?not (?:supported|enabled|available)|function calling is not enabled|"
    r"does not support (?:tools|function)|no endpoints? found that supports? tool|"
    r"tools? (?:is|are) not supported|unrecognized request argument.{0,20}tools|"
    r"extra inputs are not permitted.{0,40}tool|unknown (?:field|parameter).{0,20}tool",
    re.IGNORECASE)
_CONTEXT_RE = re.compile(
    r"context[_ ]length|context window|maximum context|too many tokens|"
    r"prompt is too long|input is too long|reduce the length|max_tokens.*exceed|"
    r"exceeds? the (?:model'?s )?(?:maximum|limit)|request too large", re.IGNORECASE)
_MEDIA_RE = re.compile(r"image|vision|multimodal|modality|image_url|inline_?data|"
                       r"mime|attachment", re.IGNORECASE)
_CREDITS_RE = re.compile(r"credit|insufficient|balance|billing|payment|quota", re.IGNORECASE)
_DAILY_RE = re.compile(r"per ?day|daily|PerDay", re.IGNORECASE)


def classify_http(status: int, detail: str, headers=None) -> ProviderError:
    retry_after = None
    try:
        if headers and headers.get("retry-after"):
            retry_after = float(headers.get("retry-after"))
    except (TypeError, ValueError):
        retry_after = None
    m = re.search(r"retry(?:Delay| in| after)[\"':\s]*([\d.]+)\s*s", detail or "", re.I)
    if m and retry_after is None:
        try:
            retry_after = float(m.group(1))
        except ValueError:
            pass
    if status in (400, 404, 405, 422) and _TOOLS_UNSUPPORTED_RE.search(detail or ""):
        return ProviderError("tools_unsupported", detail, status)
    if status in (400, 413, 422) and _CONTEXT_RE.search(detail or ""):
        return ProviderError("context_overflow", detail, status)
    if status in (401, 403):
        if status == 403 and _CREDITS_RE.search(detail or "") and "key" not in (detail or "").lower():
            return ProviderError("credits", detail, status)
        return ProviderError("auth", detail, status)
    if status == 402:
        return ProviderError("credits", detail, status)
    if status == 404:
        return ProviderError("not_found", detail, status)
    if status == 429:
        if _DAILY_RE.search(detail or ""):
            return ProviderError("quota", detail, status, retry_after)
        if re.search(r"insufficient|credit|balance", detail or "", re.I):
            return ProviderError("credits", detail, status)
        return ProviderError("rate_limit", detail, status, retry_after)
    if status >= 500:
        return ProviderError("server", detail, status)
    if status in (400, 415, 422) and _MEDIA_RE.search(detail or ""):
        return ProviderError("media", detail, status)
    return ProviderError("bad_request" if status in (400, 422) else "other", detail, status)


def _http_detail(resp) -> str:
    try:
        body = resp.json()
    except Exception:  # noqa: BLE001
        return (resp.text or "").strip()[:600]
    if isinstance(body, list) and body:
        body = body[0]
    if isinstance(body, dict):
        err = body.get("error")
        if isinstance(err, dict):
            msg = err.get("message") or err.get("status") or ""
            meta = err.get("metadata") or {}
            raw = meta.get("raw") if isinstance(meta, dict) else ""
            details = json.dumps(err.get("details"))[:300] if err.get("details") else ""
            return " ".join(x for x in (str(msg), str(raw or ""), details) if x).strip()
        if isinstance(err, str):
            return err
        return str(body.get("message") or body.get("detail") or body)[:600]
    return str(body)[:600]


def new_call_id() -> str:
    """9 alphanumerics: the strictest format any provider demands (Mistral)."""
    return uuid.uuid4().hex[:9]


class ModelReply:
    def __init__(self, text="", calls=None, raw=None, usage=None, finish=""):
        self.text = text or ""
        self.calls = calls or []          # [(name, args_dict, provider_id)]
        self.raw = raw                    # provider-native assistant turn
        self.usage = usage or {}          # {"in": n, "out": n}
        self.finish = finish or ""


def post_json(url, payload, headers, timeout, stop_check=None):
    """requests.post on a helper thread so Stop interrupts the WAIT
    (the request itself is abandoned). Raises Stopped/ProviderError."""
    import requests  # noqa: PLC0415

    box = {}

    def _go():
        try:
            box["resp"] = requests.post(url, json=payload, headers=headers, timeout=timeout)
        except Exception as exc:  # noqa: BLE001
            box["exc"] = exc

    t = threading.Thread(target=_go, name="model-call", daemon=True)
    t.start()
    while t.is_alive():
        t.join(0.2)
        if stop_check is not None and t.is_alive():
            try:
                if stop_check():
                    raise Stopped()
            except Stopped:
                raise
            except Exception:  # noqa: BLE001
                pass
    if "exc" in box:
        exc = box["exc"]
        name = type(exc).__name__
        if name in ("ReadTimeout",):
            raise ProviderError("timeout", str(exc))
        if name in ("ConnectionError", "ConnectTimeout", "SSLError", "ProxyError") \
                or isinstance(exc, (OSError, ConnectionError)):
            raise ProviderError("connectivity", str(exc))
        raise ProviderError("other", f"{name}: {exc}")
    resp = box["resp"]
    if resp.status_code >= 400:
        raise classify_http(resp.status_code, _http_detail(resp), getattr(resp, "headers", None))
    try:
        return resp.json()
    except ValueError:
        raise ProviderError("other", (
            f"the provider answered with an empty or non-JSON body (HTTP "
            f"{resp.status_code}) -- check this entry's credits and base URL; "
            "the model itself never replied."), resp.status_code) from None


# ---------------------------------------------------------------------------
# Rendering helpers shared by the adapters
# ---------------------------------------------------------------------------

def _calls_as_markup(calls) -> str:
    return "\n".join(
        "<tool_call>" + json.dumps({"name": c.name, "arguments": c.args},
                                   ensure_ascii=False, default=str) + "</tool_call>"
        for c in calls)


def _results_as_text(step) -> str:
    lines = ["(Tool results -- these calls ran for real:)"]
    for c, r in zip(step.calls, step.results):
        lines.append(f"- {c.name}({json.dumps(c.args, ensure_ascii=False, default=str)[:300]}) "
                     f"-> [{r.status}] {r.for_model(step.result_cap)}")
    lines.append("Continue from these results: issue the next call(s) the same way, "
                 "or, if the task is done, reply with only the short closing message "
                 "for the user -- no tags, no markup.")
    return "\n".join(lines)


def tool_guide(specs) -> str:
    """The text-mode contract for models without function calling."""
    if not specs:
        return ""
    lines = []
    for s in specs:
        props = s.properties
        req = set(s.required)
        sig = ", ".join(p + ("" if p in req else "?") for p in props)
        desc = re.split(r"(?<=[.!?])\s", s.description, maxsplit=1)[0][:110]
        lines.append(f"- {s.name}({sig}): {desc}")
    return (
        "\n\n## How to use your tools (this connection has no built-in function calling)\n"
        "To use a tool, write the call on its own line in EXACTLY this form -- JSON "
        "inside the tags:\n"
        '<tool_call>{"name": "web_search", "arguments": {"query": "top airing anime"}}</tool_call>\n'
        "Several calls may follow each other, one per line. They run for real as soon "
        "as your message ends, and the results come back to you in the next message -- "
        "then issue the next step the same way until the task is done; finish with a "
        "short plain message for the user. Never just say you are doing something "
        "without the call that does it, never invent a result you haven't received, "
        "and don't use any other wrapping (no [[...]], no code fences, no special "
        "tokens) for tools. Parameters marked ? are optional.\nYour tools right now:\n"
        + "\n".join(lines))


class BaseAdapter:
    dialect = "base"

    def __init__(self, entry, read_timeout=READ_TIMEOUT_S):
        self.entry = entry or {}
        self.model = (self.entry.get("model") or "").strip()
        self.api_key = (self.entry.get("api_key") or "").strip()
        self.read_timeout = read_timeout
        self.entry_key = str(self.entry.get("id") or self.entry.get("name") or self.model)
        # Optional explicit output cap. None = the provider's own default
        # (what plain chat turns use). Act Script steps that carry whole
        # files inside one JSON reply set this so a gateway's small
        # default can't truncate the JSON mid-file.
        self.max_tokens = None

    # -- text mode memory ------------------------------------------------
    def _cache_key(self):
        return (self.dialect, (self.entry.get("base_url") or "").rstrip("/"), self.model)

    @property
    def text_mode(self) -> bool:
        with _cache_lock:
            return bool(_TEXT_MODE_CACHE.get(self._cache_key()))

    def use_text_mode(self):
        with _cache_lock:
            _TEXT_MODE_CACHE[self._cache_key()] = True

    def raw_key(self):
        return f"{self.dialect}:{self.entry_key}:{self.model}"

    # -- one call with retries on transient failures ---------------------
    def complete(self, system, history, specs, text_mode=False, stop_check=None,
                 tools_off=False):
        if not self.model:
            raise ProviderError("other", "this Settings entry has no model name — "
                                "add one in Settings → Keys & Connect.")
        last = None
        for attempt in range(RETRIES_PER_MODEL + 1):
            try:
                reply = self._call(system, history, specs, text_mode, stop_check, tools_off)
                self._meter(system, history, reply)
                return reply
            except ProviderError as exc:
                last = exc
                transient = exc.kind in ("server", "rate_limit") or (
                    exc.kind == "connectivity" and attempt == 0)
                if not transient or attempt >= RETRIES_PER_MODEL:
                    raise
                wait = exc.retry_after or RETRY_BACKOFF_S * (attempt + 1)
                _sleep(min(wait, MAX_RETRY_WAIT_S), stop_check)
        raise last  # pragma: no cover

    def _call(self, system, history, specs, text_mode, stop_check, tools_off):
        raise NotImplementedError

    def _meter(self, system, history, reply):
        """Count this reply in Settings → token usage (token_meter): the
        provider's own usage numbers when it sent them, else an estimate
        from the text. Never raises -- metering must not break a call."""
        try:
            import token_meter  # noqa: PLC0415
            used = reply.usage or {}
            if used.get("in") or used.get("out"):
                token_meter.record_entry(self.entry, self.model,
                                         input_tokens=int(used.get("in") or 0),
                                         output_tokens=int(used.get("out") or 0))
                return
            prompt = system + "".join(
                str(getattr(i, "content", "") or getattr(i, "text", "") or "")
                for i in getattr(history, "items", []))
            token_meter.record_entry(self.entry, self.model, prompt_text=prompt,
                                     reply_text=reply.text or "")
        except Exception:  # noqa: BLE001
            pass


def _sleep(seconds, stop_check):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if stop_check is not None:
            try:
                if stop_check():
                    raise Stopped()
            except Stopped:
                raise
            except Exception:  # noqa: BLE001
                pass
        time.sleep(min(0.2, max(0.0, end - time.monotonic())))


# ---------------------------------------------------------------------------
# OpenAI-compatible
# ---------------------------------------------------------------------------
class OpenAICompatAdapter(BaseAdapter):
    dialect = "openai"

    def __init__(self, entry, read_timeout=READ_TIMEOUT_S, base_url=None, flavor="openai"):
        super().__init__(entry, read_timeout)
        import provider_autodetect  # noqa: PLC0415
        self.flavor = flavor               # openai | groq | mistral
        self.base = (base_url or self.entry.get("base_url") or "").strip()
        self.url = provider_autodetect.chat_url(self.base, provider_autodetect.OPENAI_API_STYLE)
        self.headers = provider_autodetect.headers_for(
            provider_autodetect.OPENAI_API_STYLE, self.api_key)
        if "openrouter." in self.base:
            self.headers["X-Title"] = "Friday"

    def _cache_key(self):
        return (self.dialect, self.base.rstrip("/"), self.model)

    def _user_content(self, prompt):
        import chat_media  # noqa: PLC0415
        if not chat_media.has_media(prompt):
            return str(prompt or "") or " "
        if self.flavor == "mistral":
            return chat_media.mistral_user_content(prompt)
        return chat_media.openai_user_content(prompt)

    def render(self, system, history, text_mode):
        msgs = [{"role": "system", "content": system}] if system else []
        own = self.raw_key()
        for item in history.items:
            if item.kind == "user":
                msgs.append({"role": "user", "content": self._user_content(item.content)})
            elif item.kind in ("note", "summary"):
                if self.flavor == "mistral" and msgs and msgs[-1]["role"] == "tool":
                    msgs.append({"role": "assistant", "content": "(continuing)"})
                msgs.append({"role": "user", "content": item.content})
            elif item.kind == "step":
                step = item
                if text_mode or not step.calls:
                    content = step.text
                    if step.calls:
                        content = (content + "\n" if content else "") + _calls_as_markup(step.calls)
                    msgs.append({"role": "assistant", "content": content or "(no text)"})
                    if step.calls:
                        msgs.append({"role": "user", "content": _results_as_text(step)})
                    continue
                am = {"role": "assistant", "content": step.text or "",
                      "tool_calls": [{"id": c.id, "type": "function", "function": {
                          "name": c.name,
                          "arguments": json.dumps(c.args, ensure_ascii=False, default=str)}}
                          for c in step.calls]}
                extra = (step.raw or {}).get(own)
                if isinstance(extra, dict) and extra.get("reasoning_content"):
                    am["reasoning_content"] = extra["reasoning_content"]
                msgs.append(am)
                for c, r in zip(step.calls, step.results):
                    tm = {"role": "tool", "tool_call_id": c.id, "content": r.for_model(step.result_cap)}
                    if self.flavor in ("mistral", "groq"):
                        tm["name"] = c.name
                    msgs.append(tm)
        return msgs

    def _call(self, system, history, specs, text_mode, stop_check, tools_off):
        use_text = bool(specs) and not tools_off and (text_mode or self.text_mode)
        sys_text = system + (tool_guide(specs) if use_text else "")
        body = {"model": self.model, "messages": self.render(sys_text, history, use_text)}
        if self.max_tokens:
            body["max_tokens"] = self.max_tokens
        if specs and not use_text and not tools_off:
            body["tools"] = [s.openai_schema() for s in specs]
        data = post_json(self.url, body, self.headers,
                         (CONNECT_TIMEOUT_S, self.read_timeout), stop_check)
        if isinstance(data, dict) and data.get("error") and not data.get("choices"):
            err = data["error"]
            msg = err.get("message") if isinstance(err, dict) else str(err)
            code = err.get("code") if isinstance(err, dict) else None
            raise classify_http(int(code) if str(code).isdigit() else 400, str(msg))
        try:
            choice = data["choices"][0]
            msg = choice.get("message") or {}
        except (KeyError, IndexError, TypeError):
            raise ProviderError("other", "the reply had no choices") from None
        content = msg.get("content")
        if isinstance(content, list):   # some gateways send content parts
            content = "".join(p.get("text", "") for p in content if isinstance(p, dict))
        calls = []
        for tc in msg.get("tool_calls") or []:
            fn = tc.get("function") or {}
            raw_args = fn.get("arguments")
            if isinstance(raw_args, dict):
                args = raw_args
            else:
                try:
                    args = json.loads(raw_args) if (raw_args or "").strip() else {}
                except Exception:  # noqa: BLE001
                    args = {"__invalid_json__": str(raw_args)[:500]}
            if fn.get("name"):
                calls.append((fn["name"], args if isinstance(args, dict) else {}, tc.get("id")))
        usage = data.get("usage") or {}
        raw = {}
        if msg.get("reasoning_content"):
            raw = {"reasoning_content": msg["reasoning_content"]}
        return ModelReply(text=content or "", calls=calls, raw=raw,
                          usage={"in": usage.get("prompt_tokens") or 0,
                                 "out": usage.get("completion_tokens") or 0},
                          finish=choice.get("finish_reason") or "")


# ---------------------------------------------------------------------------
# Gemini (REST, manual function calling)
# ---------------------------------------------------------------------------
_GEMINI_SCHEMA_KEYS = {"type", "format", "description", "nullable", "enum", "properties",
                       "required", "items", "minimum", "maximum", "minItems", "maxItems",
                       "anyOf", "propertyOrdering"}


def gemini_schema(schema):
    """JSON-Schema -> the OpenAPI subset Gemini's `parameters` accepts.
    Empty object schemas are dropped (Gemini rejects them)."""
    if not isinstance(schema, dict):
        return schema
    out = {}
    for k, v in schema.items():
        if k not in _GEMINI_SCHEMA_KEYS:
            continue
        if k == "properties" and isinstance(v, dict):
            props = {pk: gemini_schema(pv) for pk, pv in v.items()}
            if props:
                out[k] = props
        elif k == "items":
            out[k] = gemini_schema(v)
        elif k == "anyOf" and isinstance(v, list):
            out[k] = [gemini_schema(x) for x in v]
        else:
            out[k] = v
    if out.get("type") == "object" and not out.get("properties"):
        out.pop("required", None)
        if "properties" not in out:
            return None
    if "required" in out and "properties" in out:
        out["required"] = [r for r in out["required"] if r in out["properties"]]
        if not out["required"]:
            out.pop("required")
    return out


class GeminiAdapter(BaseAdapter):
    dialect = "gemini"

    def __init__(self, entry, read_timeout=READ_TIMEOUT_S):
        super().__init__(entry, read_timeout)
        base = (self.entry.get("base_url") or "").strip().rstrip("/")
        if not base or "generativelanguage" not in base or "/openai" in base:
            base = GEMINI_BASE
        self.base = base
        model = self.model[len("models/"):] if self.model.startswith("models/") else self.model
        self.url = f"{self.base}/models/{model}:generateContent"
        self.headers = {"Content-Type": "application/json", "x-goog-api-key": self.api_key}

    def _user_parts(self, prompt):
        import chat_media  # noqa: PLC0415
        parts = []
        for item in chat_media.media_of(prompt):
            if str(item.get("mime", "")).startswith(chat_media.GEMINI_INLINE_PREFIXES) \
                    and item.get("data"):
                parts.append({"inlineData": {"mimeType": item["mime"], "data": item["data"]}})
        parts.append({"text": str(prompt or "") or " "})
        return parts

    def render(self, history, text_mode):
        contents = []
        own = self.raw_key()

        def add(role, parts):
            if contents and contents[-1]["role"] == role:
                contents[-1]["parts"].extend(parts)
            else:
                contents.append({"role": role, "parts": list(parts)})

        for item in history.items:
            if item.kind == "user":
                add("user", self._user_parts(item.content))
            elif item.kind in ("note", "summary"):
                add("user", [{"text": item.content}])
            elif item.kind == "step":
                step = item
                if text_mode or not step.calls:
                    text = step.text
                    if step.calls:
                        text = (text + "\n" if text else "") + _calls_as_markup(step.calls)
                    add("model", [{"text": text or "(no text)"}])
                    if step.calls:
                        add("user", [{"text": _results_as_text(step)}])
                    continue
                raw = (step.raw or {}).get(own)
                if isinstance(raw, dict) and raw.get("parts"):
                    add("model", raw["parts"])
                else:
                    parts = [{"text": step.text}] if step.text else []
                    for c in step.calls:
                        # A call made by another model carries no thought
                        # signature; Google documents this value for it.
                        parts.append({"functionCall": {"name": c.name, "args": c.args},
                                      "thoughtSignature": "skip_thought_signature_validator"})
                    add("model", parts)
                resp_parts = []
                for c, r in zip(step.calls, step.results):
                    fr = {"name": c.name, "response": (
                        {"result": r.for_model(step.result_cap)} if r.ok
                        else {"error": r.for_model(step.result_cap)})}
                    if c.provider_id and isinstance(raw, dict):
                        fr["id"] = c.provider_id
                    resp_parts.append({"functionResponse": fr})
                add("user", resp_parts)
        return contents

    def _call(self, system, history, specs, text_mode, stop_check, tools_off):
        use_text = bool(specs) and not tools_off and (text_mode or self.text_mode)
        sys_text = system + (tool_guide(specs) if use_text else "")
        body = {"contents": self.render(history, use_text)}
        if self.max_tokens:
            body["generationConfig"] = {"maxOutputTokens": self.max_tokens}
        if sys_text:
            body["systemInstruction"] = {"parts": [{"text": sys_text}]}
        if specs and not use_text and not tools_off:
            decls = []
            for s in specs:
                d = {"name": s.name, "description": s.description[:1000]}
                params = gemini_schema(s.parameters)
                if params:
                    d["parameters"] = params
                decls.append(d)
            body["tools"] = [{"functionDeclarations": decls}]
            body["toolConfig"] = {"functionCallingConfig": {"mode": "AUTO"}}
        data = post_json(self.url, body, self.headers,
                         (CONNECT_TIMEOUT_S, self.read_timeout), stop_check)
        fb = (data or {}).get("promptFeedback") or {}
        cands = (data or {}).get("candidates") or []
        if not cands:
            if fb.get("blockReason"):
                raise ProviderError("blocked", str(fb.get("blockReason")))
            raise ProviderError("other", "the reply had no candidates")
        cand = cands[0]
        content = cand.get("content") or {}
        parts = content.get("parts") or []
        texts, calls = [], []
        for p in parts:
            if "functionCall" in p:
                fc = p["functionCall"] or {}
                if fc.get("name"):
                    calls.append((fc["name"], fc.get("args") or {}, fc.get("id")))
            elif p.get("text") and not p.get("thought"):
                texts.append(p["text"])
        um = data.get("usageMetadata") or {}
        finish = cand.get("finishReason") or ""
        if finish == "MALFORMED_FUNCTION_CALL" and not calls and not texts:
            texts = []
        return ModelReply(text="".join(texts), calls=calls,
                          raw={"parts": parts} if parts else None,
                          usage={"in": um.get("promptTokenCount") or 0,
                                 "out": um.get("candidatesTokenCount") or 0},
                          finish=finish)


# ---------------------------------------------------------------------------
# Anthropic messages
# ---------------------------------------------------------------------------
class AnthropicAdapter(BaseAdapter):
    dialect = "anthropic"

    def __init__(self, entry, read_timeout=READ_TIMEOUT_S):
        super().__init__(entry, read_timeout)
        import provider_autodetect  # noqa: PLC0415
        self.base = (self.entry.get("base_url") or "").strip()
        style = provider_autodetect.ANTHROPIC_API_STYLE
        self.url = provider_autodetect.chat_url(self.base, style)
        self.headers = provider_autodetect.headers_for(style, self.api_key)
        self.max_tokens = provider_autodetect.ANTHROPIC_MAX_TOKENS_DEFAULT

    def _cache_key(self):
        return (self.dialect, self.base.rstrip("/"), self.model)

    def render(self, history, text_mode):
        import chat_media  # noqa: PLC0415
        msgs = []
        own = self.raw_key()

        def add(role, blocks):
            if msgs and msgs[-1]["role"] == role:
                msgs[-1]["content"].extend(blocks)
            else:
                msgs.append({"role": role, "content": list(blocks)})

        for item in history.items:
            if item.kind == "user":
                c = (chat_media.anthropic_user_content(item.content)
                     if chat_media.has_media(item.content) else str(item.content or "") or " ")
                add("user", c if isinstance(c, list) else [{"type": "text", "text": c}])
            elif item.kind in ("note", "summary"):
                add("user", [{"type": "text", "text": item.content}])
            elif item.kind == "step":
                step = item
                if text_mode or not step.calls:
                    text = step.text
                    if step.calls:
                        text = (text + "\n" if text else "") + _calls_as_markup(step.calls)
                    add("assistant", [{"type": "text", "text": text or "(no text)"}])
                    if step.calls:
                        add("user", [{"type": "text", "text": _results_as_text(step)}])
                    continue
                raw = (step.raw or {}).get(own)
                if isinstance(raw, dict) and raw.get("content"):
                    add("assistant", raw["content"])
                else:
                    blocks = [{"type": "text", "text": step.text}] if step.text else []
                    blocks += [{"type": "tool_use", "id": c.id, "name": c.name, "input": c.args}
                               for c in step.calls]
                    add("assistant", blocks)
                ids = {}
                if isinstance(raw, dict) and raw.get("content"):
                    for b, c in zip([b for b in raw["content"] if b.get("type") == "tool_use"],
                                    step.calls):
                        ids[c.id] = b.get("id")
                add("user", [{"type": "tool_result", "tool_use_id": ids.get(c.id) or c.id,
                              "content": r.for_model(step.result_cap),
                              **({} if r.ok else {"is_error": True})}
                             for c, r in zip(step.calls, step.results)])
        for m in msgs:   # a lone text block goes as a plain string (the classic shape)
            c = m["content"]
            if len(c) == 1 and c[0].get("type") == "text" and set(c[0]) == {"type", "text"}:
                m["content"] = c[0]["text"]
        return msgs

    def _call(self, system, history, specs, text_mode, stop_check, tools_off):
        use_text = bool(specs) and not tools_off and (text_mode or self.text_mode)
        sys_text = system + (tool_guide(specs) if use_text else "")
        body = {"model": self.model, "max_tokens": self.max_tokens,
                "messages": self.render(history, use_text)}
        if sys_text:
            body["system"] = sys_text
        if specs and not use_text and not tools_off:
            body["tools"] = [{"name": s.name, "description": s.description[:1000],
                              "input_schema": s.parameters or {"type": "object", "properties": {}}}
                             for s in specs]
        data = post_json(self.url, body, self.headers,
                         (CONNECT_TIMEOUT_S, self.read_timeout), stop_check)
        if isinstance(data, dict) and "choices" in data and "content" not in data:
            # an Anthropic-compatible gateway answering in the OpenAI shape
            msg = (data.get("choices") or [{}])[0].get("message") or {}
            return ModelReply(text=msg.get("content") or "")
        blocks = (data or {}).get("content") or []
        texts, calls = [], []
        for b in blocks:
            if b.get("type") == "text":
                texts.append(b.get("text") or "")
            elif b.get("type") == "tool_use":
                calls.append((b.get("name"), b.get("input") or {}, b.get("id")))
        usage = data.get("usage") or {}
        return ModelReply(text="".join(texts), calls=calls,
                          raw={"content": blocks} if blocks else None,
                          usage={"in": usage.get("input_tokens") or 0,
                                 "out": usage.get("output_tokens") or 0},
                          finish=data.get("stop_reason") or "")


def for_entry(entry, read_timeout=READ_TIMEOUT_S):
    """The adapter that speaks this Settings entry's dialect."""
    kind = (entry.get("check_kind") or "").strip()
    if kind == "gemini":
        return GeminiAdapter(entry, read_timeout)
    if kind == "groq":
        return OpenAICompatAdapter(entry, read_timeout,
                                   base_url=entry.get("base_url") or GROQ_BASE, flavor="groq")
    if kind == "mistral":
        return OpenAICompatAdapter(entry, read_timeout,
                                   base_url=entry.get("base_url") or MISTRAL_BASE, flavor="mistral")
    if kind not in ("gemini", "groq", "mistral") and (entry.get("base_url") or "").strip() \
            and not kind.endswith(("_image", "_images", "_embed")) \
            and kind not in ("catalog_listed", "tavily"):
        kind = "generic_http"              # any other chat connection with a URL
    if kind == "generic_http":
        import provider_autodetect  # noqa: PLC0415
        if not (entry.get("base_url") or "").strip():
            raise ProviderError("other", "no API base URL configured for this custom model.")
        if provider_autodetect.entry_api_style(entry) == provider_autodetect.ANTHROPIC_API_STYLE:
            return AnthropicAdapter(entry, read_timeout)
        return OpenAICompatAdapter(entry, read_timeout)
    raise ProviderError("other", f"no chat integration for check_kind {kind!r}")


def simple_completion(entry, system, user, read_timeout=READ_TIMEOUT_S,
                      stop_check=None, max_tokens=None):
    """One plain text call, no tools -- what act_script's model steps use.
    Raises on failure (act_script.call_model turns that into CallResult).
    max_tokens: optional explicit output cap (see BaseAdapter.max_tokens)."""
    from .loop import History  # noqa: PLC0415
    adapter = for_entry(entry, read_timeout)
    if max_tokens:
        adapter.max_tokens = max_tokens
    history = History(user)
    reply = adapter.complete(system or "", history, [], tools_off=True, stop_check=stop_check)
    return (reply.text or "").strip()
