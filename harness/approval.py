"""Approval for irreversible tools (registry.IRREVERSIBLE_TOOLS).

A call needs the user's go-ahead unless one of these holds:

1. the user's own message for this turn plainly asks for that action
   ("send the email to Ada", "push to main", "delete the milk task") --
   the request IS the approval;
2. a host approver callback (a UI prompt) says yes;
3. the call was blocked earlier, Friday asked, and the user's next
   message is a yes ("yes", "go ahead", "do it") -- the pending call is
   granted for that turn.

Otherwise the tool does NOT run; the model receives an
approval_needed result telling it to ask the user, and the call is
remembered as pending (30 minutes).
"""
from __future__ import annotations

import json
import re
import threading
import time

PENDING_TTL_S = 30 * 60

# What the user has to say for the request itself to count as approval.
INTENT_PATTERNS = {
    "send_email": r"\b(send|e-?mail|mail|reply|write back|forward)\b",
    "ide_git_push": r"\bpush\b|\bpublish\b|\bupload (?:it|the code|to github)\b",
    "remove_ai_model": r"\b(remove|delete|drop|get rid of)\b",
    "delete_task": r"\b(delete|remove|clear|drop|get rid of)\b",
    "forget": r"\b(forget|delete|remove|erase|wipe)\b",
}

_AFFIRMATIVE_RE = re.compile(
    r"^\s*(?:yes|yeah|yep|yup|sure|ok(?:ay)?|confirm(?:ed)?|approved?|go(?: ahead)?|"
    r"do it|proceed|please do|send it|push it|delete it|go for it|sounds good|"
    r"that'?s fine|correct|y)\b[\s.!,]*", re.IGNORECASE)
_NEGATIVE_RE = re.compile(r"\b(no|don'?t|do not|stop|cancel|wait|hold on|never)\b",
                          re.IGNORECASE)

_lock = threading.Lock()
_pending: dict = {}            # (scope, tool) -> (time, args_json)


def is_affirmative(text: str) -> bool:
    t = (text or "").strip()
    return bool(_AFFIRMATIVE_RE.match(t)) and not _NEGATIVE_RE.search(t)


def _canon(args) -> str:
    try:
        return json.dumps(args or {}, sort_keys=True, default=str)
    except Exception:  # noqa: BLE001
        return str(args)


class ApprovalGate:
    """One per run. `user_text` is this turn's request; `approver` is an
    optional callable(tool, args) -> True/False/None (None = can't ask)."""

    def __init__(self, user_text: str, scope: str = "chat", approver=None):
        self.user_text = str(user_text or "")
        self.scope = scope
        self.approver = approver
        self._granted_pending = set()
        if is_affirmative(self.user_text):
            now = time.time()
            with _lock:
                for (sc, tool), (when, _args) in list(_pending.items()):
                    if sc == scope and now - when < PENDING_TTL_S:
                        self._granted_pending.add(tool)
                        _pending.pop((sc, tool), None)

    def check(self, tool: str, args: dict) -> tuple[bool, str]:
        """(allowed, reason). Reason is 'request', 'confirmed', 'approver'
        when allowed, or the message for the model when not."""
        pattern = INTENT_PATTERNS.get(tool)
        if pattern and re.search(pattern, self.user_text, re.IGNORECASE) \
                and not re.search(r"\b(don'?t|do not|never)\b", self.user_text, re.IGNORECASE):
            return True, "request"
        if tool in self._granted_pending:
            return True, "confirmed"
        if self.approver is not None:
            try:
                verdict = self.approver(tool, dict(args or {}))
            except Exception:  # noqa: BLE001
                verdict = None
            if verdict is True:
                return True, "approver"
            if verdict is False:
                return False, (f"The user declined {tool}. Do not try it again; "
                               "tell them it was not done.")
        with _lock:
            _pending[(self.scope, tool)] = (time.time(), _canon(args))
        return False, (
            f"Approval needed: {tool} can't be undone, and the user hasn't "
            "asked for it in so many words, so it did NOT run. Ask the user "
            "to confirm in one short sentence (say exactly what will happen), "
            "then stop. If they say yes, it will be allowed on their next message.")


def clear_pending():
    with _lock:
        _pending.clear()
