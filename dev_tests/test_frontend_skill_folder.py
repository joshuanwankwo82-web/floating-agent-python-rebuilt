"""Frontend skill folder: frontend_skill/ + frontend_kit.py + the five
ide_frontend_* / skill tools.

Follow-up 24 extracted taste-skill into Friday. Follow-up 25 restructured it into three
pillars of compulsory, step-by-step skills: appearance/, interface/, workflow/, plus
PROJECT_TYPE.md (landing, marketing, SPA, web app). Covers, with no live model call and
no Qt window:

  1. Structure: the three pillars and their step folders in the user's order; the top
     files (INDEX, PROJECT_TYPE, OPERATING_RULES); the pillar READMEs; named styles.
  2. House shape: every skill has a "Step N (compulsory for: ...)" header, Senior
     practice, In Friday and Done when. Step ids are unique and follow folder order.
     INDEX names every skill file, and every path the docs mention exists.
  3. PROJECT_TYPE: the four types, the selector questions, the compulsory table, and
     normalize_project_type aliases.
  4. resolve_skill / read_skill: new paths, short names, pillars, styles, source/<name>,
     library files, the legacy phase paths, unknown names, _kit not readable.
  5. deal: kinds, moments per kind and length, history, project_type trimming for SPA
     and web app, bad kind.
  6. install_kit: the effects flag gates effects/, components/ and scenes/; 12 moments;
     keep vs overwrite.
  7. check_page: a bad snippet FAILs; a clean page passes; the project type skips
     website-only rules; zoom-blocked and head-dup checks.
  8. The agent tools on a temp workspace (a stand-in IDE app): each tool works, stays in
     the workspace, passes project_type, and is registered everywhere.
  9. Docs: every ide_* / browser_* name is a real tool; no ide_take_screenshot; no
     stale frontend_skills/ or phase-folder paths in Friday's prompts.

Run:
    python dev_tests/test_frontend_skill_folder.py
"""
import json
import os
import re
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "ide"))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import frontend_kit as fk  # noqa: E402

SK = fk.SKILLS_DIR
PILLARS = {
    "appearance": ["01_design_tokens", "02_layout_geometry", "03_motion_effects",
                   "04_visual_assets", "05_named_styles"],
    "interface": ["01_component_states", "02_user_feedback", "03_accessibility",
                  "04_dynamic_controls"],
    "workflow": ["01_architecture_setup", "02_content_strategy", "03_state_and_data",
                 "04_build_and_verify", "05_delivery_hygiene"],
}
NEW_TOOLS = ["ide_list_frontend_skills", "ide_get_frontend_skill_doc",
             "ide_frontend_deal", "ide_frontend_install_kit",
             "ide_frontend_check_page"]
TOP = ("INDEX.md", "PROJECT_TYPE.md", "OPERATING_RULES.md")


def _read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def _skill_files():
    return [rel for rel, _ in fk.list_skills()]


def _step_skills():
    """Skill files that are steps: everything except top files, READMEs, named styles."""
    return [r for r in _skill_files()
            if r not in TOP and not r.endswith("README.md")
            and not r.startswith("appearance/05_named_styles/")]


def _step_id(rel):
    m = re.search(r"\*\*Step (\d+)\.(\d+) \(compulsory for: ", _read(os.path.join(SK, rel)))
    return (int(m.group(1)), int(m.group(2))) if m else None


class Structure(unittest.TestCase):
    def test_folder_name_and_old_gone(self):
        self.assertTrue(SK.endswith("frontend_skill"))
        self.assertFalse(os.path.exists(os.path.join(ROOT, "frontend_skills")))

    def test_pillars_and_steps(self):
        for pillar, subs in PILLARS.items():
            pdir = os.path.join(SK, pillar)
            self.assertTrue(os.path.isfile(os.path.join(pdir, "README.md")), pillar)
            have = sorted(d for d in os.listdir(pdir) if os.path.isdir(os.path.join(pdir, d)))
            self.assertEqual(have, subs, pillar)
            for sub in subs:
                mds = [f for f in os.listdir(os.path.join(pdir, sub)) if f.endswith(".md")]
                self.assertTrue(mds, f"{pillar}/{sub} is empty")
        for f in TOP:
            self.assertTrue(os.path.isfile(os.path.join(SK, f)), f)
        # no leftover phase folders at the top
        for d in os.listdir(SK):
            self.assertFalse(re.match(r"^\d\d_", d), d)

    def test_user_named_topics_present(self):
        want = {
            "appearance/01_design_tokens/01_tokens_and_base.md",
            "appearance/02_layout_geometry/01_grid_edges_and_sections.md",
            "appearance/03_motion_effects/01_motion_system.md",
            "appearance/04_visual_assets/01_photographs.md",
            "interface/01_component_states/02_state_matrix.md",
            "interface/02_user_feedback/01_feedback_patterns.md",
            "interface/03_accessibility/01_accessibility_checklist.md",
            "interface/04_dynamic_controls/01_interactive_controls.md",
            "workflow/01_architecture_setup/03_project_setup.md",
            "workflow/03_state_and_data/01_state_model.md",
            "workflow/04_build_and_verify/01_build_sequence.md",
            "workflow/05_delivery_hygiene/02_code_and_file_hygiene.md",
        }
        self.assertEqual(want - set(_skill_files()), set())

    def test_named_styles_and_source(self):
        st = os.path.join(SK, "appearance", "05_named_styles")
        names = os.listdir(st)
        for want in ("README.md", "LICENSE-classics.txt", "soft_high_end", "minimalist",
                     "brutalist", "gpt_taste", "stitch", "taste_v1", "taste_v2"):
            self.assertTrue(any(want in n for n in names), want)
        src = os.path.join(SK, "_source", "taste-skill")
        for f in ("SKILL.md", "LICENSE"):
            self.assertTrue(os.path.isfile(os.path.join(src, f)), f)
        for lib in ("palettes.json", "type.json", "heroes.json", "moments.json"):
            json.loads(_read(os.path.join(src, "library", lib)))


class HouseShape(unittest.TestCase):
    def test_every_step_skill_has_the_shape(self):
        for rel in _step_skills():
            text = _read(os.path.join(SK, rel))
            self.assertTrue(text.startswith("# "), rel)
            self.assertIsNotNone(_step_id(rel), f"{rel}: no 'Step N.M (compulsory for: …)' header")
            for part in ("Senior practice", "In Friday", "Done when"):
                self.assertIn(part, text, f"{rel} lacks '{part}'")
        for rel in ("PROJECT_TYPE.md", "OPERATING_RULES.md"):
            text = _read(os.path.join(SK, rel))
            self.assertIn("compulsory for:", text, rel)
            for part in ("Senior practice", "In Friday", "Done when"):
                self.assertIn(part, text, f"{rel} lacks '{part}'")

    def test_step_ids_unique_and_ordered(self):
        ids = [_step_id(r) for r in _step_skills()]
        self.assertEqual(len(ids), len(set(ids)), "duplicate step ids")
        self.assertEqual(ids, sorted(ids), "list_skills order != step order")
        # file numbering inside each folder follows the step's minor number
        for rel in _step_skills():
            n = int(os.path.basename(rel)[:2])
            self.assertEqual(n, _step_id(rel)[1], rel)

    def test_index_covers_everything(self):
        index = fk.index_text()
        for rel in _step_skills():
            self.assertIn(os.path.basename(rel), index, f"INDEX doesn't name {rel}")
        for step in range(1, 16):
            self.assertRegex(index, r"\|\s*\*\*%d\*\*\s*\|" % step)
        for pillar in PILLARS:
            self.assertIn(pillar + "/", index)

    def test_every_doc_path_exists(self):
        bad = []
        for rel in _skill_files():
            text = _read(os.path.join(SK, rel))
            for m in re.findall(r"((?:workflow|appearance|interface)/\d\d_[\w]+(?:/[\w.-]+)?)", text):
                m = m.rstrip(".")
                p = os.path.join(SK, m)
                if not (os.path.exists(p) or os.path.exists(p + ".md")):
                    bad.append((rel, m))
        self.assertEqual(bad, [])

    def test_no_stale_phase_paths(self):
        stale = re.compile(r"(?<![\w/])(01_discovery|03_information_architecture|04_design_system|"
                           r"05_layout|06_components|07_imagery_and_grounds|08_motion|09_tech_effects|"
                           r"10_accessibility|11_performance|12_quality_gate|13_handoff|"
                           r"00_operating_rules)\b|frontend_skills/|`styles/(0\d|README)")
        for rel in _skill_files():
            if rel.startswith("appearance/05_named_styles/0"):
                continue   # verbatim upstream text
            m = stale.search(_read(os.path.join(SK, rel)))
            self.assertIsNone(m, f"{rel}: stale path {m and m.group(0)}")


class ProjectType(unittest.TestCase):
    def test_selector_content(self):
        text = fk.project_type_text()
        for t in ("landing", "marketing", "SPA", "web app"):
            self.assertIn(t, text)
        self.assertIn("quick prompt", text.lower())
        for step in ("3.1", "5.1", "7.2", "10.2", "14.3", "15.3"):
            self.assertIn(step, text)

    def test_normalize(self):
        cases = {"Landing page": "landing", "one-pager": "landing", "website": "marketing",
                 "Marketing site": "marketing", "SPA": "spa", "single page app": "spa",
                 "webapp": "web app", "web_app": "web app", "Dashboard": "web app",
                 "": "", "banana": ""}
        for raw, want in cases.items():
            self.assertEqual(fk.normalize_project_type(raw), want, raw)


class Resolve(unittest.TestCase):
    CASES = {
        "INDEX": "INDEX.md",
        "PROJECT_TYPE": "PROJECT_TYPE.md",
        "project type": "PROJECT_TYPE.md",
        "OPERATING_RULES": "OPERATING_RULES.md",
        "appearance/02_layout_geometry/02_heroes": "appearance/02_layout_geometry/02_heroes.md",
        "heroes": "appearance/02_layout_geometry/02_heroes.md",
        "state matrix": "interface/01_component_states/02_state_matrix.md",
        "forms": "interface/02_user_feedback/02_forms_and_validation.md",
        "routing": "workflow/03_state_and_data/03_routing_and_urls.md",
        "project setup": "workflow/01_architecture_setup/03_project_setup.md",
        "finish gate": "workflow/04_build_and_verify/03_finish_gate.md",
        "moments": "appearance/03_motion_effects/02_moments.md",
        "appearance": "appearance/README.md",
        "interface": "interface/README.md",
        "workflow": "workflow/README.md",
        "brutalist": "appearance/05_named_styles/03_brutalist.md",
        "palettes.json": "_source/taste-skill/library/palettes.json",
        "heroes.json": "_source/taste-skill/library/heroes.json",
        "source/SKILL": "_source/taste-skill/SKILL.md",
        "source/motion": "_source/taste-skill/references/motion.md",
        # legacy phase-numbered paths keep working
        "frontend_skills/05_layout/02_heroes": "appearance/02_layout_geometry/02_heroes.md",
        "12_quality_gate/01_finish_gate.md": "workflow/04_build_and_verify/03_finish_gate.md",
        "04_design_system/04_navigation_footer_forms_head": "appearance/02_layout_geometry/03_navigation_and_footer.md",
        "styles/03_brutalist": "appearance/05_named_styles/03_brutalist.md",
        "frontend_skill/interface/03_accessibility/01_accessibility_checklist":
            "interface/03_accessibility/01_accessibility_checklist.md",
    }

    def test_cases(self):
        for name, want in self.CASES.items():
            p = fk.resolve_skill(name)
            self.assertIsNotNone(p, name)
            self.assertEqual(fk._rel(p), want, name)

    def test_source_names(self):
        for name in ("source/hero-split", "source/in-page", "source/sections-library"):
            p = fk.resolve_skill(name)
            self.assertIsNotNone(p, name)
            self.assertTrue(fk._rel(p).startswith("_source/"), name)

    def test_read_unknown_and_kit(self):
        rel, text = fk.read_skill("copy rules")
        self.assertEqual(rel, "workflow/02_content_strategy/01_copy_rules.md")
        self.assertIn("# ", text)
        rel, text = fk.read_skill("zz-no-such-skill-zz")
        self.assertIsNone(rel)
        self.assertIn("No frontend skill matches", text)
        self.assertIsNone(fk.read_skill("_kit/assets/system.css")[0])
        self.assertIsNone(fk.resolve_skill("../agent_tools.py"))


class Deal(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.hist = os.path.join(self.tmp, ".friday", "design-history.json")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_kinds(self):
        for kind in fk.KINDS:
            d = fk.deal(kind, seed=1, record=False)
            self.assertEqual(d["kind"], kind)
            self.assertEqual(len(d["palettes"]), 3)
            self.assertTrue(d["types"])
            self.assertTrue(d["hero"])
            for p in d["palettes"]:
                self.assertFalse(fk.is_violet(p["accent"]), p)

    def test_moments_follow_kind_and_length(self):
        tech_only = {"counter-rolls", "cursor-spotlight", "giant-type-pass", "iris-opens",
                     "letters-assemble", "line-carries-colour", "liquid-type", "marquee-row",
                     "liquid-hover"}
        for seed in range(6):
            d = fk.deal("place", trade="bakery", seed=seed, record=False)
            self.assertFalse({m["id"] for m in d["moments"]} & tech_only)
            self.assertEqual(len(d["moments"]), 1)
            d2 = fk.deal("software", seed=seed, record=False, long_page=True)
            self.assertEqual(len(d2["moments"]), 2)

    def test_project_type_trims_for_apps(self):
        for pt in ("spa", "web app", "dashboard"):
            d = fk.deal("software", trade="devtool", seed=4, record=False, project_type=pt)
            self.assertTrue(d["app"])
            self.assertIsNone(d["hero"])
            self.assertEqual(d["moments"], [])
            self.assertEqual(set(d["parts"]), {"buttons", "mark"})
            self.assertEqual(len(d["palettes"]), 3)
            text = fk.format_deal(d)
            self.assertIn("HERO: none", text)
            self.assertIn(":root", text)
            self.assertNotIn("SECTION PARTS", text)
        d = fk.deal("place", trade="bakery", seed=4, record=False, project_type="landing")
        self.assertFalse(d["app"])
        self.assertTrue(d["hero"])
        self.assertIn("landing page", fk.format_deal(d))

    def test_history(self):
        d1 = fk.deal("place", trade="bakery", history_path=self.hist, seed=3)
        self.assertTrue(os.path.isfile(self.hist))
        d2 = fk.deal("place", trade="bakery", history_path=self.hist, seed=3)
        self.assertNotEqual(d1["palettes"][0]["id"], d2["palettes"][0]["id"])

    def test_bad_kind(self):
        with self.assertRaises(ValueError):
            fk.deal("zzz-not-a-kind", seed=1, record=False)


class InstallKit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_effects_flag(self):
        plain, _ = fk.install_kit(os.path.join(self.tmp, "a"), include_effects=False)
        tops = {c.split("/")[1] for c in plain}
        for want in ("system.css", "system.js", "starter.html", "ui", "motion", "moments", "diagrams"):
            self.assertIn(want, tops)
        for gated in ("effects", "components", "scenes"):
            self.assertNotIn(gated, tops)
        full, _ = fk.install_kit(os.path.join(self.tmp, "b"), include_effects=True)
        for gated in ("effects", "components", "scenes"):
            self.assertIn(gated, {c.split("/")[1] for c in full})
        self.assertFalse([c for c in full if c.endswith("/demo.html")])
        moments = {c.split("/")[2] for c in plain
                   if c.startswith("assets/moments/") and c.count("/") >= 3}
        self.assertEqual(len(moments), 12, moments)

    def test_keep_and_overwrite(self):
        dest = os.path.join(self.tmp, "c")
        c1, s1 = fk.install_kit(dest)
        self.assertTrue(c1)
        self.assertFalse(s1)
        css = os.path.join(dest, "assets", "system.css")
        with open(css, "w") as fh:
            fh.write("/* mine */")
        c2, s2 = fk.install_kit(dest)
        self.assertFalse(c2)
        self.assertEqual(len(s2), len(c1))
        self.assertEqual(_read(css), "/* mine */")
        fk.install_kit(dest, overwrite=True)
        self.assertNotEqual(_read(css), "/* mine */")


BAD = """<!doctype html><html><head><title>x</title></head><body>
<h1>Welcome to the future!</h1><h4>Where innovation meets design</h4>
<img src="a.jpg"><input type="text">
<a href="#nowhere">Learn more</a>
<p style="color:#8b5cf6">Unleash seamless synergy. Lorem ipsum.</p>
<div tabindex="3" class="reveal" data-aos="fade-up">x</div>
</body></html>"""

GOOD = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hollow Bakery, Lagos</title>
<meta name="description" content="Sourdough and pastries baked each morning on Allen Avenue, Ikeja.">
<meta name="theme-color" content="#f6f0eb">
<link rel="icon" href="/favicon.svg"></head><body>
<header><a href="#main" class="skip">Skip to content</a></header>
<main id="main"><h1>Sourdough baked each morning on Allen Avenue</h1>
<p>Open from seven. Order by noon for collection the same day.</p>
<h2 id="visit">Visit</h2><p>12 Allen Avenue, Ikeja. Monday to Saturday.</p>
<a href="#visit">Opening hours</a></main>
<footer><h3>Contact</h3><a href="tel:+2348000000000">+234 800 000 0000</a></footer>
</body></html>"""


class CheckPage(unittest.TestCase):
    def test_bad_snippet_fails(self):
        r = fk.check_page(html=BAD, kind="service")
        self.assertGreater(r["fails"], 3)
        ids = {f["id"] for f in r["findings"]}
        for want in ("lang", "alt", "label", "links"):
            self.assertTrue(any(want in i for i in ids), (want, ids))
        self.assertTrue(fk.format_check(r, "bad.html").startswith("CHECK: FAIL"))

    def test_good_page(self):
        r = fk.check_page(html=GOOD, kind="service", project_type="landing")
        self.assertEqual(r["fails"], 0, fk.format_check(r, "good.html"))
        self.assertTrue(r["website"])
        self.assertEqual(r["project_type"], "landing")

    def test_page_model_runs(self):
        p = os.path.join(SK, "_source", "taste-skill", "page-models", "in-page.html")
        r = fk.check_page(path=p, kind="software")
        self.assertIn(r["verdict"].split()[0], ("PASS", "FAIL"))

    def test_project_type_skips_website_rules(self):
        site = fk.check_page(html=GOOD, kind="service", project_type="marketing")
        app = fk.check_page(html=GOOD, kind="software", project_type="spa")
        self.assertIn("share-meta", {f["id"] for f in site["findings"]})
        self.assertNotIn("share-meta", {f["id"] for f in app["findings"]})
        self.assertFalse(app["website"])
        self.assertIn("project: spa", fk.format_check(app, "x.html"))
        self.assertTrue(any("state matrix" in n for n in app["not_checked"]))
        # project type given as the kind still works
        self.assertFalse(fk.check_page(html=GOOD, kind="web app")["website"])

    def test_zoom_and_head_dup(self):
        html = GOOD.replace("initial-scale=1", "initial-scale=1, maximum-scale=1") \
                   .replace("Sourdough and pastries baked each morning on Allen Avenue, Ikeja.",
                            "Hollow Bakery, Lagos")
        ids = {(f["id"], f["level"]) for f in fk.check_page(html=html, kind="place")["findings"]}
        self.assertIn(("zoom-blocked", "FAIL"), ids)
        self.assertIn(("head-dup", "WARN"), ids)


class AgentTools(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import agent_tools as at
        from friday_ide.core import WorkspaceFS
        cls.at = at
        cls.ws = tempfile.mkdtemp(prefix="fkws_")
        ws = cls.ws
        # Friday's own state home for this test run: design-deal history
        # must land HERE, never inside the user's project.
        cls.home = tempfile.mkdtemp(prefix="fkhome_")
        cls._prev_home_env = os.environ.get("FRIDAY_MEMORY_PATH")
        os.environ["FRIDAY_MEMORY_PATH"] = cls.home

        class App:
            root_dir = ws
            _pending_agent_writes = {}

            def run_later(self, ms, fn):
                fn()

        app = App()
        app.fs = WorkspaceFS(app)
        app.fs._sync = lambda: None
        cls._prev = at._ide_app
        at._ide_app = app

    @classmethod
    def tearDownClass(cls):
        cls.at._ide_app = cls._prev
        if cls._prev_home_env is None:
            os.environ.pop("FRIDAY_MEMORY_PATH", None)
        else:
            os.environ["FRIDAY_MEMORY_PATH"] = cls._prev_home_env
        shutil.rmtree(cls.ws, ignore_errors=True)
        shutil.rmtree(cls.home, ignore_errors=True)

    def test_off_agent_mode(self):
        at = self.at
        saved, at._ide_app = at._ide_app, None
        try:
            for name in NEW_TOOLS:
                fn = at.TOOL_FUNCTIONS[name]
                arg = {"ide_get_frontend_skill_doc": ("x",), "ide_frontend_deal": ("place",)}
                self.assertIn("isn't open", fn(*arg.get(name, ())), name)
        finally:
            at._ide_app = saved

    def test_list_and_doc(self):
        out = self.at.ide_list_frontend_skills()
        self.assertIn("workflow/05_delivery_hygiene/03_report.md", out)
        self.assertIn("interface/01_component_states/02_state_matrix.md", out)
        self.assertLess(out.index("PROJECT_TYPE.md"), out.index("appearance/01_design_tokens"))
        doc = self.at.ide_get_frontend_skill_doc("finish gate")
        self.assertTrue(doc.startswith("[frontend_skill/workflow/04_build_and_verify/03_finish_gate.md]"))
        self.assertIn("landing", self.at.ide_get_frontend_skill_doc("PROJECT_TYPE"))
        self.assertIn("No frontend skill matches", self.at.ide_get_frontend_skill_doc("zz-none-zz"))

    def test_frontend_skill_appends_index_and_selector(self):
        s = self.at.ide_get_frontend_skill()
        self.assertIn("Professional Frontend Agent Operating Standard", s)
        self.assertIn("compulsory sequence", s)
        self.assertIn("PROJECT_TYPE: pick the project type first", s)

    def test_deal_install_check(self):
        at = self.at
        out = at.ide_frontend_deal("place", trade="bakery", has="photo", project_type="landing")
        self.assertIn("PALETTES", out)
        self.assertIn("landing page", out)
        # The design-deal history lives in Friday's OWN home, keyed by the
        # workspace -- the user's project must NOT gain a .friday folder.
        self.assertFalse(os.path.exists(os.path.join(self.ws, ".friday")))
        hist_files = os.listdir(os.path.join(self.home, "design-history"))
        self.assertEqual(len(hist_files), 1)
        with open(os.path.join(self.home, "design-history", hist_files[0]),
                  encoding="utf-8") as fh:
            self.assertIn("palettes", fh.read())

    def test_agent_listings_hide_fridays_own_dirs(self):
        # fs.list / fs.tree show the USER'S project: .friday and
        # .friday_trash never appear (old projects included).
        from friday_ide.core import WorkspaceFS

        class App:
            root_dir = self.ws

            def run_later(self, ms, fn):
                fn()

        fs = WorkspaceFS(App())
        os.makedirs(os.path.join(self.ws, ".friday"), exist_ok=True)
        os.makedirs(os.path.join(self.ws, ".friday_trash"), exist_ok=True)
        with open(os.path.join(self.ws, ".friday", "x.json"), "w") as fh:
            fh.write("{}")
        with open(os.path.join(self.ws, ".friday_trash", "gone.txt"), "w") as fh:
            fh.write("x")
        with open(os.path.join(self.ws, "index.html"), "w") as fh:
            fh.write("<html></html>")
        self.assertEqual(fs.list("."), ["index.html"])
        self.assertEqual(fs.tree(), ["index.html"])
        self.assertTrue(os.path.exists(os.path.join(self.ws, ".friday", "x.json")))

    def test_deal_history_migrates_from_old_projects(self):
        # A project that still carries the old in-project
        # .friday/design-history.json keeps its palette memory: the first
        # deal copies it out to the new home (the leftover folder stays
        # the user's to delete).
        old = os.path.join(self.ws, ".friday", "design-history.json")
        os.makedirs(os.path.dirname(old), exist_ok=True)
        with open(old, "w", encoding="utf-8") as fh:
            fh.write('{"palettes": ["old-project-memory"], "types": [],'
                     ' "dealt": [], "heroes": [], "moments": []}')
        at = self.at
        self.addCleanup(shutil.rmtree, os.path.join(self.ws, ".friday"),
                        ignore_errors=True)   # "the user deleted the leftover"
        at.ide_frontend_deal("software", trade="devtools", project_type="web app")
        hist_files = os.listdir(os.path.join(self.home, "design-history"))
        self.assertTrue(hist_files)
        with open(os.path.join(self.home, "design-history", hist_files[0]),
                  encoding="utf-8") as fh:
            self.assertIn("old-project-memory", fh.read())
        app = at.ide_frontend_deal("software", trade="fintech", project_type="web app", record=False)
        self.assertIn("HERO: none", app)
        self.assertIn("Error", at.ide_frontend_deal("zzz"))
        msg = at.ide_frontend_install_kit("site/assets")
        self.assertIn("Installed", msg)
        self.assertTrue(os.path.isfile(os.path.join(self.ws, "site", "assets", "system.css")))
        self.assertFalse(os.path.isdir(os.path.join(self.ws, "site", "assets", "effects")))
        self.assertIn("Error", at.ide_frontend_install_kit("../outside"))
        self.assertFalse(os.path.exists(os.path.join(os.path.dirname(self.ws), "outside")))
        with open(os.path.join(self.ws, "bad.html"), "w") as fh:
            fh.write(BAD)
        rep = at.ide_frontend_check_page("bad.html", "service")
        self.assertTrue(rep.startswith("CHECK: FAIL"), rep[:200])
        with open(os.path.join(self.ws, "app.html"), "w") as fh:
            fh.write(GOOD)
        rep_app = at.ide_frontend_check_page("app.html", "software", project_type="spa")
        self.assertIn("project: spa", rep_app)
        self.assertIn("Error", at.ide_frontend_check_page("../../etc/passwd"))
        self.assertIn("doesn't exist", at.ide_frontend_check_page("nope.html"))

    def test_registered_everywhere(self):
        at = self.at
        import inspect
        from tool_schemas import TOOL_SCHEMAS
        import permissions
        gem = {f.__name__ for f in at.GEMINI_TOOLS}
        schemas = {s["function"]["name"]: s["function"]["parameters"] for s in TOOL_SCHEMAS}
        kinds = set().union(*at._TOOL_STEP_KINDS.values())
        for name in NEW_TOOLS:
            self.assertIn(name, gem)
            self.assertIn(name, at.TOOL_FUNCTIONS)
            self.assertIn(name, schemas)
            self.assertEqual(set(schemas[name]["properties"]),
                             set(inspect.signature(at.TOOL_FUNCTIONS[name]).parameters), name)
            self.assertIn(name, kinds)
            self.assertEqual(permissions.permission_for_tool(name), "workspace")
        active = {f.__name__ for f in at.get_active_gemini_tools()}
        self.assertEqual(set(NEW_TOOLS) - active, set())
        self.assertIn("project_type", schemas["ide_frontend_deal"]["properties"])
        self.assertIn("project_type", schemas["ide_frontend_check_page"]["properties"])
        lbl = at._step_label_for_tool("ide_frontend_check_page", {"path": "index.html"}, "done")
        self.assertIn("index.html", lbl)


class Docs(unittest.TestCase):
    def test_tool_names_real(self):
        import agent_tools as at
        known = set(at.TOOL_FUNCTIONS)
        docs = [os.path.join(SK, r) for r in _skill_files()]
        docs += [os.path.join(ROOT, "development_skill.md")]
        missing = {}
        for p in docs:
            if not os.path.isfile(p):
                continue
            text = _read(p)
            self.assertNotIn("ide_take_screenshot", text, p)
            for name in set(re.findall(r"\b((?:ide|browser)_[a-z_]+)\b", text)):
                if name not in known:
                    missing.setdefault(name, []).append(os.path.relpath(p, ROOT))
        self.assertEqual(missing, {})


def _guidance_text():
    src = _read(os.path.join(ROOT, "agent_overlay.py"))
    i = src.index("IDE_CHAT_PROGRESS_GUIDANCE = (")
    return src[i:src.index("\n)\n", i)]


class Prompts(unittest.TestCase):
    def test_new_folder_everywhere(self):
        for rel in ("development_skill.md", "ARCHITECTURE.md",
                    "ide/WALKTHROUGH.md", "docs/IDE.md"):
            text = _read(os.path.join(ROOT, rel))
            self.assertNotIn("frontend_skills/", text, rel)
            self.assertIn("frontend_skill/", text, rel)
        for rel in ("development_skill.md",):
            text = _read(os.path.join(ROOT, rel))
            self.assertIn("PROJECT_TYPE.md", text, rel)
            for pillar in ("appearance/", "interface/", "workflow/"):
                self.assertIn(pillar, text, rel)
        g = _guidance_text()
        self.assertIn("PROJECT_TYPE", g)
        self.assertIn("project_type", g)


if __name__ == "__main__":
    prog = unittest.main(exit=False, verbosity=1)
    sys.stdout.flush()
    os._exit(0 if prog.result.wasSuccessful() else 1)
