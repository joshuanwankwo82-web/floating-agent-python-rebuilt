"""frontend_kit.py -- Friday's frontend skill library: lookup, dealing and kit install.

Qt-free, stdlib-only. It backs the four IDE tools that sit on top of the
``frontend_skill/`` folder (see ``frontend_skill/INDEX.md``):

* ``list_skills()`` / ``index_text()``      -- the catalogue and the workflow
* ``read_skill(name)``                      -- one skill file, by fuzzy name
* ``deal(kind, ...)``                       -- palette + type + hero + section
  parts + motion moment, dealt at random away from this project's history
  (a Python port of taste-skill's ``scripts/start.mjs deal|css``,
  ``assets/layout/deal.mjs`` and ``scripts/moments.mjs pick``)
* ``install_kit(dest_root)``                -- copies the taste-skill CSS/JS
  system (``frontend_skill/_kit/assets``) into a project

Why "dealt, never picked": taste-skill's core finding is that a model
asked to *choose* a palette or a font picks the same few every time
(violet gradients, Inter, a centred hero). Dealing from a curated library,
weighted by the business kind and away from what this project used last,
gives professional variety without taste drift. The colour maths (OKLab,
WCAG contrast) is a straight port of ``assets/effects/fx.js``.

Source material: https://github.com/Leonxlnx/taste-skill (MIT, (c) 2026
Leonxlnx), vendored under ``frontend_skill/_source/taste-skill``.
"""

from __future__ import annotations

import json
import math
import os
import random
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS_DIR = os.path.join(HERE, "frontend_skill")
SOURCE_DIR = os.path.join(SKILLS_DIR, "_source", "taste-skill")
LIBRARY_DIR = os.path.join(SOURCE_DIR, "library")
KIT_DIR = os.path.join(SKILLS_DIR, "_kit")
INDEX_FILE = "INDEX.md"
PROJECT_TYPE_FILE = "PROJECT_TYPE.md"
RULES_FILE = "OPERATING_RULES.md"

# The compulsory sequence (INDEX.md): files list in this order, the
# pillar READMEs ahead of their first step folder.
STEP_ORDER = (
    INDEX_FILE, PROJECT_TYPE_FILE, RULES_FILE,
    "workflow/README.md",
    "workflow/01_architecture_setup/", "workflow/02_content_strategy/",
    "workflow/03_state_and_data/",
    "appearance/README.md",
    "appearance/01_design_tokens/", "appearance/02_layout_geometry/",
    "appearance/03_motion_effects/", "appearance/04_visual_assets/",
    "interface/README.md",
    "interface/01_component_states/", "interface/02_user_feedback/",
    "interface/03_accessibility/", "interface/04_dynamic_controls/",
    "workflow/04_build_and_verify/", "workflow/05_delivery_hygiene/",
    "appearance/05_named_styles/",
)

# Project types (PROJECT_TYPE.md): structure, not look.
PROJECT_TYPES = ("landing", "marketing", "spa", "web app")
APP_PROJECTS = {"spa", "web app"}
_PROJECT_ALIAS = {
    "landing": "landing", "landing page": "landing", "landing-page": "landing",
    "one page": "landing", "one-pager": "landing", "onepager": "landing",
    "launch page": "landing", "waitlist": "landing", "campaign": "landing",
    "marketing": "marketing", "marketing site": "marketing", "marketing website": "marketing",
    "website": "marketing", "site": "marketing", "company site": "marketing",
    "multi-page": "marketing", "multipage": "marketing", "brochure": "marketing",
    "spa": "spa", "single page app": "spa", "single-page app": "spa",
    "single page application": "spa", "single-page application": "spa", "tool": "spa",
    "web app": "web app", "webapp": "web app", "web-app": "web app", "app": "web app",
    "application": "web app", "web application": "web app", "dashboard": "web app",
    "admin": "web app", "portal": "web app", "saas app": "web app",
}


# Paths from the earlier phase-numbered layout (frontend_skills/00..13, styles/)
# keep resolving after the move into appearance/ interface/ workflow/.
_LEGACY_PATHS = {
    "00_operating_rules": "OPERATING_RULES",
    "01_discovery/01_brief_and_kind": "workflow/01_architecture_setup/01_brief_and_kind",
    "01_discovery/02_redesign_audit": "workflow/01_architecture_setup/02_redesign_audit",
    "03_information_architecture/01_page_plan_in_screens": "workflow/01_architecture_setup/04_page_plan_in_screens",
    "03_information_architecture/02_section_recipes": "workflow/01_architecture_setup/05_section_recipes",
    "02_content_strategy/01_copy_rules": "workflow/02_content_strategy/01_copy_rules",
    "02_content_strategy/02_voice_and_page_shape": "workflow/02_content_strategy/02_voice_and_page_shape",
    "02_content_strategy/03_registers": "workflow/02_content_strategy/03_registers",
    "02_content_strategy/04_moves_by_section": "workflow/02_content_strategy/04_moves_by_section",
    "02_content_strategy/05_tells_and_self_edit": "workflow/02_content_strategy/05_tells_and_self_edit",
    "04_design_system/01_tokens_and_base": "appearance/01_design_tokens/01_tokens_and_base",
    "04_design_system/02_colour_and_palettes": "appearance/01_design_tokens/02_colour_and_palettes",
    "04_design_system/03_typography": "appearance/01_design_tokens/03_typography",
    "04_design_system/04_navigation_footer_forms_head": "appearance/02_layout_geometry/03_navigation_and_footer",
    "05_layout/01_grid_edges_and_sections": "appearance/02_layout_geometry/01_grid_edges_and_sections",
    "05_layout/02_heroes": "appearance/02_layout_geometry/02_heroes",
    "06_components/01_cards_and_panels": "interface/01_component_states/01_cards_and_panels",
    "06_components/02_icons_and_logos": "appearance/04_visual_assets/03_icons_and_logos",
    "06_components/03_diagrams": "appearance/04_visual_assets/04_diagrams",
    "07_imagery_and_grounds/01_photographs": "appearance/04_visual_assets/01_photographs",
    "07_imagery_and_grounds/02_backgrounds": "appearance/04_visual_assets/02_backgrounds",
    "08_motion/01_motion_system": "appearance/03_motion_effects/01_motion_system",
    "08_motion/02_moments": "appearance/03_motion_effects/02_moments",
    "09_tech_effects/01_effects_gate_and_budget": "appearance/03_motion_effects/03_effects_gate_and_budget",
    "09_tech_effects/02_creative_parts": "appearance/03_motion_effects/04_creative_parts",
    "09_tech_effects/03_objects": "appearance/03_motion_effects/05_objects",
    "09_tech_effects/04_big_scenes": "appearance/03_motion_effects/06_big_scenes",
    "10_accessibility/01_accessibility_checklist": "interface/03_accessibility/01_accessibility_checklist",
    "11_performance/01_performance_budget": "workflow/04_build_and_verify/02_performance_budget",
    "12_quality_gate/01_finish_gate": "workflow/04_build_and_verify/03_finish_gate",
    "13_handoff/01_report": "workflow/05_delivery_hygiene/03_report",
}


def normalize_project_type(value):
    """'Landing page' -> 'landing', 'webapp'/'dashboard' -> 'web app', '' -> ''."""
    v = re.sub(r"\s+", " ", (value or "").strip().lower().replace("_", " "))
    if not v:
        return ""
    if v in _PROJECT_ALIAS:
        return _PROJECT_ALIAS[v]
    v2 = v.replace("-", " ")
    return _PROJECT_ALIAS.get(v2, "")


def _step_key(rel):
    for i, pref in enumerate(STEP_ORDER):
        if rel == pref or (pref.endswith("/") and rel.startswith(pref)):
            return (i, rel)
    return (len(STEP_ORDER), rel)
HISTORY_REL = os.path.join(".friday", "design-history.json")

# text files the reader will return (skills are .md; the source also
# carries json libraries and hero demo markup worth reading)
_READABLE_EXT = (".md", ".json", ".html", ".css", ".txt")
_MAX_READ_CHARS = 60000


# ---------------------------------------------------------------- catalogue

def _rel(path):
    return os.path.relpath(path, SKILLS_DIR).replace(os.sep, "/")


def list_skills(include_source=False):
    """Every skill file as (relative path, title), workflow order."""
    out = []
    if not os.path.isdir(SKILLS_DIR):
        return out
    for dirpath, dirnames, filenames in os.walk(SKILLS_DIR):
        dirnames[:] = sorted(d for d in dirnames
                             if d != "_kit" and (include_source or d != "_source"))
        for fn in sorted(filenames):
            if not fn.endswith(".md"):
                continue
            p = os.path.join(dirpath, fn)
            title = fn
            try:
                with open(p, encoding="utf-8") as fh:
                    for line in fh:
                        if line.startswith("# "):
                            title = line[2:].strip()
                            break
            except OSError:
                pass
            out.append((_rel(p), title))
    out.sort(key=lambda x: _step_key(x[0]))
    return out


def _top_text(name):
    p = os.path.join(SKILLS_DIR, name)
    try:
        with open(p, encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError:
        return ""


def index_text():
    return _top_text(INDEX_FILE)


def project_type_text():
    return _top_text(PROJECT_TYPE_FILE)


def _norm(s):
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def resolve_skill(name):
    """Map a loose name ('copy', 'appearance/02_layout_geometry/02_heroes', 'source/motion',
    'palettes.json', 'heroes') to a file inside frontend_skill/, or None.
    Never leaves the folder."""
    if not name or not os.path.isdir(SKILLS_DIR):
        return None
    raw = name.strip().replace("\\", "/").lstrip("/")
    for prefix in ("frontend_skill/", "frontend_skills/"):
        if raw.startswith(prefix):
            raw = raw[len(prefix):]
    stem_raw = raw[:-3] if raw.endswith(".md") else raw
    if stem_raw in _LEGACY_PATHS:
        raw = _LEGACY_PATHS[stem_raw] + ".md"
    elif raw.startswith("styles/"):
        raw = "appearance/05_named_styles/" + raw[len("styles/"):]
    # direct path (with or without extension)
    for cand in (raw, raw + ".md"):
        p = os.path.abspath(os.path.join(SKILLS_DIR, cand))
        if p.startswith(SKILLS_DIR + os.sep) and os.path.isfile(p) \
                and p.endswith(_READABLE_EXT) and "/_kit/" not in p.replace(os.sep, "/"):
            return p
    want_source = raw.lower().startswith(("source/", "_source/", "taste/", "upstream/"))
    key = raw.split("/", 1)[1] if want_source and "/" in raw else raw
    nkey = _norm(os.path.splitext(key)[0])
    if not nkey:
        return None
    files = []
    for dirpath, dirnames, filenames in os.walk(SKILLS_DIR):
        dirnames[:] = [d for d in dirnames if d != "_kit"]
        for fn in filenames:
            if fn.endswith(_READABLE_EXT):
                files.append(os.path.join(dirpath, fn))

    def score(p):
        rel = _rel(p)
        in_src = rel.startswith("_source/")
        if want_source != in_src:
            return None
        stem = _norm(os.path.splitext(os.path.basename(p))[0])
        stem_nonum = _norm(re.sub(r"^\d+_", "", os.path.splitext(os.path.basename(p))[0]))
        full = _norm(os.path.splitext(rel)[0])
        if nkey in (stem, stem_nonum):
            return 0
        if full.endswith(nkey):
            return 1
        if stem_nonum.startswith(nkey) or stem.startswith(nkey):
            return 2
        if nkey in full:
            return 3
        return None

    # an exact file name with its extension ("palettes.json", "hero-split.html")
    # wins anywhere in the folder, curated files before upstream ones
    if "/" not in key and os.path.splitext(key)[1].lower() in _READABLE_EXT:
        exact = sorted((_rel(p).startswith("_source/"), len(_rel(p)), p) for p in files
                       if os.path.basename(p).lower() == key.lower())
        if exact:
            return exact[0][2]
    ranked = sorted((s, len(_rel(p)), p) for p in files
                    if (s := score(p)) is not None)
    if ranked:
        return ranked[0][2]
    if not want_source:   # fall back to the upstream text
        return resolve_skill("source/" + raw)
    return None


def read_skill(name):
    """(relative path, content) for a skill, or (None, message)."""
    p = resolve_skill(name)
    if not p:
        names = ", ".join(r for r, _ in list_skills())
        return None, (f"No frontend skill matches '{name}'. Available: {names}. "
                      "Upstream originals: 'source/<file>' (e.g. source/copy-voice).")
    with open(p, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    if len(text) > _MAX_READ_CHARS:
        text = (text[:_MAX_READ_CHARS] + f"\n\n[... truncated at {_MAX_READ_CHARS} "
                "characters; the rest is in the file on disk.]")
    return _rel(p), text.strip()


# ---------------------------------------------------------------- colour (OKLab, port of fx.js)

def _clamp(v, a, b):
    return min(b, max(a, v))


def _to_lin(v):
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def _to_gam(v):
    return v * 12.92 if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055


def _hex_rgb(h):
    h = str(h).strip().lstrip("#")
    if len(h) in (3, 4):
        h = "".join(c + c for c in h)
    n = int(h[:6], 16)
    return [((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255]


def _rgb_hex(c):
    return "#" + "".join(f"{round(_clamp(v, 0, 1) * 255):02x}" for v in c[:3])


def _cbrt(x):
    return math.copysign(abs(x) ** (1 / 3), x)


def lab(c):
    r, g, b = (_to_lin(v) for v in _hex_rgb(c))
    l_ = _cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b)
    m_ = _cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b)
    s_ = _cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b)
    return [0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
            1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
            0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_]


def _lab_lin(L, a, b):
    l_ = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m_ = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return [4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_,
            -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_,
            -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_]


def _from_lab(L, a, b):
    lin = _lab_lin(L, a, b)
    if not all(-1e-4 <= v <= 1 + 1e-4 for v in lin):
        L = _clamp(L, 0, 1)
        lo, hi = 0.0, 1.0
        for _ in range(18):
            k = (lo + hi) / 2
            if all(-1e-4 <= v <= 1 + 1e-4 for v in _lab_lin(L, a * k, b * k)):
                lo = k
            else:
                hi = k
        lin = _lab_lin(L, a * lo, b * lo)
    return _rgb_hex([_to_gam(_clamp(v, 0, 1)) for v in lin])


def lch(c):
    L, a, b = lab(c)
    return [L, math.hypot(a, b), (math.degrees(math.atan2(b, a)) + 360) % 360]


def hexc(c):
    return _rgb_hex(_hex_rgb(c))


def mix(a, b, t=0.5):
    A, B = lab(a), lab(b)
    return _from_lab(*[v + (B[i] - v) * t for i, v in enumerate(A)])


def luminance(c):
    r, g, b = (_to_lin(v) for v in _hex_rgb(c))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    x, y = luminance(a), luminance(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


def is_dark(c):
    return lab(c)[0] < 0.6


def chroma(c):
    return lch(c)[1]


def hue_distance(a, b):
    A, B = lch(a), lch(b)
    if A[1] < 0.03 or B[1] < 0.03:
        return 0
    d = abs(A[2] - B[2]) % 360
    return 360 - d if d > 180 else d


def readable(bg, *cands):
    best = cands[0]
    for c in cands[1:]:
        if contrast(bg, c) > contrast(bg, best):
            best = c
    return best


def is_violet(c):
    _, C, h = lch(c)
    return C > 0.05 and 275 < h < 330


# ---------------------------------------------------------------- library

def _load(name):
    with open(os.path.join(LIBRARY_DIR, name), encoding="utf-8") as fh:
        return json.load(fh)


KINDS = ("tech", "software", "gaming", "product", "service", "place")
TECH_KINDS = {"tech", "software", "gaming"}
KIND_ALIAS = {"other": "service", "technical-product": "tech", "technical": "tech",
              "hardware": "tech", "device": "tech", "app": "software", "ai": "software",
              "dev": "software", "developer": "software", "fintech": "software",
              "saas": "software", "game": "gaming", "games": "gaming", "brand": "product",
              "shop": "product", "studio": "service", "firm": "service",
              "web app": "software", "dashboard": "software", "website": "service"}
TRADES = ("cafe", "bakery", "restaurant", "hotel", "wellness", "studio", "workshop",
          "wedding", "retail", "law", "clinic", "agency", "saas", "devtool", "fintech",
          "ai", "game", "hardware", "consumer-product")
_TRADE_WORDS = [
    (r"wedding|bridal|\belope(?:ment)?s?\b", "wedding"),
    (r"bak(?:e|ery|er)|patisserie|boulangerie|sourdough|bread", "bakery"),
    (r"caf[eé]|coffee|espresso|barista|roast|tea ?room", "cafe"),
    (r"\b(?:brand|maker|manufacturer)s?\b", "consumer-product"),
    (r"restaurant|bistro|brasserie|trattoria|pizzeria|diner|\bbar\b|\bpub\b|wine|"
     r"kitchen(?! ?(?:fitt|design|install|renovat|refit|cabinet|worktop))|eatery", "restaurant"),
    (r"hotel|guest ?house|\binn\b|lodge|hostel|b&b|bed and breakfast|cabin|holiday (?:home|rooms?)", "hotel"),
    (r"yoga|pilates|spa\b|sauna|massage|wellness|retreat|gym|fitness|bath ?house", "wellness"),
    (r"dentist|dental|clinic|physio|therap|doctor|medical|\bvet\b|optician|pharmac", "clinic"),
    (r"\blaw\b|\blaw ?firm|lawyer|solicitor|notary|legal|attorney|accountan|tax advis", "law"),
    (r"bike ?shop|repair|workshop|smith|joiner|carpent|\bfitters?\b|forge|garage|mechanic|letterpress|weav", "workshop"),
    (r"potter|ceramic|photo(?:graphy)? studio|studio", "studio"),
    (r"agency|consult|architect|design firm|branding|marketing|\b(?:estate|travel|letting|insurance|"
     r"property|recruitment|talent|booking) agents?\b|realtor|real estate", "agency"),
    (r"florist|bookshop|book ?store|boutique|shop|store|grocer|\bdeli\b|delicatessen|gift|homeware|retail", "retail"),
    (r"game|gaming", "game"),
    (r"fintech|bank|payment|invoic|accounting (?:app|software)|wallet|lending|payroll", "fintech"),
    (r"\bai\b|\bllms?\b|machine learning|\b(?:ai|language|ml|foundation) models?\b|\bai agents?\b|\bagentic\b", "ai"),
    (r"developer|dev ?tool|\bapi\b|\bsdk\b|\bcli\b|code|database|infra", "devtool"),
    (r"saas|software|\bapp\b|platform|dashboard", "saas"),
    (r"hardware|device|robot|drone|sensor|keyboard|camera|printer|charger", "hardware"),
    (r"product|brand|maker|bike|bicycle|chair|lamp|furniture|bottle|bag|shoe|skincare|"
     r"cosmetic|apparel|kettle|tableware", "consumer-product"),
]
TRADE_KIND = {"cafe": "place", "bakery": "place", "restaurant": "place", "hotel": "place",
              "wellness": "place", "studio": "service", "workshop": "place",
              "wedding": "service", "retail": "place", "law": "service", "clinic": "service",
              "agency": "service", "saas": "software", "devtool": "software",
              "fintech": "software", "ai": "software", "game": "gaming", "hardware": "tech",
              "consumer-product": "product"}
_PLACE_GROUP = {"bakery": "serif", "hotel": "serif", "restaurant": "serif", "wedding": "serif",
                "retail": "plain", "workshop": "plain", "studio": "plain", "clinic": "plain",
                "law": "plain", "agency": "plain", "wellness": "soft", "cafe": "soft"}

# sections.md section 2-4: the parts a template would fix, dealt per kind
SECTION_PARTS = {
    "software": {"nav": "nav-mega|nav-cards|nav-centre",
                 "footer": "footer-dark|footer-statement|footer-columns",
                 "close": "close-type|close-word", "rhythm": "dark-band|surface-pairs|space",
                 "buttons": "solid|pill|tonal|arrow"},
    "gaming": {"nav": "nav-mega|nav-centre|nav-cards", "footer": "footer-dark|footer-statement",
               "close": "close-word|close-type", "rhythm": "dark-band|media-band|space",
               "buttons": "solid|pill|block"},
    "product": {"nav": "nav-cards|nav-split|nav-mega", "footer": "footer-columns|footer-dark",
                "close": "close-photo|close-type|close-word", "rhythm": "dark-band|brand-band",
                "buttons": "arrow|solid|block|pill"},
    "service": {"nav": "nav-mega|nav-split|nav-centre",
                "footer": "footer-visit|footer-dark|footer-columns",
                "close": "close-type|close-photo", "rhythm": "surface-pairs|dark-band|space",
                "buttons": "solid|tonal|block|arrow"},
    "place": {"nav": "nav-split|nav-cards", "footer": "footer-visit|footer-columns",
              "close": "close-photo", "rhythm": "surface-pairs|space|colour-band",
              "buttons": "block|solid|arrow", "offer_composition": "pair|strip|tall-small",
              "place_composition": "bleed|trio|strip|pair|wall|story",
              "type_moment": "address|name", "rooms_layout": "row|side"},
}
SECTION_PARTS["tech"] = SECTION_PARTS["product"]
MARKS = "wordmark|initial|arc|ring|stack|dots"
PLACE_MARKS = "dots|arc|ring|petal|leaf|stack"


def normalize_kind(kind, trade=""):
    k = (kind or "").strip().lower()
    k = KIND_ALIAS.get(k, k)
    if not k and trade:
        k = TRADE_KIND.get(trade, "")
    return k if k in KINDS else ""


def match_trade(text):
    w = (text or "").strip().lower()
    if not w:
        return ""
    if w in TRADES:
        return w
    for pat, t in _TRADE_WORDS:
        if re.search(pat, w, re.I):
            return t
    return ""


def palette_ok(p):
    return chroma(p["bg"]) < 0.045 and not is_violet(p["accent"]) and "flat-loud" not in p["tags"]


def _place_ground(p):
    c = _hex_rgb(p["bg"])
    return (not is_dark(p["bg"])) and lab(p["bg"])[0] >= 0.8 and max(c) - min(c) <= 0.12


def _readable_muted(muted, ink, grounds):
    m = muted
    for _ in range(40):
        if not any(contrast(m, g) < 4.6 for g in grounds):
            break
        m = mix(m, ink, 0.08)
    return m


def tokens(p):
    """The palette's full token set (start.mjs tokens()): grounds, ink, a
    muted grey that keeps 4.5:1, the action colour and the inverse band."""
    bg, ink = hexc(p["bg"]), hexc(p["ink"])
    surface = hexc(p.get("surface") or mix(bg, ink, 0.05))
    muted = _readable_muted(hexc(p.get("muted") or mix(ink, bg, 0.45)), ink, [bg, surface])
    accent = hexc(p.get("accent") or ink)
    ai = p.get("accentInk") or bg
    accent_ink = hexc(ai) if contrast(accent, ai) >= 4.5 else readable(accent, "#ffffff", "#111111", ink, bg)
    dark = is_dark(bg)
    field = next((f["bg"] for f in (p.get("fields") or [])
                  if (not is_dark(f["bg"]) if dark else lab(f["bg"])[0] < 0.4)), None)
    inv_bg = hexc(field or ink)
    inv_ink = bg if contrast(inv_bg, bg) >= 7 else readable(inv_bg, "#ffffff", "#111111")
    inv_surface = mix(inv_bg, inv_ink, 0.07)
    inv_muted = _readable_muted(mix(inv_ink, inv_bg, 0.38), inv_ink, [inv_bg, inv_surface])
    inv_accent = accent if (contrast(accent, inv_bg) >= 3 and
                            (chroma(inv_bg) < 0.03 or hue_distance(accent, inv_bg) > 20)) else inv_ink
    inv_accent_ink = accent_ink if inv_accent == accent else inv_bg
    action = accent if contrast(accent, bg) >= 2.2 else ink
    action_ink = accent_ink if action == accent else bg
    inv_action = inv_accent if contrast(inv_accent, inv_bg) >= 2.2 else inv_ink
    inv_action_ink = inv_accent_ink if inv_action == inv_accent else inv_bg
    return {"bg": bg, "surface": surface, "ink": ink, "muted": muted, "accent": accent,
            "accentInk": accent_ink, "action": action, "actionInk": action_ink,
            "invBg": inv_bg, "invSurface": inv_surface, "invInk": inv_ink,
            "invMuted": inv_muted, "invAccent": inv_accent, "invAccentInk": inv_accent_ink,
            "invAction": inv_action, "invActionInk": inv_action_ink}


def hue_word(c):
    L, C, h = lch(c)
    if C < 0.03:
        return "white" if L > 0.9 else "near-black" if L < 0.3 else "grey"
    if h < 20 or h >= 345:
        name = "deep rose" if L < 0.55 else "pink"
    elif h < 40:
        name = "oxblood" if L < 0.45 else "red"
    elif h < 70:
        name = "brown" if L < 0.55 else "orange"
    elif h < 95:
        name = "ochre" if L < 0.6 else "gold"
    elif h < 115:
        name = "yellow"
    elif h < 135:
        name = "lime" if L > 0.85 else "olive"
    elif h < 175:
        name = "green"
    elif h < 225:
        name = "teal"
    elif h < 275:
        name = "navy" if L < 0.4 else "blue"
    else:
        name = "magenta"
    return "muted " + name if C < 0.06 else name


def ground_word(c):
    L, C, h = lch(c)
    if is_dark(c):
        return "near-black" if C < 0.02 else "dark " + hue_word(c).replace("muted ", "")
    if L > 0.985 and C < 0.006:
        return "white"
    warm = C > 0.004 and 30 < h < 115
    cool = C > 0.004 and 180 < h < 280
    tone = "off-white" if L > 0.95 else "stone" if L > 0.88 else "putty"
    return ("warm " if warm else "cool " if cool else "") + tone


# ---------------------------------------------------------------- type

_DEFAULT_MONO = {"family": "JetBrains Mono", "w": [400, 500]}


def _suits(t, kind):
    if kind == "place":
        return bool(t.get("place"))
    return (t.get("kinds") or {}).get(kind, 0) > 0


def _mono_of(t, kind, want_mono=False):
    if kind == "place":
        return None
    if kind in TECH_KINDS or want_mono:
        return t.get("mono") or _DEFAULT_MONO
    return None


def font_link(t, kind, want_mono=False):
    place = kind == "place"
    letters = (not place) and t["display"].get("letters")
    fam = {}
    order = []

    def add(f, is_display):
        if not f:
            return
        if f["family"] not in fam:
            fam[f["family"]] = {"axes": {}, "statics": set(), "variable": False}
            order.append(f["family"])
        e = fam[f["family"]]
        if f.get("w"):
            e["variable"] = True
            w = [f["w"][0], 700] if (is_display and letters == "wght") else f["w"]

            def put(k, r):
                c = e["axes"].get(k)
                e["axes"][k] = [min(c[0], r[0]), max(c[1], r[1])] if c else list(r)
            put("wght", w)
            for k in ("wdth", "opsz", "SOFT", "WONK"):
                if f.get(k):
                    put(k, f[k])
        elif f.get("s"):
            e["statics"].update(f["s"])

    add(t["display"], True)
    add(t["text"], False)
    add(_mono_of(t, kind, want_mono), False)
    parts = []
    for name in order:
        e = fam[name]
        nm = name.replace(" ", "+")
        if e["variable"]:
            keys = sorted(e["axes"], key=lambda k: (not k[0].islower(), k))
            vals = ",".join(str(e["axes"][k][0]) if e["axes"][k][0] == e["axes"][k][1]
                            else f"{e['axes'][k][0]}..{e['axes'][k][1]}" for k in keys)
            parts.append(f"{nm}:{','.join(keys)}@{vals}")
        elif e["statics"]:
            parts.append(f"{nm}:wght@{';'.join(str(x) for x in sorted(e['statics']))}")
        else:
            parts.append(nm)
    return ("https://fonts.googleapis.com/css2?" + "&".join("family=" + p for p in parts)
            + "&display=swap")


def type_vars(t, kind, want_mono=False):
    tech = kind in TECH_KINDS
    place = kind == "place"
    clampt = lambda v: max(-0.045, min(0.0, v))  # noqa: E731
    weight = t["display"].get("tech", 400) if tech else 400
    w = max(400, min(500 if tech else 400, weight or 400))
    serif = t.get("class") in ("serif", "slab")
    stack = lambda f, s: f'"{f["family"]}", ' + ("Georgia, serif" if s else "system-ui, sans-serif")  # noqa: E731
    mono = _mono_of(t, kind, want_mono)
    return {
        "w": w, "tr": clampt(t["display"].get("tracking", 0)),
        "trXl": clampt(t["display"].get("trackingXl", t["display"].get("tracking", 0))),
        "stretch": "100%" if place else t["display"].get("stretch", "100%"),
        "axes": t["display"].get("axes", ""),
        "scale": 1 if place else t["display"].get("scale", 1),
        "display": stack(t["display"], serif), "text": stack(t["text"], False),
        "mono": (f'"{mono["family"]}", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace'
                 if mono else ""),
        "link": font_link(t, kind, want_mono),
    }


def css_block(palette, type_entry, kind, radius="soft", want_mono=False, with_kit_links=True):
    """The <head> block: font links (+ kit stylesheets) and the :root tokens,
    exactly the shape start.mjs css prints."""
    tk = tokens(palette)
    ty = type_vars(type_entry, kind, want_mono)
    place = kind == "place"
    lines = [f"  --font-display: {ty['display']};", f"  --font-text: {ty['text']};"]
    if ty["mono"]:
        lines.append(f"  --font-mono: {ty['mono']};")
    lines += [f"  --display-weight: {ty['w']};", f"  --display-tracking: {ty['tr']}em;"]
    if not place:
        lines.append(f"  --display-tracking-xl: {ty['trXl']}em;")
    if ty["stretch"] != "100%":
        lines.append(f"  --display-stretch: {ty['stretch']};")
    if ty["axes"]:
        lines.append(f"  --display-axes: {ty['axes']};")
    if ty["scale"] != 1:
        lines.append(f"  --ly-scale: {ty['scale']};")
    kit = ""
    if with_kit_links:
        kit = ("\n<link rel=\"stylesheet\" href=\"assets/system.css\">"
               "\n<link rel=\"stylesheet\" href=\"assets/ui/cards.css\">"
               "\n<link rel=\"stylesheet\" href=\"assets/motion/motion.css\">"
               + ("\n<link rel=\"stylesheet\" href=\"assets/backgrounds/backgrounds.css\">"
                  if kind in TECH_KINDS else "")
               + "\n<link rel=\"stylesheet\" href=\"assets/layout/layout.css\">"
               "\n<link rel=\"stylesheet\" href=\"assets/icons/icon.css\">")
    return (
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        f'<link href="{ty["link"]}" rel="stylesheet">{kit}\n'
        f'<!-- <html lang="en" data-radius="{radius}">; keep this <style> after the links: '
        'layout.css resets --ly-scale -->\n'
        "<style>\n:root {\n"
        f"  --p-bg: {tk['bg']}; --p-surface: {tk['surface']}; --p-ink: {tk['ink']}; --p-muted: {tk['muted']};\n"
        f"  --p-accent: {tk['accent']}; --p-accent-ink: {tk['accentInk']}; --p-action: {tk['action']}; --p-action-ink: {tk['actionInk']};\n"
        f"  --p-inv-bg: {tk['invBg']}; --p-inv-surface: {tk['invSurface']}; --p-inv-ink: {tk['invInk']}; --p-inv-muted: {tk['invMuted']};\n"
        f"  --p-inv-accent: {tk['invAccent']}; --p-inv-accent-ink: {tk['invAccentInk']}; --p-inv-action: {tk['invAction']}; --p-inv-action-ink: {tk['invActionInk']};\n"
        + "\n".join(lines) + "\n}\n</style>")


# ---------------------------------------------------------------- dealing

def read_history(path):
    h = {}
    if path:
        try:
            with open(path, encoding="utf-8") as fh:
                h = json.load(fh)
        except (OSError, ValueError):
            h = {}
    if not isinstance(h, dict):
        h = {}
    for k in ("palettes", "types", "dealt", "heroes", "moments"):
        if not isinstance(h.get(k), list):
            h[k] = []
    return h


def write_history(path, h):
    if not path:
        return
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(h, fh, indent=2)


def _wpick(rng, items, wf):
    items = list(items)
    if not items:
        return None
    tot = sum(wf(x) for x in items)
    if tot <= 0:
        return items[-1]
    r = rng.random() * tot
    for x in items:
        r -= wf(x)
        if r <= 0:
            return x
    return items[-1]


def _draw_fresh(rng, lst, n, recent):
    fresh = [x for x in lst if x["id"] not in recent]
    rng.shuffle(fresh)
    stale = sorted((x for x in lst if x["id"] in recent),
                   key=lambda x: max(i for i, r in enumerate(recent) if r == x["id"]))
    return (fresh + stale)[:n]


def deal_palettes(rng, kind, trade, h, dark=None):
    pals = [p for p in _load("palettes.json") if palette_ok(p)]
    if kind not in TECH_KINDS:
        pals = [p for p in pals if not is_dark(p["bg"])]   # dark pages are tech only
    if dark is True:
        pals = [p for p in pals if is_dark(p["bg"])] or pals
    elif dark is False:
        pals = [p for p in pals if not is_dark(p["bg"])]
    if kind == "place":
        pals = [p for p in pals if _place_ground(p)]
    avoid = h["palettes"][-12:]
    fit = [p for p in pals if trade and trade in (p.get("trades") or [])]
    dealt = _draw_fresh(rng, fit, 3, avoid)
    if len(dealt) < 3:
        dealt += _draw_fresh(rng, [p for p in pals if p not in fit], 3 - len(dealt), avoid)
    return dealt


def deal_types(rng, kind, trade, h, axis=False):
    pool = [t for t in _load("type.json") if _suits(t, kind)
            and (not axis or t["display"].get("letters"))]
    used, dealt = h["types"][-3:], h["dealt"][-3:]
    out = []
    if kind == "place":
        seen = h["types"][-6:] + dealt
        first = _PLACE_GROUP.get(trade)
        for g in sorted(("serif", "plain", "soft"), key=lambda g: g != first):
            gp = [t for t in pool if t.get("place") == g]
            gf = [t for t in gp if t["id"] not in seen]
            pick = _wpick(rng, gf or gp, lambda _t: 1)
            if pick:
                out.append(pick)
        return out
    recency = lambda t: 0.15 if t["id"] in used else 0.5 if t["id"] in dealt else 1  # noqa: E731
    src = list(pool)
    classes = set()
    while len(out) < 3 and src:
        pick = _wpick(rng, src, lambda t: ((t.get("kinds") or {}).get(kind, 1) or 1) ** 3
                      * recency(t) * (0.15 if t.get("class") in classes else 1))
        out.append(pick)
        classes.add(pick.get("class"))
        src = [t for t in src if t["id"] != pick["id"]]
    return out


_DEFAULT_HAS = {"software": ["ui", "ground"], "product": ["photo", "ground"],
                "place": ["photo", "ground"], "service": ["photo", "ground"],
                "gaming": ["setting"], "tech": ["photo", "ground"]}


def deal_hero(rng, kind, has, h):
    heroes = _load("heroes.json")["heroes"]
    by_id = {x["id"]: x for x in heroes}
    gaming = kind == "gaming"
    weight_key = {"tech": "product"}.get(kind, kind)
    hs = set(has or _DEFAULT_HAS.get(kind, ["ground"])) | {"ground"}
    if gaming:
        hs.discard("ui")
    if not gaming and "setting" in hs:
        hs.discard("setting")
        hs.add("photo")
    if kind == "place":
        return by_id["place"], hs
    if "object" in hs and not hs & {"photo", "film"}:
        return by_id["product"], hs
    if gaming and "setting" in hs and not hs & {"photo", "film", "object"}:
        return by_id["photo"], hs

    def needs_met(x):
        return (all(any(k in hs for k in n.split("|")) for n in x["needs"])
                and not any(k in hs for k in (x.get("avoid") or [])))
    ok = [x for x in heroes if x["id"] != "place"
          and (x["types"].get(weight_key) or 0) > 0 and needs_met(x)]
    if kind == "product" or kind == "tech":   # a product page: product, photo or film only
        ok = [x for x in ok if x["id"] in ("product", "photo", "film")] or ok
    if not ok:
        return None, hs
    recent = h["heroes"][-3:]
    fresh = [x for x in ok if x["id"] not in recent] or ok
    return _wpick(rng, fresh, lambda x: x["types"].get(weight_key, 0)), hs


def deal_moments(rng, kind, h, count=None, photo=True):
    """moments.mjs pick, limited to the moments Friday ships code for (no
    WebGL: those need the effects kit, which stays upstream)."""
    data = _load("moments.json")
    pool = [m for m in data["moments"] if not m.get("retired") and (m.get("weight", 1) or 0) > 0
            and kind in (m.get("pages") or []) and not m.get("webgl")
            and (photo or not (m.get("needs") or {}).get("photo"))]
    if count is None:
        count = 1
    recent = h["moments"][-4:]
    picks = []
    for _ in range(count):
        open_ = [m for m in pool if m not in picks
                 and all(p["id"] not in (m.get("avoidWith") or []) for p in picks)]
        fresh = [m for m in open_ if m["id"] not in recent] or open_
        pick = _wpick(rng, fresh, lambda m: m.get("weight", 1))
        if not pick:
            break
        picks.append(pick)
    return picks


def deal(kind="", trade="", has="", axis=False, history_path=None, seed=None,
         record=True, dark=None, long_page=False, radius="", project_type=""):
    """Deal one page's design: 3 palettes, 3 type pairings (take the first
    of each), the hero, the section parts, the mark, the motion moment(s),
    and the ready-to-paste <head> block for the first palette + pairing.
    Returns a dict; ``format_deal`` turns it into the text the model reads."""
    trade = match_trade(trade) if trade else ""
    kind = normalize_kind(kind, trade)
    if not kind:
        raise ValueError("kind must be one of " + ", ".join(KINDS)
                         + " (or give a trade such as 'bakery' or 'saas')")
    project = normalize_project_type(project_type)
    app = project in APP_PROJECTS
    rng = random.Random(seed)
    h = read_history(history_path)
    has_list = [s.strip() for s in (has or "").split(",") if s.strip()] if isinstance(has, str) else list(has or [])
    palettes = deal_palettes(rng, kind, trade, h, dark=dark)
    types = deal_types(rng, kind, trade, h, axis=axis)
    hero, hs = deal_hero(rng, kind, has_list, h)
    if hero and hero["id"] in ("word", "editorial") and not axis:
        axis_types = deal_types(rng, kind, trade, h, axis=True)
        if axis_types:
            types = axis_types
    parts_src = SECTION_PARTS[kind]
    parts = {k: rng.choice(v.split("|")) for k, v in parts_src.items()}
    parts["mark"] = rng.choice((PLACE_MARKS if kind == "place" else MARKS).split("|"))
    if not radius:
        radius = {"software": "sharp" if trade in ("fintech", "devtool") else "soft",
                  "tech": "soft", "gaming": "sharp", "product": "round" if trade == "consumer-product" else "soft",
                  "service": "soft", "place": "place"}.get(kind, "soft")
    moments = deal_moments(rng, kind, h, count=2 if long_page else 1,
                           photo="photo" in hs or kind in ("place", "product", "service"))
    if app:
        # SPA / web app: no hero, moments or page sections (PROJECT_TYPE.md);
        # the palette, type, radius and button look still come from the deal
        hero, moments = None, []
        parts = {"buttons": parts.get("buttons"), "mark": parts.get("mark")}
    head = css_block(palettes[0], types[0], kind,
                     radius="soft" if radius == "place" else radius) if palettes and types else ""
    if record and history_path:
        if palettes:
            h["palettes"] = (h["palettes"] + [palettes[0]["id"]])[-30:]
        if types:
            h["types"] = (h["types"] + [types[0]["id"]])[-30:]
            h["dealt"] = (h["dealt"] + [t["id"] for t in types])[-30:]
        if hero and kind != "place":
            h["heroes"] = (h["heroes"] + [hero["id"]])[-20:]
        h["moments"] = (h["moments"] + [m["id"] for m in moments])[-20:]
        write_history(history_path, h)
    return {"kind": kind, "trade": trade, "has": sorted(hs), "palettes": palettes,
            "types": types, "hero": hero, "parts": parts, "radius": radius,
            "moments": moments, "head": head, "tech": kind in TECH_KINDS,
            "project_type": project, "app": app}


def format_deal(d):
    kind, trade = d["kind"], d["trade"]
    project = d.get("project_type") or ""
    app = d.get("app", False)
    what = {"landing": "landing page", "marketing": "marketing site", "spa": "SPA",
            "web app": "web app"}.get(project, "page")
    out = [f"DEAL for a {kind} {what}" + (f" (trade: {trade})" if trade else "")
           + " -- built from taste-skill's libraries, dealt at random away from this "
           "project's history. Take the FIRST of each list; the next only when the "
           "first clashes with the client's own logo or photographs. Never swap by taste.",
           "", "PALETTES:"]
    for p in d["palettes"]:
        tk = tokens(p)
        out.append(f"  {p['id']:<26} {p['name']}  bg {tk['bg']} surface {tk['surface']} "
                   f"ink {tk['ink']} accent {tk['accent']}  [{', '.join(p['tags'])}]")
        out.append(f"      {ground_word(tk['bg'])} ground, {hue_word(tk['accent'])} accent. {p.get('note', '')}")
    out.append("")
    out.append("TYPE (Google Fonts; headlines at --display-weight, text 400, 500 for buttons/labels; never 700+):")
    for t in d["types"]:
        fams = (t["display"]["family"] if t["display"]["family"] == t["text"]["family"]
                else f"{t['display']['family']} / {t['text']['family']}")
        out.append(f"  {t['id']:<18} {fams}  ({t.get('class')}; {', '.join(t.get('moods', []))})")
        out.append(f"      suits: {t.get('suits', '')}")
    hero = d["hero"]
    out.append("")
    if app:
        out.append(f"HERO: none ({what}: no hero, moments or one-section-per-screen; "
                   "build the app shell from interface/04_dynamic_controls/01_interactive_controls.md)")
    elif hero:
        h1 = hero.get("h1", {})
        out.append(f"HERO: {hero['id']} -- {hero['name']}")
        out.append(f"  job: {hero.get('job', '')}")
        if h1:
            out.append(f"  h1: {'/'.join(str(s) for s in h1.get('size', []))}px (1440/390), at most "
                       f"{'/'.join(str(s) for s in h1.get('lines', []))} lines, {h1.get('maxChars')} characters max")
        for k, v in (hero.get("grid") or {}).items():
            out.append(f"  grid.{k}: {v}")
        if hero.get("mistakes"):
            out.append("  mistakes to avoid: " + "; ".join(hero["mistakes"]))
        out.append(f"  reference markup: frontend_skill/_source/taste-skill/hero-demos/{hero.get('demo', '')}"
                   " (copy only its <section class=\"hero ...\">)")
    else:
        out.append("HERO: none fits this material -- use the statement hero.")
    out.append("")
    p = d["parts"]
    if app:
        out.append("PARTS (app): " + " · ".join(f"{k} {v}" for k, v in p.items()))
    else:
        out.append("SECTION PARTS (write them on plan line 2 and build exactly these):")
        out.append("  " + " · ".join(f"{k} {v}" for k, v in p.items()))
    out.append(f"  radius: {d['radius']}  (<html data-radius=\"{d['radius'] if d['radius'] != 'place' else 'soft'}\">"
               + ("; a place squares photographs and cards, 2px buttons" if d["radius"] == "place" else "") + ")")
    out.append(f"  buttons: <html data-buttons=\"{p.get('buttons')}\">")
    out.append("")
    if d["moments"]:
        out.append("MOTION MOMENT (one section of its own; the hero entrance and hover layer come on top):")
        for m in d["moments"]:
            needs = "; ".join(f"{k}: {v}" for k, v in (m.get("needs") or {}).items())
            out.append(f"  {m['id']} ({m.get('kind')}) -- {m.get('look', '')}")
            if needs:
                out.append(f"      needs: {needs}")
            out.append(f"      phone / reduced motion: {m.get('reduced', m.get('phone', ''))}")
            out.append(f"      code: assets/moments/{m['id']}/ (after ide_frontend_install_kit)")
    if app:
        out.append("MOTION: the hover/press layer and state transitions only "
                   "(appearance/03_motion_effects/01_motion_system.md); no moments or effects.")
    elif not d["tech"]:
        out.append("  (kind other than tech: no shader effects, dark pages, loops or counters -- "
                   "photographs, flat colour, type and the moment carry the page)")
    out.append("")
    out.append("HEAD BLOCK for the first palette + pairing (paste into <head> after <meta viewport>):")
    out.append(d["head"])
    return "\n".join(out)


# ---------------------------------------------------------------- kit install

def kit_files():
    base = os.path.join(KIT_DIR, "assets")
    out = []
    for dirpath, _dirs, files in os.walk(base):
        for fn in files:
            out.append(os.path.relpath(os.path.join(dirpath, fn), base).replace(os.sep, "/"))
    return sorted(out)


def install_kit(dest_root, subdir="assets", overwrite=False, include_moments=True,
                include_effects=True, include_diagrams=True):
    """Copy the CSS/JS system into ``dest_root/subdir``. Returns
    (copied, skipped) lists of workspace-relative paths.

    ``include_effects`` (effects/: fx.js and the shader grounds, components/:
    the fx-* parts, scenes/: the big scenes) is for tech pages only; pass
    False for product, service and place pages.
    ``include_diagrams`` copies diagrams/ (diagram.js, presets.json)."""
    base = os.path.join(KIT_DIR, "assets")
    if not os.path.isdir(base):
        raise FileNotFoundError("frontend_skill/_kit/assets is missing from this install")
    copied, skipped = [], []
    for rel in kit_files():
        if not include_moments and rel.startswith("moments/"):
            continue
        if not include_effects and rel.startswith(("effects/", "components/", "scenes/")):
            continue
        if not include_diagrams and rel.startswith("diagrams/"):
            continue
        src = os.path.join(base, rel)
        dst_rel = (subdir.strip("/\\") + "/" + rel) if subdir else rel
        dst = os.path.join(dest_root, dst_rel)
        if os.path.exists(dst) and not overwrite:
            skipped.append(dst_rel)
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        copied.append(dst_rel)
    return copied, skipped


# ---------------------------------------------------------------- page check
#
# A static, stdlib-only stand-in for taste-skill's Node/Chrome checkers
# (consistency.mjs, copy-lint.mjs, perf.mjs). It reads the built HTML (and
# the page's own CSS, never the kit's) and reports what can be decided
# without a browser. Visual checks (section heights, edges, contrast of
# rendered text, hover) still need eyes: the result says so.

from html.parser import HTMLParser as _HTMLParser

SLOP_WORDS = ("seamless", "seamlessly", "effortless", "effortlessly", "cutting-edge",
              "unlock", "unlocks", "elevate", "elevates", "supercharge", "reimagine",
              "reimagined", "next-generation", "next-gen", "game-changing", "game changer",
              "revolutionary", "revolutionize", "world-class", "best-in-class", "robust",
              "leverage", "synergy", "empower", "empowers", "unleash", "delve", "tapestry",
              "elevated", "transformative", "state-of-the-art", "harness")
VIRTUE_WORDS = ("honest", "honestly", "calm", "quiet", "actually", "genuinely", "simply",
                "thoughtful", "thoughtfully", "carefully", "intentional", "intentionally")
STOCK_PHRASES = ("learn more", "click here", "read more", "where innovation meets",
                 "your journey", "take it to the next level", "look no further",
                 "in today's fast-paced", "we've got you covered", "get started today",
                 "lorem ipsum", "certainly! here", "as an ai")
BANNED_FONTS = ("inter", "roboto", "open sans", "lato", "montserrat", "poppins",
                "space grotesk", "plus jakarta sans", "plus jakarta")
_KIT_CSS = {"system.css", "base.css", "cards.css", "motion.css", "layout.css",
            "backgrounds.css", "icon.css", "diagram.css", "scenes.css"}
_VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
         "source", "track", "wbr"}


class _PageParser(_HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []            # (tag, attrs) of open elements
        self.tags = []             # (tag, attrs dict, line)
        self.text = []             # visible text chunks
        self.styles = []           # <style> bodies
        self.scripts = []          # inline script bodies
        self.headings = []         # (level, text, line)
        self.ids = set()
        self.labels_for = set()
        self.controls = []         # (tag, attrs, inside_label, line)
        self.anchors = []          # [attrs, text, line]
        self.buttons = []          # [attrs, text, line]
        self._cur_heading = None
        self._cur_a = None
        self._cur_btn = None
        self._in = {"style": 0, "script": 0, "title": 0, "label": 0, "template": 0}
        self.title = ""

    def handle_starttag(self, tag, attrs):
        if tag == "template":
            self._in["template"] += 1
            return
        if self._in["template"]:
            return  # inert until cloned: not part of the rendered page
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        line = self.getpos()[0]
        self.tags.append((tag, a, line))
        if a.get("id"):
            self.ids.add(a["id"])
        if a.get("name") and tag == "a":
            self.ids.add(a["name"])
        if tag in self._in:
            self._in[tag] += 1
        if tag == "label" and a.get("for"):
            self.labels_for.add(a["for"])
        if tag in ("input", "select", "textarea"):
            self.controls.append((tag, a, self._in["label"] > 0, line))
        if re.fullmatch(r"h[1-6]", tag):
            self._cur_heading = [int(tag[1]), "", line]
        if tag == "a":
            self._cur_a = [a, "", line]
        if tag == "button":
            self._cur_btn = [a, "", line]
        if tag == "img":
            for target in (self._cur_a, self._cur_btn):
                if target is not None and a.get("alt"):
                    target[1] += " " + a["alt"]
        if tag not in _VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        if self._in["template"] or tag == "template":
            return
        self.handle_starttag(tag, attrs)
        if tag not in _VOID and self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag == "template":
            if self._in["template"] > 0:
                self._in["template"] -= 1
            return
        if self._in["template"]:
            return
        if tag in self._in and self._in[tag] > 0:
            self._in[tag] -= 1
        if re.fullmatch(r"h[1-6]", tag) and self._cur_heading:
            self.headings.append(tuple(self._cur_heading))
            self._cur_heading = None
        if tag == "a" and self._cur_a is not None:
            self.anchors.append(self._cur_a)
            self._cur_a = None
        if tag == "button" and self._cur_btn is not None:
            self.buttons.append(self._cur_btn)
            self._cur_btn = None
        if tag in self.stack:
            while self.stack:
                if self.stack.pop() == tag:
                    break

    def handle_data(self, data):
        if self._in["style"]:
            self.styles.append(data)
            return
        if self._in["script"]:
            self.scripts.append(data)
            return
        if self._in["title"]:
            self.title += data
        if self._in["template"]:
            return
        self.text.append(data)
        if self._cur_heading is not None:
            self._cur_heading[1] += data
        if self._cur_a is not None:
            self._cur_a[1] += data
        if self._cur_btn is not None:
            self._cur_btn[1] += data


def _hex_colours(css):
    out = []
    for m in re.finditer(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b", css):
        h = m.group(1)
        if len(h) == 3:
            h = "".join(ch * 2 for ch in h)
        out.append("#" + h.lower())
    return out


def check_page(path=None, html=None, kind="", root=None, project_type=""):
    """Statically check one built page against the frontend_skill rules.

    Returns {"kind", "website", "findings": [{"id","level","where","fix"}],
    "fails", "warns", "verdict", "not_checked": [...]}. ``kind`` may be a
    page kind (software, gaming, tech, product, service, place) or
    "app"/"dashboard" for an application (website-only rules are skipped).
    ``project_type`` (landing, marketing, spa, web app) overrides: SPA and web
    app skip the website-only rules (hero entrance, moments, share tags, form
    endpoint, effect-kind)."""
    raw_kind = (kind or "").strip().lower()
    project = normalize_project_type(project_type) or (
        normalize_project_type(raw_kind) if raw_kind in ("spa", "web app", "webapp", "web-app",
                                                          "landing", "marketing") else "")
    is_app = project in APP_PROJECTS or (
        not project and raw_kind in ("app", "web app", "webapp", "dashboard", "application", "tool"))
    if raw_kind in ("spa", "web app", "webapp", "web-app", "landing", "marketing"):
        raw_kind = ""
    k = "software" if is_app else normalize_kind(raw_kind)
    if html is None:
        if not path:
            raise ValueError("check_page needs a path or html")
        with open(path, encoding="utf-8", errors="replace") as fh:
            html = fh.read()
    base_dir = root or (os.path.dirname(os.path.abspath(path)) if path else None)

    # comments and inert <template> content are not part of the rendered page
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    html_live = re.sub(r"<template\b.*?</template>", "", html, flags=re.S | re.I)
    p = _PageParser()
    try:
        p.feed(html)
        p.close()
    except Exception:  # malformed markup: keep whatever was parsed
        pass

    findings = []

    def add(fid, level, where, fix):
        findings.append({"id": fid, "level": level, "where": where, "fix": fix})

    tags_by = {}
    for tag, a, line in p.tags:
        tags_by.setdefault(tag, []).append((a, line))

    # -- the page's own CSS (inline, style attributes, local non-kit sheets)
    css_parts = list(p.styles)
    css_parts += [a.get("style", "") for _t, a, _l in p.tags if a.get("style")]
    for a, _line in tags_by.get("link", []):
        if "stylesheet" not in a.get("rel", "").lower():
            continue
        href = a.get("href", "")
        if not href or re.match(r"^(https?:)?//", href):
            continue
        name = os.path.basename(href.split("?")[0])
        if name in _KIT_CSS and ("assets/" in href or href.startswith(("ui/", "motion/"))):
            continue
        if base_dir:
            fp = os.path.normpath(os.path.join(base_dir, href.split("?")[0]))
            if os.path.isfile(fp) and os.path.getsize(fp) < 600_000:
                try:
                    with open(fp, encoding="utf-8", errors="replace") as fh:
                        css_parts.append(fh.read())
                except OSError:
                    pass
    css = "\n".join(css_parts)
    css_l = css.lower()
    text = re.sub(r"\s+", " ", " ".join(p.text)).strip()
    text_l = text.lower()
    scripts_l = "\n".join(p.scripts).lower()
    html_l = html_live.lower()

    # -- head --------------------------------------------------------------
    html_tag = (tags_by.get("html") or [({}, 1)])[0][0]
    if not html_tag.get("lang"):
        add("lang", "FAIL", "<html>", "set lang to the page's language (e.g. lang=\"en\")")
    metas = tags_by.get("meta", [])
    def has_meta(attr, val):
        return any(a.get(attr, "").lower() == val for a, _ in metas)
    if not has_meta("name", "viewport"):
        add("viewport", "FAIL", "<head>", "add <meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">")
    if not p.title.strip():
        add("page-meta", "FAIL", "<title>", "title as 'Name: what it is, for whom or where'")
    if not has_meta("name", "description"):
        add("page-meta", "FAIL", "<head>", "add a one-sentence meta description (different words from the title)")
    for a, _ in metas:
        if a.get("name", "").lower() == "viewport":
            vp = a.get("content", "").lower().replace(" ", "")
            if "user-scalable=no" in vp or "user-scalable=0" in vp or re.search(r"maximum-scale=1(\.0)?(,|$)", vp):
                add("zoom-blocked", "FAIL", "<meta viewport>", "allow zoom: drop user-scalable=no / maximum-scale=1 (WCAG 1.4.4)")
    desc = next((a.get("content", "") for a, _ in metas if a.get("name", "").lower() == "description"), "")
    if p.title.strip() and desc.strip() and _norm(p.title) == _norm(desc):
        add("head-dup", "WARN", "<head>", "the meta description repeats the title; write one sentence with different words")
    if not is_app and not (has_meta("property", "og:title") and has_meta("property", "og:image")):
        add("share-meta", "WARN", "<head>", "add og:title, og:description, og:type, og:image and twitter:card")
    if not has_meta("name", "theme-color"):
        add("theme-color", "WARN", "<head>", "add <meta name=\"theme-color\"> set to the page ground")
    if not any("icon" in a.get("rel", "").lower() for a, _ in tags_by.get("link", [])):
        add("favicon", "WARN", "<head>", "add link rel=icon (the client's logo or the dealt mark as favicon.svg)")

    # -- access ------------------------------------------------------------
    if not any("skip" in (a.get("class", "") + a.get("href", "")).lower()
               for a, _ in tags_by.get("a", [])) and not is_app:
        add("skip-link", "WARN", "<header>", "first child of the header: <a class=\"skip-link\" href=\"#top\">Skip to content</a>")
    imgs = tags_by.get("img", [])
    no_alt = [l for a, l in imgs if "alt" not in a]
    if no_alt:
        add("img-alt", "FAIL", "img at line(s) " + ", ".join(map(str, no_alt[:8])),
            "alt says what the photograph shows; decorative layers alt=\"\" + aria-hidden")
    no_size = [l for a, l in imgs if not (a.get("width") and a.get("height"))]
    if no_size:
        add("img-size", "FAIL" if len(no_size) >= 4 else "WARN",
            "img at line(s) " + ", ".join(map(str, no_size[:8])),
            "set width and height (or a CSS aspect-ratio) so nothing shifts")
    not_lazy = [l for i, (a, l) in enumerate(imgs) if i > 0
                and a.get("loading", "").lower() != "lazy"
                and a.get("fetchpriority", "").lower() != "high"]
    if len(not_lazy) > 1:
        add("img-lazy", "FAIL" if len(not_lazy) >= 4 else "WARN",
            "img at line(s) " + ", ".join(map(str, not_lazy[:8])),
            "below-the-fold pictures: loading=\"lazy\" decoding=\"async\"; only the hero is eager with fetchpriority=\"high\"")
    pos_tab = [l for _t, a, l in p.tags if re.fullmatch(r"\s*[1-9]\d*\s*", a.get("tabindex", "") or "")]
    if pos_tab:
        add("tabindex", "FAIL", "line(s) " + ", ".join(map(str, pos_tab[:8])),
            "no tabindex above 0: tab order is the reading order")
    levels = [h[0] for h in p.headings]
    if not is_app:
        if levels.count(1) == 0:
            add("heading-order", "FAIL", "page", "one h1: the hero headline naming what is sold")
        elif levels.count(1) > 1:
            add("heading-order", "WARN", "page", "one h1 per page")
    for prev, cur in zip(levels, levels[1:]):
        if cur > prev + 1:
            add("heading-order", "FAIL", "h%d after h%d" % (cur, prev),
                "headings step down one level at a time")
            break
    for a, txt, line in p.buttons:
        if not (txt.strip() or a.get("aria-label") or a.get("aria-labelledby") or a.get("title")):
            add("a11y-name", "FAIL", "button at line %d" % line, "give it visible text or aria-label")
    for a, txt, line in p.anchors:
        if a.get("href") is not None and not (txt.strip() or a.get("aria-label") or a.get("aria-labelledby")):
            add("a11y-name", "FAIL", "link at line %d" % line, "give it visible text or aria-label")
    for tag, a, inside_label, line in p.controls:
        typ = a.get("type", "text").lower()
        if typ in ("hidden", "submit", "button", "reset", "image"):
            continue
        labelled = inside_label or (a.get("id") and a["id"] in p.labels_for) \
            or a.get("aria-labelledby")
        if not labelled:
            add("field-label", "FAIL", "%s at line %d" % (tag, line),
                "a visible <label for> above every field; a placeholder or aria-label alone does not count")
        if typ == "email" and not a.get("autocomplete"):
            add("field-type", "WARN", "email field at line %d" % line, "autocomplete=\"email\"")
    if re.search(r"outline\s*:\s*(none|0)\b", css_l) and ":focus-visible" not in css_l \
            and "system.css" not in html_l:
        add("focus-ring", "FAIL", "page CSS", "never remove the focus ring without a :focus-visible replacement of the same strength")

    # -- links -------------------------------------------------------------
    missing_targets = {}
    for a, txt, line in p.anchors:
        href = a.get("href")
        if href is None:
            continue
        h = href.strip()
        if h in ("", "#"):
            add("links", "FAIL", "link '%s' at line %d" % (txt.strip()[:40], line),
                "every link goes to a real #id, a page that exists, or a mailto")
        elif h.lower().startswith("javascript:"):
            add("links", "FAIL", "line %d" % line, "no javascript: links; use a <button>")
        elif h.startswith("#") and h[1:] not in p.ids and h != "#top":
            missing_targets.setdefault(h, []).append(line)
    for h, lines_ in missing_targets.items():
        add("links", "FAIL", "href=%s (line %s)" % (h, ", ".join(map(str, lines_[:6]))),
            "the target id does not exist on the page")
    for a, line in tags_by.get("form", []):
        act = a.get("action", "").strip()
        if (act in ("", "#")) and not a.get("data-endpoint") and not is_app:
            add("forms", "WARN", "form at line %d" % line,
                "data-endpoint (the client's form service) or action=\"mailto:...@<name>.example\", listed in the report")

    # -- copy --------------------------------------------------------------
    def word_hits(words):
        hits = []
        for w in words:
            if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", text_l):
                hits.append(w)
        return hits
    slop = word_hits(SLOP_WORDS)
    if slop:
        add("copy-slop-word", "FAIL", ", ".join(slop[:12]), "say the plain fact instead (workflow/02_content_strategy/05_tells_and_self_edit.md)")
    stock = [s for s in STOCK_PHRASES if s in text_l]
    if stock:
        add("copy-stock-phrase", "FAIL", ", ".join(stock[:8]), "buttons are verb + object; no stock lines or placeholder text")
    virtue = word_hits(VIRTUE_WORDS)
    if virtue:
        add("copy-virtue", "WARN", ", ".join(virtue[:10]), "show it with a fact instead of claiming the virtue")
    if re.search(r"\[[A-Z][A-Za-z _-]{1,30}\]|\{\{.*?\}\}|\bTODO\b|\bTBD\b", text):
        add("copy-residue", "FAIL", "page text", "remove placeholders ([Name], {{token}}, TODO)")
    if re.search(r"\b(sample|example) (names?|figures?|content|data|text)\b", text_l):
        add("sample-label", "FAIL", "page text", "never label content as a sample or example")
    bangs = text.count("!")
    if bangs:
        add("copy-exclaim", "WARN", "%d exclamation mark(s)" % bangs, "no exclamation marks")
    hero_actions = 0
    m = re.search(r"<section[^>]*class=\"[^\"]*\bhero\b[^\"]*\"[^>]*>(.*?)</section>", html_live, re.S | re.I)
    if m:
        hero_actions = len(re.findall(r"class=\"(?:[^\"]*\s)?btn(?=[\s\"])", m.group(1)))
        if hero_actions > 2:
            add("action-count", "FAIL", "hero", "at most two hero actions")

    # -- system: type, colour, weight --------------------------------------
    font_srcs = css_l + " " + " ".join(a.get("href", "").lower().replace("+", " ")
                                      for a, _ in tags_by.get("link", []))
    bad_fonts = sorted({f for f in BANNED_FONTS
                        if re.search(r"(family=|font-family\s*:[^;]*?|['\"])\s*" + re.escape(f) + r"\b", font_srcs)})
    if bad_fonts:
        add("font-banned", "FAIL", ", ".join(bad_fonts), "use the dealt pairing (ide_frontend_deal); never Inter, Roboto, Open Sans, Lato, Montserrat, Poppins, Space Grotesk, Plus Jakarta")
    if re.search(r"font-weight\s*:\s*(700|800|900|bold|bolder)\b", css_l):
        add("weight", "WARN", "page CSS", "headlines at --display-weight (400, tech 500); text 400/500; never 700/800")
    tiny = re.findall(r"font-size\s*:\s*(\d+(?:\.\d+)?)px", css_l)
    if any(float(x) < 13 for x in tiny):
        add("type-size", "WARN", "page CSS", "nothing under 13px; running text 16px or more")
    violet = sorted({c for c in _hex_colours(css) if is_violet(c)})
    if violet:
        add("violet", "FAIL", ", ".join(violet[:6]), "never violet or lavender in the page's own design (hue 270-330): turn to blue (255) or rose (345)")
    if re.search(r"(?<![\w-])(#000000|#000)\b(?![0-9a-f])", css_l) or re.search(r"color\s*:\s*black\b", css_l):
        add("pure-black", "WARN", "page CSS", "near-black ink (warm), never #000")

    # -- motion ------------------------------------------------------------
    reveal_markers = ("data-aos", "aos.init", "scrollreveal", "wow.js", "class=\"reveal",
                      "fade-in-up", "animate-on-scroll", "data-scroll", "locomotive", "lenis",
                      "scrollsmoother", "scroll-snap-type")
    rv = [r for r in reveal_markers if r in html_l or r in css_l]
    if "intersectionobserver" in scripts_l and re.search(r"classlist\.add\(['\"](in|visible|show|is-visible|revealed|animate)", scripts_l):
        rv.append("IntersectionObserver reveal")
    if rv:
        add("scroll-reveal", "FAIL", ", ".join(rv[:6]), "nothing reveals, staggers or snaps on scroll; only the dealt moment moves with scroll, in its own section")
    if re.search(r"swiper|slick|splide|glide\.js|owl-carousel|\bcarousel\b|data-autoplay", html_l):
        add("carousel", "FAIL", "page", "no carousels or auto-advancing sliders: rows show whole cards")
    if re.search(r"transition\s*:[^;]*(\bwidth\b|\bheight\b|\btop\b|\bleft\b|\bmargin|\bpadding)", css_l) \
            or re.search(r"transition\s*:\s*all\b", css_l):
        add("motion-props", "WARN", "page CSS", "animate transform and opacity (and colours) only; never transition: all or layout properties")
    if ("@keyframes" in css_l or "animation:" in css_l) and "prefers-reduced-motion" not in css_l \
            and "motion.css" not in html_l:
        add("reduced-motion", "FAIL", "page CSS", "add @media (prefers-reduced-motion: reduce) showing the finished state")
    if not is_app and k:
        faq_details = re.search(r"(id|class)=\"[^\"]*faq[^\"]*\"[^>]*>.*?<details", html_live, re.S | re.I)
        if faq_details:
            add("faq-accordion", "WARN", "FAQ", "FAQs show every answer open; no accordion")
        if "data-enter" not in html_l and re.search(r"class=\"[^\"]*\bhero\b", html_l):
            add("hero-enter", "WARN", "hero", "add data-enter on the hero and the m-enter head line (appearance/03_motion_effects/01_motion_system.md)")
        if "data-moment" not in html_l:
            add("moment-none", "WARN", "page", "deal and mount one moment (two on 8+ sections): appearance/03_motion_effects/02_moments.md")

    # -- the gate for kind other ------------------------------------------
    if k and k not in TECH_KINDS and not is_app:
        banned = []
        if re.search(r"(linear|radial|conic)-gradient\(", css_l):
            banned.append("CSS gradient")
        if "backdrop-filter" in css_l:
            banned.append("backdrop-filter")
        if "mix-blend-mode" in css_l:
            banned.append("mix-blend-mode")
        if re.search(r"(?<![\w-])filter\s*:\s*(?!none)", css_l):
            banned.append("filter")
        if "<canvas" in html_l:
            banned.append("<canvas>")
        for attr in ("data-fx", "data-big-scene", "data-scene", "data-ui-loop", "data-m-loop", "data-m-count"):
            if attr in html_l:
                banned.append(attr)
        if re.search(r"gsap|three(\.module)?\.js|lottie", html_l):
            banned.append("animation/WebGL library")
        if banned:
            add("effect-kind", "FAIL", ", ".join(banned),
                "effects are for tech, software and gaming only; on %s pages use photographs, type and flat colour" % k)

    # -- weight (file sizes, when the page is on disk) ---------------------
    if base_dir:
        big = []
        for a, line in imgs:
            src = a.get("src", "")
            if not src or re.match(r"^(https?:|data:|//)", src):
                continue
            fp = os.path.normpath(os.path.join(base_dir, src.split("?")[0]))
            if os.path.isfile(fp) and os.path.getsize(fp) > 400 * 1024:
                big.append("%s (%d KiB)" % (src, os.path.getsize(fp) // 1024))
        if big:
            add("photo-weight", "WARN", ", ".join(big[:5]), "hero under 400 KiB, others under 250 KiB; WebP/AVIF via srcset at 2x the shown width")

    fails = sum(1 for f in findings if f["level"] == "FAIL")
    warns = sum(1 for f in findings if f["level"] == "WARN")
    return {
        "kind": ("app" if is_app else (k or "unknown")),
        "project_type": project or ("web app" if is_app else ""),
        "website": not is_app,
        "findings": findings,
        "fails": fails,
        "warns": warns,
        "verdict": "PASS" if not fails else "FAIL %d" % fails,
        "not_checked": ([
            "the state matrix: loading, empty, error, success seen for every view",
            "keyboard paths, focus return from dialogs, focus and title on route change",
            "deep links, reload and Back on every route",
            "rendered text contrast (check the tokens: ink 7:1, muted 4.5:1)",
            "layout at 1440/1024/768/390 and the 320 walk",
        ] if is_app else [
            "section heights and one-section-per-screen (look at 1440/1024/820/768/390/320)",
            "equal edges and grid alignment",
            "rendered text contrast (check the tokens: ink 7:1, muted 4.5:1)",
            "hover and press states, the hero entrance and the moment running",
            "the read-aloud and the rival's-name test on the copy",
        ]),
    }


def format_check(result, path=""):
    proj = result.get("project_type") or ""
    lines = ["CHECK: %s%s  (kind: %s%s, %d FAIL, %d WARN)" % (
        result["verdict"], (" — " + path) if path else "", result["kind"],
        (", project: " + proj) if proj else "", result["fails"], result["warns"])]
    for level in ("FAIL", "WARN"):
        for f in result["findings"]:
            if f["level"] == level:
                lines.append("%s [%s] %s — %s" % (level, f["id"], f["where"], f["fix"]))
    lines.append("Not checked statically (use your eyes): " + "; ".join(result["not_checked"]))
    return "\n".join(lines)
