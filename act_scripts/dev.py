"""The Development Act Script: how Friday carries out a real software
build in the open workspace, as a senior software engineer would --
screens first, one file per action, tests before "done".

Four kinds of build (Friday picks one from the user's ask):

    Full-stack build    scaffold -> frontend -> backend -> database
                        -> contracts -> integrate -> verify       Deep
    Database work       schema -> verify                          Guided
    Backend build       scaffold -> api -> verify                 Guided
    Frontend build      scaffold -> ui -> verify                  Guided

The sequence IS the engineering discipline: for a full-stack build the
FRONTEND comes first (the screens the user asked for, built against a
MOCKED API client), then the backend that implements them, then the
database that feeds them, then a contracts phase that locks the shared
shapes, then integration (the mocks swap for the real endpoints), then
verification. A final "deploy" phase (CI/CD, hosting, secrets) is
appended ONLY when the ask asks to deploy -- post-MVP by design. Each phase boundary is a SNAPSHOT
(what was built, which files, which commands -- saved to Friday's
memory so a follow-up "continue the build" resumes) and a HANDOFF
note the next phase's Act step must read. "Breaking" anything -- a
destructive command, overwriting a file this build didn't create,
dropping or truncating data -- asks the user first, exactly like the
IDE script.

Skills are the user's, hand-written, Friday-patterned: the loader
reads skills/dev/<structure>/*.md from the OPEN WORKSPACE -- top-level
files first, then one level of skill subfolders in alphabetical order
-- and injects the matching structure's skill into each phase. A
subfolder's SKILL.md (the user's 13-system UI design-skill library) is
INDEXED, not pre-loaded: the Act step reads the matching SKILL.md with
read_file when its work touches that system. The old bundled frontend skill is NOT used
here. With no skill files yet, a built-in senior-engineer baseline
guides the phase and Friday says so.

Compulsory files -- every build ends with them, no exceptions:
README.md (what it is + how to run it), .gitignore, and a dependency
manifest (package.json, requirements.txt, pyproject.toml, go.mod,
pom.xml, build.gradle, Cargo.toml, composer.json or Gemfile). The
finish gate refuses "done" while they're missing, and a full-stack or
backend build must have RUN its tests (a passing test command in the
step log) before it may claim done.

Runs on the shared engine, one action at a time, checked after each
step; the workspace actions (read/write/edit/run/list/search) are the
IDE script's own, inherited.
"""
from __future__ import annotations

import re
import time

from . import engine
from .engine import Outcome
from . import ide as ide_script
from .ide import BUILD  # noqa: F401 -- re-exported for tests

FULLSTACK, FRONTEND, BACKEND, DATABASE = ("fullstack", "frontend",
                                          "backend", "database")

DEV_KINDS = {
    FULLSTACK: {"label": "Full-stack build", "level": engine.DEEP},
    DATABASE: {"label": "Database work", "level": engine.GUIDED},
    BACKEND: {"label": "Backend build", "level": engine.GUIDED},
    FRONTEND: {"label": "Frontend build", "level": engine.GUIDED},
}

# The sequence. A full-stack build starts at the FRONTEND: the screens
# the user asked for, built against a MOCKED API client; the backend
# implements them, the database feeds them, and the contracts phase
# locks the shared shapes before integration swaps mocks for real
# endpoints. Each phase maps to the structure whose hand-written skill
# guides it. "deploy" is not listed here: understand() appends it only
# when the ask asks for deployment.
PHASES = {
    FULLSTACK: ("scaffold", "frontend", "backend", "database",
                "contracts", "integrate", "verify"),
    DATABASE: ("schema", "verify"),
    BACKEND: ("scaffold", "api", "verify"),
    FRONTEND: ("scaffold", "ui", "verify"),
}

_PHASE_STRUCTURE = {
    FULLSTACK: {"scaffold": FULLSTACK, "frontend": FRONTEND,
                "backend": BACKEND, "database": DATABASE,
                "contracts": FULLSTACK, "integrate": FULLSTACK,
                "verify": FULLSTACK, "deploy": FULLSTACK},
    DATABASE: {"schema": DATABASE, "verify": DATABASE},
    BACKEND: {"scaffold": BACKEND, "api": BACKEND, "verify": BACKEND},
    FRONTEND: {"scaffold": FRONTEND, "ui": FRONTEND, "verify": FRONTEND},
}

# Every build ends with these. The manifest may be any ONE of the
# common ones -- the stack decides which.
COMPULSORY_FILES = ("README.md", ".gitignore")
_MANIFESTS = ("package.json", "requirements.txt", "pyproject.toml",
              "go.mod", "pom.xml", "build.gradle", "Cargo.toml",
              "composer.json", "Gemfile")

_SKILL_ROOT = "skills/dev"
_SKILL_CAP = 28000         # chars of skill text injected per phase --
                           # sized for the user's one-file curriculum,
                           # the 34-system design/trend index and the
                           # 143-component motion catalog (frontend
                           # injects ~24.3k today)


def _clip_skill(skill, cap=_SKILL_CAP):
    """Cut injected skill text at a LINE BOUNDARY under the cap -- never
    mid-word, never silently: the reader is told what was dropped and
    that the files on disk remain complete."""
    if len(skill) <= cap:
        return skill
    cut = skill.rfind("\n", 0, cap)
    if cut <= 0:
        cut = cap
    dropped = len(skill) - cut
    return (skill[:cut]
            + f"\n\n[The injected skill was cut here to fit this prompt: "
              f"{dropped} characters were not shown. The files on disk "
              "are complete -- read the specific file(s) you need with "
              "read_file.]")

_TEST_RE = re.compile(
    r"\b(pytest|python\s+-m\s+pytest|unittest|manage\.py\s+test|"
    r"npm\s+(run\s+)?test|npx\s+(jest|vitest)|jest|vitest|"
    r"go\s+test|cargo\s+test|phpunit|mvn\s+test|gradle\s+test|"
    r"dotnet\s+test|rspec)\b", re.I)
_BUILD_OR_SERVE_RE = re.compile(
    r"\b(npm\s+run\s+(build|dev|start|serve)|yarn\s+(build|dev|start)|"
    r"vite\s+build|next\s+(build|dev|start)|flask\s+run|uvicorn|"
    r"gunicorn|node\s+\S+\.(js|mjs|cjs)|python\s+\S+\.py)\b", re.I)
_MIGRATE_RE = re.compile(
    r"\b(migrate|migrations?|alembic|prisma\s+(migrate|db)|"
    r"sequelize|knex|flyway|liquibase|CREATE\s+TABLE|ALTER\s+TABLE|"
    r"INSERT\s+INTO|sqlite3?\b|psql|mysql)\b", re.I)
# Working debris that must never ship inside the user's project:
# editor/temp leftovers, Friday's untitled buffers, the FS's own
# duplicate naming ("name copy", "name copy 2").
_JUNK_NAME_RE = re.compile(
    r"(^|[\\/])(untitled-[^\\/]*|scratch-[^\\/]*|copy of [^\\/]*|"
    r"[^\\/]*\.tmp|[^\\/]*\.bak|[^\\/]*\.swp|[^\\/]*\.orig|"
    r"[^\\/]* copy( \d+)?(\.[^\\/]*)?)$", re.I)
# "deploy" rides along only when the ask asks for it (post-MVP by
# design) -- never on a bare mention of the app's subject.
_DEPLOY_ASK_RE = re.compile(
    r"\b(deploy\w*|ci/cd|ci\b|docker\w*|hosting|publish\w*|vercel|"
    r"netlify|heroku|fly\.io|railway|put\s+it\s+online)\b", re.I)
# Evidence the deploy phase must produce: a real pipeline/hosting file.
_DEPLOY_EVIDENCE_RE = re.compile(
    r"(dockerfile|docker-compose|\.github/workflows|gitlab-ci|"
    r"vercel\.json|netlify\.toml|fly\.toml|railway\.(json|toml)|"
    r"procfile|nginx\.conf|cloudbuild\.yaml|\.circleci|deploy)", re.I)

_SNAPSHOT_KEY = "dev_builds_v1"
_SNAPSHOT_CAP = 20

_KNOWN_KINDS = set(DEV_KINDS)


def _guess_kind(task):
    t = ide_script._norm(task)
    if any(w in t for w in ("full stack", "full-stack", "fullstack",
                            "web app", "entire app", "whole app",
                            "end to end", "end-to-end", "mvp")):
        return FULLSTACK
    if any(w in t for w in ("database", "schema", "migration", "db ",
                            "tables", "sql")):
        return DATABASE
    if any(w in t for w in ("backend", "api ", "api.", "server",
                            "endpoint", "rest ", "rest.")):
        return BACKEND
    if any(w in t for w in ("frontend", "landing", "page", "ui ", "ui.",
                            "website", "web site", "dashboard")):
        return FRONTEND
    return FULLSTACK


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------
UNDERSTAND_SYSTEM = """You are the Understand step of Friday's Development \
Act Script. Read the user's build request and reply with ONLY a JSON object:
{"kind": "fullstack" | "database" | "backend" | "frontend",
 "level": "quick" | "guided" | "deep",
 "level_reason": "a few words",
 "done_when": "the concrete evidence that shows the build is done (the pages exist, the tests pass, the API answers)",
 "stack": "the stack in a few words (e.g. 'plain HTML+CSS+JS', 'Flask+SQLite', 'Node+Express+Postgres') -- or empty if genuinely undecidable",
 "question": "ONE essential question when the build truly can't start without it (which stack, which framework), else empty"}

Kinds:
- fullstack: the WHOLE application -- frontend, backend, database, \
wired together and verified. Base sequence: scaffold -> frontend -> \
backend -> database -> contracts -> integrate -> verify; a "deploy" \
phase is appended ONLY when the ask asks to deploy (CI/CD, hosting).
- database: schema and data layer work (tables, migrations, seeds).
- backend: server, API, business logic -- no screens.
- frontend: screens, pages, styling -- calling existing or stubbed data.

Levels: guided = the normal build; deep = many files or high stakes \
(a full-stack build is deep by default); quick = a tiny focused change."""

PLAN_SYSTEM = """You are the Plan step of Friday's Development Act Script, \
planning like a senior software engineer. Reply with ONLY JSON: \
{"steps": [{"do": "one action in plain words, naming the exact file", \
"expect": "what the workspace shows after it"}]}. At most 12 steps, one \
action each, in order.

Plan like a senior engineer:
- Frontend FIRST on a full-stack build: build the screens the user \
asked for against a MOCKED API client (one interface module, typed \
stubs); the backend and database then implement it, the contracts \
phase locks the shared shapes, and integration swaps the mocks for \
real endpoints.
- On frontend/full-stack builds schedule the reads: every design \
system this UI touches gets its SKILL.md read BEFORE that UI is \
written; a trend system when the ask names a look; motion components \
when the ask names animation -- and states, feedback, responsiveness \
and accessibility land before verify.
- One responsibility per file; small files that name their purpose.
- Name exact paths in each step ("create backend/models.py", not "add \
the models").
- A last step that RUNS the tests (or starts the app and curls it) -- \
a build that was never run isn't finished.
- Include the compulsory files early: README.md, .gitignore and the \
dependency manifest are part of the scaffold, not an afterthought.
- When the structure skill includes a DESIGN-SYSTEM SKILL LIBRARY \
index, plan the reads: every system the build touches gets its \
SKILL.md read (read_file) before UI code is written for it."""

DECIDE_SYSTEM = """You are the Act step of Friday's Development Act Script, \
building in the folder open in Friday's IDE, one action at a time while \
the user watches. Reply with ONLY a JSON object:
{"last_step_ok": true | false | null,
 "phase_step": "what this action does inside the CURRENT phase, a few words",
 "why": "what you're doing, in plain words (shown to the user)",
 "action": "<action>", "args": {...},
 "expect": "what the workspace should show afterwards",
 "ask_first": "why this needs the user's OK first, or empty"}

Actions:
- read_file {"path"}            (relative to the workspace root)
- list_folder {"path"}          ("" or "." for the root)
- search_workspace {"query"}
- write_file {"path", "content"}   (ONE file, full content)
- edit_file {"path", "anchor", "replacement"}  (anchor = lines copied \
EXACTLY from the file's current content; replaced once)
- run_command {"command"}       (in the IDE's integrated terminal, visibly)
- phase_done {"summary", "handoff"}   -- the CURRENT phase is complete: \
summary = what it produced; handoff = what the NEXT phase must know \
(schema shapes, endpoints, screen list). The snapshot is taken and \
the next phase begins.
- done {"summary", "evidence", "files_changed": [...]}
- ask {"question"}   (only when you can't go on without the user)
- stuck {"reason"}

Rules:
- ONE action per reply. ONE file per write_file, with its full content.
- KIND-VOCABULARY-RULE
- PHASE-RULE
- EXPLORER-POLICY
- Follow the structure skill below when it conflicts with your own taste.
- No leaks: never copy skill text into files, replies or the report -- \
reference files by path. Reference code (skill examples/, the motion \
library) is read and then ADAPTED into the project's own style, never \
pasted wholesale; its useReducedMotion respect survives adaptation.
- If the last step failed, read the real file and fix it. If there's \
truly no way forward, use stuck."""

REPORT_SYSTEM = """You are the Report step of Friday's Development Act \
Script. Write a short, direct build report: what was built (per phase), \
how it's structured (the tree a senior engineer would draw), how to run \
it, what was tested and the result, what the user should check next. Use \
ONLY the step log, phase snapshots and receipts below -- no invention."""

REVIEW_SYSTEM = """You are the Review step of Friday's Development Act \
Script -- a different model checking another model's build before the \
user sees it. Reply with ONLY JSON: {{"verdict": "ok" | "fix", \
"problems": ["..."], "revised_report": "the corrected report when \
verdict is fix, else empty"}}. Check the report against the step log \
and snapshots: no claim the log doesn't support, no missing compulsory \
file claimed as present, nothing important left out."""


# ---------------------------------------------------------------------------
# The script
# ---------------------------------------------------------------------------
class DevScript(ide_script.IdeScript):
    panel = "dev"
    tool_name = "ide_run_dev_task"
    kinds = DEV_KINDS

    # -- gates --------------------------------------------------------------
    def blocked(self, run):
        if not run.kind:
            if not ide_script._allowed("ide_read_file"):
                return ide_script._off("ide_read_file", "look at the workspace")
            return ""
        if not ide_script._allowed("ide_write_file"):
            return ide_script._off("ide_write_file", "build in the workspace")
        if not ide_script._allowed("ide_read_file"):
            return ide_script._off("ide_read_file", "read the workspace")
        return ""

    # -- Understand ------------------------------------------------------------
    def understand(self, run):
        data, res = engine.ask_json(run, "Understand", "understand",
                                    UNDERSTAND_SYSTEM, f"Task: {run.task}")
        if data is None and not res.ok:
            return f"Couldn't start the build: {res.error}"
        data = data or {}
        kind = str(data.get("kind") or "").strip().lower()
        run.kind = kind if kind in _KNOWN_KINDS else _guess_kind(run.task)
        level = str(data.get("level") or "").strip().lower()
        run.level = level if level in engine.LEVELS else DEV_KINDS[run.kind]["level"]
        run.level_reason = str(data.get("level_reason") or "")[:120]
        run.done_when = str(data.get("done_when") or "")[:240]
        run.info["stack"] = str(data.get("stack") or "")[:120]
        run.info["phases"] = list(PHASES[run.kind])
        if run.kind == FULLSTACK and _DEPLOY_ASK_RE.search(run.task or ""):
            run.info["phases"].append("deploy")   # only when the ask asked
        run.info["phase"] = PHASES[run.kind][0]
        run.info["phase_index"] = 0
        run.info["snapshots"] = []
        question = str(data.get("question") or "").strip()
        run.question = question if question.lower() not in ("", "none", "null") else ""
        return ""

    # -- Plan -------------------------------------------------------------------
    def plan(self, run):
        phases = run.info.get("phases") or PHASES[run.kind]
        user = (f"Task: {run.task}\nKind: {DEV_KINDS[run.kind]['label']}\n"
                f"Stack: {run.info.get('stack') or '(the model decides)'}\n"
                f"Effort: {engine.LEVEL_LABELS[run.level]}\n"
                f"Phase sequence: {' -> '.join(phases)}\n"
                f"Done when: {run.done_when or 'the build is finished and verified'}\n"
                f"Workspace right now:\n{self._root_listing()}")
        data, _res = engine.ask_json(run, "Plan", "planning", PLAN_SYSTEM, user)
        steps = []
        for s in (data or {}).get("steps") or []:
            if isinstance(s, dict) and s.get("do"):
                steps.append({"do": str(s["do"])[:160],
                              "expect": str(s.get("expect") or "")[:160]})
            elif isinstance(s, str) and s.strip():
                steps.append({"do": s.strip()[:160], "expect": ""})
        return steps

    # -- Decide --------------------------------------------------------------------
    def decide(self, run, state):
        system = DECIDE_SYSTEM.replace(
            "KIND-VOCABULARY-RULE",
            ("This is a %s task. You may use only: %s."
             % (DEV_KINDS[run.kind]["label"], ", ".join(self._vocab(run)))))
        system = system.replace(
            "PHASE-RULE",
            ("PHASE SEQUENCE: %s. You are in phase '%s' (%d of %d). Do the "
             "current phase's work; when it is complete call phase_done "
             "with a summary and a handoff for the next phase. Do NOT "
             "start the next phase's work early."
             % (" -> ".join(run.info.get("phases") or ()),
                run.info.get("phase", "?"),
                (run.info.get("phase_index") or 0) + 1,
                len(run.info.get("phases") or ()))))
        system = system.replace(
            "EXPLORER-POLICY",
            ("WHAT BELONGS IN THE EXPLORER: the user's project only. "
             "Keep the root clean -- sources live under the stack's "
             "convention (src/, static/, templates/, backend/, frontend/, "
             "migrations/, tests/), no scratch, backup or dead files; "
             "Friday's own metadata dirs are hidden from you. The "
             "compulsory files (README.md, .gitignore, the dependency "
             "manifest) live at the root."))
        user = self._decide_prompt(run, state)
        for _attempt in range(2):
            data, res = engine.ask_json(run, "Act", "coding", system, user,
                                        max_tokens=ide_script.ACT_MAX_TOKENS)
            if data is None:
                run.info["_decide_error"] = (res.error if not res.ok else
                                             "the model's replies weren't usable JSON")
                return None
            kind = str(data.get("action") or "").strip().lower()
            kind = ide_script._ALIASES.get(kind, kind)
            if kind in self._vocab(run):
                return self._action(kind, data)
            user += (f"\n\n'{kind}' isn't available for a "
                     f"{DEV_KINDS[run.kind]['label']} task. Choose one of: "
                     f"{', '.join(self._vocab(run))}.")
        run.info["_decide_error"] = "the model kept choosing actions that don't exist"
        return None

    def _vocab(self, run):
        """The IDE build vocabulary plus the phase machine's own action."""
        return tuple(ide_script._ACTIONS[BUILD]) + ("phase_done",)

    def _action(self, kind, data):
        action = super()._action(kind, data)
        if kind == "phase_done":
            action.args.setdefault("summary", "")
            action.args.setdefault("handoff", "")
        return action

    def _decide_prompt(self, run, state):
        lines = [f"Task: {run.task}",
                 f"Kind: {DEV_KINDS[run.kind]['label']}",
                 f"Stack: {run.info.get('stack') or '(your call, from the ask)'}",
                 f"Done when: {run.done_when or 'the build is finished and verified'}"]
        if run.plan:
            lines.append("Plan:")
            lines += [f"  {i}. {s['do']}"
                      + (f" -> expect: {s['expect']}" if s.get("expect") else "")
                      for i, s in enumerate(run.plan, 1)]
        skill = self._skill_text(run)
        if skill:
            lines.append(f"Structure skill ({self._phase_structure(run)}) "
                         f"-- hand-written by the user; follow it:\n"
                         + _clip_skill(skill).replace("\n", "\n  "))
        else:
            lines.append(
                "Structure skill: none written yet "
                f"(expected at {_SKILL_ROOT}/{self._phase_structure(run)}/ "
                "in the workspace) -- use the senior-engineer baseline: "
                "one responsibility per file, small modules, tests "
                "alongside the code, no dead files; this layer's "
                "discipline: frontend = screens against a mocked API "
                "client, backend = routes -> services -> models with "
                "validated inputs, database = schema and migrations "
                "before the code that uses them.")
        snaps = run.info.get("snapshots") or []
        if snaps:
            lines.append("Phase snapshots so far:")
            for s in snaps[-4:]:
                lines.append(f"  [{s['phase']}] {s['summary']}"
                             + (f" | handoff: {s['handoff']}"
                                if s.get("handoff") else ""))
        if state.get("root"):
            lines.append("Workspace root:\n  "
                         + state["root"].replace("\n", "\n  ")[:1200])
        if run.log:
            lines.append("Steps so far:")
            for e in run.log[-10:]:
                mark = "ok" if e.get("ok") else f"FAILED ({e.get('note') or 'error'})"
                lines.append(f"  {e['n']}. {e['action']} -> {e['result'][:220]} [{mark}]")
            last = run.log[-1]
            if last.get("expect"):
                lines.append(f"Previous step expected: {last['expect']} "
                             "-- judge from the last result whether it happened.")
        if run.failures:
            lines.append(f"The last step failed: recovery try {run.failures} "
                         f"of {engine.MAX_RETRIES}. Read the real state and "
                         "try a different approach.")
        lines.append(f"Steps left before Friday must ask to continue: "
                     f"{max(0, run.step_budget - run.steps_used)}")
        return "\n".join(lines)

    # -- the skill loader + phase machine ------------------------------------------
    def _phase_structure(self, run):
        phase = str(run.info.get("phase") or "")
        return _PHASE_STRUCTURE.get(run.kind, {}).get(phase, run.kind)

    def _skill_text(self, run):
        """The hand-written skill for the CURRENT phase's structure:
        top-level skills/dev/<structure>/*.md first, then one level of
        skill subfolders (a SKILL.md is indexed for on-demand reading,
        not pre-loaded), concatenated."""
        try:
            text = str(ide_script._tools().ide_get_dev_skill(
                self._phase_structure(run)))
        except Exception:  # noqa: BLE001
            return ""
        if not text or text.startswith("No skill files") or \
                text.startswith("Error") or text.startswith("Agent Mode"):
            return ""
        return text

    def _leaked_files(self):
        """Working debris sitting inside the user's project (any folder,
        the user's own skills/ library excluded) -- a build ships clean."""
        try:
            text = str(ide_script._tools().ide_workspace_tree())
        except Exception:  # noqa: BLE001
            return []
        if text.startswith("Error") or text.startswith("(empty"):
            return []
        junk = []
        for line in text.splitlines():
            p = line.strip()
            if not p or p.startswith(("skills/", ".friday")):
                continue
            if _JUNK_NAME_RE.search(p):
                junk.append(p)
        return junk[:6]

    def _root_listing(self):
        try:
            text = str(ide_script._tools().ide_list_folder("."))
            return text if text and not text.startswith("Error") else "(empty)"
        except Exception:  # noqa: BLE001
            return "(unknown)"

    def _do_phase_done(self, run, a):
        phases = run.info.get("phases") or []
        idx = int(run.info.get("phase_index") or 0)
        phase = str(run.info.get("phase") or "")
        summary = str(a.get("summary") or "").strip()
        handoff = str(a.get("handoff") or "").strip()
        if not summary:
            return Outcome(False, "phase_done needs a summary of what the "
                                  "phase produced")
        snap = {"phase": phase, "summary": summary[:240],
                "handoff": handoff[:240],
                "files": list(run.info.get("files_changed") or [])[-12:],
                "commands": len(run.info.get("commands") or [])}
        run.info.setdefault("snapshots", []).append(snap)
        run.info["files_changed"] = []          # per-phase receipts
        run.notes.append(f"PHASE HANDOFF -- {phase} done: {summary}. "
                         f"Next phase {phases[idx + 1] if idx + 1 < len(phases) else '(last)'} "
                         f"must know: {handoff or summary}")
        self._save_snapshot(run, snap)
        if idx + 1 < len(phases):
            run.info["phase_index"] = idx + 1
            run.info["phase"] = phases[idx + 1]
            run.info["phase_started_at"] = run.steps_used
            return Outcome(True, f"Phase '{phase}' snapshotted ({summary[:80]}). "
                                 f"Now in phase '{phases[idx + 1]}' "
                                 f"({idx + 2} of {len(phases)}).")
        run.info["phase_index"] = len(phases)
        run.info["phase"] = "complete"
        return Outcome(True, f"Final phase '{phase}' snapshotted. All "
                             f"{len(phases)} phases are complete -- declare "
                             "done with your evidence when the gates pass.")

    def _save_snapshot(self, run, snap):
        """Milestone snapshots persist to Friday's memory (NOT the user's
        workspace) so 'continue the build' can resume from the history."""
        try:
            import memory
            history = memory.kv_get(_SNAPSHOT_KEY, []) or []
            history = [h for h in history if isinstance(h, dict)]
            history.append({"id": run.id, "task": run.task[:160],
                            "kind": run.kind,
                            "phase": snap["phase"],
                            "summary": snap["summary"],
                            "handoff": snap["handoff"],
                            "files": snap["files"],
                            "ts": time.time()})
            memory.kv_set(_SNAPSHOT_KEY, history[-_SNAPSHOT_CAP:])
        except Exception:  # noqa: BLE001
            pass

    # -- Ask first --------------------------------------------------------------------
    def ask_first_reason(self, run, action, state):
        """Inherited gates (overwrite non-empty file, destructive command,
        push) plus the development-specific one: schema-breaking SQL."""
        if action.kind == "run_command":
            command = str(action.args.get("command") or "")
            if re.search(r"\b(drop\s+(table|database)|truncate\s+table|"
                         r"alter\s+table\s+\S+\s+drop|delete\s+from\s+\w+\s*;?\s*$)",
                         command, re.I):
                return f"run schema-breaking SQL ({command[:70]!r})"
        return super().ask_first_reason(run, action, state)

    # -- Check ---------------------------------------------------------------------------
    def accept_done(self, run, action, state):
        # the phase sequence must actually be walked
        phases = run.info.get("phases") or []
        done_phases = [s["phase"] for s in (run.info.get("snapshots") or [])]
        missing_phases = [p for p in phases if p not in done_phases]
        if missing_phases:
            return False, (f"phase(s) {', '.join(missing_phases)} were never "
                           "completed -- finish them (phase_done) first")
        changed = run.info.get("files_changed") or []
        total_files = changed + [f for s in (run.info.get("snapshots") or [])
                                for f in (s.get("files") or [])]
        if not total_files and not (run.info.get("commands") or []):
            return False, ("nothing was built yet -- write the files, then "
                           "declare done")
        # compulsory files, verified against the real workspace
        missing = []
        for path in COMPULSORY_FILES:
            text = self._read(path)
            if text.startswith("Error reading") or not text.strip():
                missing.append(path)
        if not any(not self._read(m).startswith("Error reading")
                   for m in _MANIFESTS):
            missing.append("a dependency manifest (" + ", ".join(_MANIFESTS[:4])
                           + ", ...)")
        if missing:
            return False, ("the build is missing compulsory file(s): "
                           + ", ".join(missing) + " -- every build ends with "
                           "README.md, .gitignore and a dependency manifest")
        junk = self._leaked_files()
        if junk:
            return False, ("leftover/scratch files are sitting inside the "
                           "project: " + ", ".join(junk)
                           + " -- a build ships clean with no working "
                           "debris: remove them (ask before deleting "
                           "anything) or move them out of the project")
        if "deploy" in phases:
            deploy_files = [f for s in (run.info.get("snapshots") or [])
                            if s.get("phase") == "deploy"
                            for f in (s.get("files") or [])]
            if not _DEPLOY_EVIDENCE_RE.search(" ".join(deploy_files)):
                return False, ("the deploy phase shipped nothing deployable "
                               "-- commit a CI/CD pipeline or hosting config "
                               "(.github/workflows/*.yml, Dockerfile, "
                               "vercel.json, netlify.toml, Procfile, ...)")
        commands = [c for c in (run.info.get("commands") or [])
                    if not ide_script._is_error(c["output"])]
        all_ok_commands = [c["command"] for c in commands] + [
            e["action"] for e in run.log
            if e["kind"] == "run_command" and e.get("ok")]
        cmds_text = " | ".join(all_ok_commands)
        if run.kind in (FULLSTACK, BACKEND):
            if not _TEST_RE.search(cmds_text):
                return False, ("no test command has run yet -- a backend or "
                               "full-stack build ends with tests actually "
                               "executed (pytest, npm test, ...)")
        elif run.kind == FRONTEND:
            if not (_TEST_RE.search(cmds_text) or _BUILD_OR_SERVE_RE.search(cmds_text)):
                return False, ("no test or build/serve command has run yet -- "
                               "a frontend build ends with the page actually "
                               "built or served")
        elif run.kind == DATABASE:
            if not _MIGRATE_RE.search(cmds_text):
                return False, ("no migration/SQL command has run yet -- "
                               "database work ends with the schema actually "
                               "applied or verified")
        evidence = str(action.args.get("evidence") or "").strip()
        if not evidence:
            return False, ("give evidence: what was built per phase, the "
                           "test/run command and its outcome")
        return True, ""

    # -- Report ------------------------------------------------------------------------
    def report(self, run, state):
        log_lines = []
        for e in run.log:
            mark = "ok" if e.get("ok") else f"FAILED ({e.get('note') or 'error'})"
            log_lines.append(f"{e['n']}. {e['action']} -> {str(e['result'])[:300]} [{mark}]")
        snaps = run.info.get("snapshots") or []
        snap_lines = [f"  [{s['phase']}] {s['summary']}" for s in snaps]
        stack = run.info.get("stack") or "(the model's call)"
        user = (f"Task: {run.task}\nKind: {DEV_KINDS[run.kind]['label']}\n"
                f"Stack: {stack}\n"
                f"Phase snapshots:\n" + ("\n".join(snap_lines) or "  (none)")
                + "\n\nStep log:\n" + "\n".join(log_lines))
        res = engine.ask_model(run, "Report", "writing", REPORT_SYSTEM, user)
        if not res.ok:
            body = ("Here's what happened, from the step log:\n"
                    + "\n".join(log_lines[-8:]))
        else:
            run.info["_report_provider"] = res.provider
            body = res.text.strip()
        footer = []
        if snaps:
            footer.append("Phases completed: "
                          + " -> ".join(s["phase"] for s in snaps))
        for c in (run.info.get("commands") or [])[-3:]:
            footer.append(f"Ran: {c['command']} -> "
                          + ide_script._norm(c["output"])[:160])
        if run.status != "done":
            footer.append("Step log (raw):")
            footer += [f"  {line}" for line in log_lines[-6:]] \
                if log_lines else ["  (no actions ran -- nothing was changed)"]
        return body + ("\n" + "\n".join(footer) if footer else "")


SCRIPT = DevScript()


def run(task="", effort="auto", resume_id="", answer=""):
    """Entry point used by agent_tools.ide_run_dev_task."""
    return engine.run_task(SCRIPT, task=task, effort=effort,
                           resume_id=resume_id, answer=answer)
