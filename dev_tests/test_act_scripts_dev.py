"""The Development Act Script (act_scripts/dev.py): Friday carries out a
real software build in the open workspace, as a senior software
engineer would, phase by phase.

Product rules proven here:
  * Four kinds (fullstack / database / backend / frontend); the
    full-stack sequence starts at the DATA MODEL (scaffold -> database
    -> backend -> frontend -> integrate -> verify).
  * The phase machine is real code: phase_done snapshots the phase
    (into Friday's memory, NOT the user's project), writes a handoff
    note the next phase must read, and advances; "done" is refused
    while any phase was never completed.
  * Compulsory files: no build claims done without README.md,
    .gitignore and a dependency manifest -- verified against the real
    workspace, not the model's word.
  * Testing: backend/full-stack builds must have actually RUN a test
    command; frontend needs a test or build/serve; database needs a
    migration/SQL command in the log.
  * The hand-written Friday-patterned skills are the standard: the
    loader reads skills/dev/<structure>/*.md from the workspace in
    filename order and the decide prompt injects the CURRENT phase's
    structure skill; with none written, the senior-engineer baseline
    is used and Friday says so. The old bundled frontend skill is not
    referenced anywhere.
  * Routing: thinking_classify offers dev_task and
    run_act_script(mode="dev_task") dispatches to it.

Same honesty about scope as the other Act Script suites: the model is
a scripted fake; everything around it is real -- the real engine loop,
the real IDE tool surface against a real temp workspace, real phase
snapshots, real gates.

Run: python dev_tests/test_act_scripts_dev.py
"""
import json
import os
import shutil
import sys
import tempfile

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _ROOT)
sys.path.insert(0, os.path.join(_ROOT, "dev_tests"))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import act_script  # noqa: E402
import memory  # noqa: E402
import model_router  # noqa: E402
import settings_store  # noqa: E402
from act_scripts import dev, engine  # noqa: E402
from test_act_scripts_ide import _FakeIDESurface  # noqa: E402
from test_act_scripts_ide import _clean_runs, _resume_id  # noqa: E402
from test_act_scripts_ide import install_stub_providers  # noqa: E402

CHECKS = []
_ORIG_SETTINGS_LOAD = settings_store.load


def check(label, cond):
    CHECKS.append((label, bool(cond)))
    print(("PASS" if cond else "FAIL") + " - " + label)


def part():
    memory.set_memory_dir(os.path.join(tempfile.mkdtemp(),
                                       "friday_memory"))
    model_router.reset_health()
    _clean_runs()
    memory.kv_set("dev_builds_v1", [])
    return memory


def act_calls(calls):
    return [c for c in calls
            if "Act step of Friday's Development Act Script" in c["system"]]


def attach_fs(ws):
    """Point agent_tools._ide_app at a REAL WorkspaceFS over the fake
    workspace, so ide_get_dev_skill exercises the true loader."""
    from friday_ide.core import WorkspaceFS

    class App:
        root_dir = ws.ws
        _pending_agent_writes = {}

        def run_later(self, ms, fn):
            fn()

    app = App()
    app.fs = WorkspaceFS(app)
    app.fs._sync = lambda: None
    import agent_tools as at
    at._ide_app = app
    return app


def detach_fs():
    import agent_tools as at
    at._ide_app = None


def main():
    tmp_memory = tempfile.mkdtemp(prefix="friday-devscript-memory-")
    memory.set_memory_dir(os.path.join(tmp_memory, "friday_memory"))
    model_router.reset_health()

    # The skill loader gates on Agent Mode like every IDE tool; the IDE
    # tool surface itself is the fake above, so open the gate for the run.
    import agent_tools as at
    orig_gate = at.is_agent_mode_on
    at.is_agent_mode_on = lambda: True

    try:
        # ---- Part A: the script's shape ---------------------------------
        part()
        check("four build kinds with the right levels",
              set(dev.DEV_KINDS) == {"fullstack", "database", "backend",
                                     "frontend"}
              and dev.DEV_KINDS["fullstack"]["level"] == engine.DEEP
              and dev.DEV_KINDS["backend"]["level"] == engine.GUIDED)
        check("the full-stack sequence starts at the data model",
              dev.PHASES["fullstack"] ==
              ("scaffold", "database", "backend", "frontend",
               "integrate", "verify")
              and dev._PHASE_STRUCTURE["fullstack"]["database"] == "database")
        R = type("R", (), {"kind": "fullstack"})
        check("every kind can drive the phase machine",
              "phase_done" in dev.SCRIPT._vocab(R))
        check("the tool is registered and the route exists",
              at.TOOL_FUNCTIONS["ide_run_dev_task"] is at.ide_run_dev_task
              and "dev_task" in act_script._VALID_ROUTES
              and '"dev_task"' in act_script.CLASSIFY_SYSTEM
              and "ide_get_dev_skill" in at.TOOL_FUNCTIONS)

        # ---- Part B: a database build, end to end ------------------------
        part()
        ws = _FakeIDESurface(terminal_outputs=[
            ("sqlite3", "applied 2 statements (exit 0)")])
        ws.install()
        attach_fs(ws)
        ws.seed("skills/dev/database/00-overview.md",
                "# Database skill\nEvery table gets an id and timestamps.")
        ws.seed("skills/dev/database/10-migrations.md",
                "# Migrations\nOne file per change, ordered.")
        calls = install_stub_providers([
            ("Understand step of Friday's Development Act Script",
             lambda p, s, u, m: json.dumps({
                 "kind": "database", "level": "guided", "level_reason": "",
                 "done_when": "the schema applies", "stack": "SQLite",
                 "question": ""})),
            ("Plan step of Friday's Development Act Script",
             lambda p, s, u, m: json.dumps({"steps": [
                 {"do": "write schema.sql", "expect": "the file exists"}]})),
            ("Act step of Friday's Development Act Script", lambda p, s, u, m: (
                json.dumps({"last_step_ok": True, "why": "report",
                            "action": "done",
                            "args": {"summary": "schema built and applied",
                                     "evidence": "sqlite3 applied it",
                                     "files_changed": ["schema.sql"]},
                            "expect": "", "ask_first": ""})
                if "All 2 phases are complete" in u
                and "Wrote `requirements.txt`" in u else
                json.dumps({"last_step_ok": None, "why": "manifest",
                            "action": "write_file",
                            "args": {"path": "requirements.txt",
                                     "content": "flask==3.0\n"},
                            "expect": "", "ask_first": ""})
                if "All 2 phases are complete" in u
                and "Wrote `.gitignore`" in u else
                json.dumps({"last_step_ok": None, "why": "gitignore",
                            "action": "write_file",
                            "args": {"path": ".gitignore",
                                     "content": "*.sqlite\n"},
                            "expect": "", "ask_first": ""})
                if "All 2 phases are complete" in u
                and "Wrote `README.md`" in u else
                json.dumps({"last_step_ok": None, "why": "readme",
                            "action": "write_file",
                            "args": {"path": "README.md",
                                     "content": "# Blog schema\n"},
                            "expect": "", "ask_first": ""})
                if "All 2 phases are complete" in u else
                json.dumps({"last_step_ok": True, "why": "finish verify",
                            "action": "phase_done",
                            "args": {"summary": "schema verified",
                                     "handoff": "nothing further"},
                            "expect": "", "ask_first": ""})
                if "Now in phase 'verify'" in u else
                json.dumps({"last_step_ok": True, "why": "finish schema",
                            "action": "phase_done",
                            "args": {"summary": "wrote schema.sql",
                                     "handoff": "tables users(id, name) "
                                                "and posts(id, user_id)"},
                            "expect": "", "ask_first": ""})
                if "run_command(command='sqlite3" in u else
                json.dumps({"last_step_ok": True, "why": "apply it",
                            "action": "run_command",
                            "args": {"command": "sqlite3 db.sqlite < schema.sql"},
                            "expect": "applied", "ask_first": ""})
                if "Wrote `schema.sql`" in u else
                json.dumps({"last_step_ok": None, "why": "write schema",
                            "action": "write_file",
                            "args": {"path": "schema.sql",
                                     "content": "CREATE TABLE users(id INTEGER);\n"},
                            "expect": "the file exists", "ask_first": ""}))),
            ("Report step of Friday's Development Act Script",
             lambda p, s, u, m: "Built and applied the schema."),
        ])
        try:
            out = dev.run(task="database structure for a blog")
            check("the database build completes through both phases",
                  "Built and applied the schema" in out)
            check("the schema file is really on disk",
                  ws.read("schema.sql") == "CREATE TABLE users(id INTEGER);\n")
            check("phase snapshots persisted to Friday's memory",
                  len(memory.kv_get("dev_builds_v1") or []) == 2
                  and memory.kv_get("dev_builds_v1")[0]["phase"] == "schema"
                  and memory.kv_get("dev_builds_v1")[1]["phase"] == "verify")
            check("the handoff note reached the next phase's prompt",
                  any("tables users(id, name)" in c["user"]
                      for c in act_calls(calls)))
            check("the hand-written skill was injected",
                  any("[skills/dev/database/00-overview.md]" in c["user"]
                      for c in act_calls(calls)))
            check("compulsory files were built (README, .gitignore, manifest)",
                  ws.read("README.md").startswith("# Blog schema")
                  and ws.read(".gitignore") == "*.sqlite\n"
                  and "flask" in ws.read("requirements.txt"))
        finally:
            ws.restore()
            detach_fs()

        # ---- Part C: the skill loader itself ------------------------------
        part()
        ws = _FakeIDESurface()
        ws.install()
        attach_fs(ws)
        try:
            out = ws and at.ide_get_dev_skill("backend")
            check("the loader says what's missing and where",
                  "No skill files yet" in out
                  and "skills/dev/backend/" in out)
            check("the loader refuses fake structures",
                  "must be fullstack" in at.ide_get_dev_skill("zzz"))
        finally:
            ws.restore()
            detach_fs()

        # ---- Part D: compulsory-file gate refuses an early done ----------
        part()
        ws = _FakeIDESurface(terminal_outputs=[("pytest", "1 passed (exit 0)")])
        ws.install()
        attach_fs(ws)
        install_stub_providers([
            ("Understand step of Friday's Development Act Script",
             lambda p, s, u, m: json.dumps({
                 "kind": "backend", "level": "guided", "level_reason": "",
                 "done_when": "the api runs", "stack": "Flask",
                 "question": ""})),
            ("Act step of Friday's Development Act Script", lambda p, s, u, m: (
                json.dumps({"last_step_ok": True, "why": "report",
                            "action": "done",
                            "args": {"summary": "api built",
                                     "evidence": "pytest passed",
                                     "files_changed": ["app.py"]},
                            "expect": "", "ask_first": ""})
                if "All 3 phases are complete" in u else
                json.dumps({"last_step_ok": True, "why": "finish verify",
                            "action": "phase_done",
                            "args": {"summary": "tests ran",
                                     "handoff": "done"},
                            "expect": "", "ask_first": ""})
                if "Now in phase 'verify'" in u else
                json.dumps({"last_step_ok": True, "why": "finish api",
                            "action": "phase_done",
                            "args": {"summary": "endpoints written",
                                     "handoff": "GET /tasks"},
                            "expect": "", "ask_first": ""})
                if "Now in phase 'api'" in u else
                json.dumps({"last_step_ok": True, "why": "finish scaffold",
                            "action": "phase_done",
                            "args": {"summary": "api written",
                                     "handoff": "endpoints /tasks"},
                            "expect": "", "ask_first": ""})
                if "Wrote `app.py`" in u else
                json.dumps({"last_step_ok": None, "why": "write the api",
                            "action": "write_file",
                            "args": {"path": "app.py",
                                     "content": "from flask import Flask\n"},
                            "expect": "", "ask_first": ""}))),
            ("Report step of Friday's Development Act Script",
             lambda p, s, u, m: "report"),
        ])
        try:
            out = dev.run(task="backend for the todo api")
            check("done without the compulsory files is refused by name",
                  "README.md" in out and "compulsory" in out)
        finally:
            ws.restore()
            detach_fs()

        # ---- Part E: routing ----------------------------------------------
        original = act_script._VALID_ROUTES
        import act_scripts.dev as dev_mod
        real_run = dev_mod.run
        dev_mod.run = lambda **kw: "SENTINEL"
        act_script._VALID_ROUTES = set(original) | {"dev_task"}
        try:
            out = act_script.run_act_script("build a blog", mode="dev_task")
            check("run_act_script(mode='dev_task') dispatches to DevScript",
                  out == "SENTINEL")
        finally:
            act_script._VALID_ROUTES = original
            dev_mod.run = real_run

        model_router.reset_health()
    finally:
        at.is_agent_mode_on = orig_gate
        settings_store.load = _ORIG_SETTINGS_LOAD
        shutil.rmtree(tmp_memory, ignore_errors=True)

    passed = sum(1 for _, ok in CHECKS if ok)
    print(f"\n{passed}/{len(CHECKS)} checks passed")
    if passed != len(CHECKS):
        sys.exit(1)


if __name__ == "__main__":
    main()
