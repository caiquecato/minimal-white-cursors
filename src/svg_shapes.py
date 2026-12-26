"""Minimal White Cursors v2 - Clean monochrome SVG vector library (20 packs, 17 roles).
Pure #000000 borders, neutral grays, refined 3.0-3.4 stroke weights, zero color cast.
"""
import math

BLACK = "#000000"
WHITE = "#FFFFFF"
LIGHT = "#EBEBEB"
SHADE = "#D4D4D4"
MID = "#525252"

STYLES = {
    "01_Classic_Tapered":      {"name": "01 Classic Tapered",      "fill": WHITE, "shade": LIGHT, "stroke": BLACK, "accent": MID, "pointer_kind": "classic",       "spinner_kind": "ring"},
    "02_TailLess_Dart":        {"name": "02 Tail-less Dart",       "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "dart",          "spinner_kind": "double_ring"},
    "03_Soft_Pebble":          {"name": "03 Soft Pebble",          "fill": WHITE, "shade": LIGHT, "stroke": BLACK, "accent": MID, "pointer_kind": "pebble",        "spinner_kind": "ring"},
    "04_Hollow_Outline":       {"name": "04 Hollow Outline",       "fill": "rgba(255,255,255,0.12)", "shade": "rgba(255,255,255,0.22)", "stroke": WHITE, "outer_stroke": BLACK, "accent": SHADE, "pointer_kind": "hollow", "spinner_kind": "dashed"},
    "05_Origami_Fold":         {"name": "05 Origami Fold",         "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "origami",       "spinner_kind": "hex"},
    "06_Architectural_Needle": {"name": "06 Architectural Needle", "fill": WHITE, "shade": LIGHT, "stroke": BLACK, "accent": MID, "pointer_kind": "needle",        "spinner_kind": "crosshair"},
    "07_Crisp_Pixel":          {"name": "07 Crisp Pixel",          "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "pixel",         "spinner_kind": "pixel"},
    "08_Swept_Wing":           {"name": "08 Swept Wing",           "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "wing",          "spinner_kind": "twin_arc"},
    "09_Fountain_Nib":         {"name": "09 Fountain Nib",         "fill": WHITE, "shade": LIGHT, "stroke": BLACK, "accent": MID, "pointer_kind": "nib",           "spinner_kind": "orbital"},
    "10_Detached_Tail":        {"name": "10 Detached Tail",        "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "detached",      "spinner_kind": "orbit_dot"},
    "11_Chamfered_Blade":      {"name": "11 Chamfered Blade",      "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "blade",         "spinner_kind": "octagon"},
    "12_Minimal_Crescent":     {"name": "12 Minimal Crescent",     "fill": WHITE, "shade": LIGHT, "stroke": BLACK, "accent": MID, "pointer_kind": "crescent",      "spinner_kind": "crescent"},
    "13_Double_Chevron":       {"name": "13 Double Chevron",       "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "chevron",       "spinner_kind": "concentric"},
    "14_Stencil_Cut":          {"name": "14 Stencil Cut",          "fill": WHITE, "shade": LIGHT, "stroke": BLACK, "accent": MID, "pointer_kind": "stencil",       "spinner_kind": "stencil_ring"},
    "15_Diamond_Kite":         {"name": "15 Diamond Kite",         "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "kite",          "spinner_kind": "diamond"},
    "16_Ribbon_Twist":         {"name": "16 Ribbon Twist",         "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "ribbon",        "spinner_kind": "ribbon_ring"},
    "17_Swiss_Dot_Grid":       {"name": "17 Swiss Dot Grid",       "fill": WHITE, "shade": LIGHT, "stroke": BLACK, "accent": MID, "pointer_kind": "swiss_dot",     "spinner_kind": "dot_ring"},
    "18_Retro_Mac_Classic":    {"name": "18 Retro Mac Classic",    "fill": WHITE, "shade": LIGHT, "stroke": BLACK, "accent": MID, "pointer_kind": "retro_mac",     "spinner_kind": "clock"},
    "19_Floating_Ring_Base":   {"name": "19 Floating Ring Base",   "fill": WHITE, "shade": LIGHT, "stroke": BLACK, "accent": MID, "pointer_kind": "floating_ring", "spinner_kind": "halo_ring"},
    "20_Micro_Compass":        {"name": "20 Micro Compass",        "fill": WHITE, "shade": SHADE, "stroke": BLACK, "accent": MID, "pointer_kind": "compass",       "spinner_kind": "compass"},
}


def _wrap(body: str) -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><g>{body}</g></svg>'


def _colors(s: dict) -> tuple[str, str]:
    st = s.get("outer_stroke", s["stroke"])
    fl = s["stroke"] if s.get("outer_stroke") else s["fill"]
    return st, fl


def _stroke(d: str, s: dict, fill: str | None = None, sw: float = 2.0) -> str:
    f = s["fill"] if fill is None else fill
    k = s["pointer_kind"]
    join = "miter" if k in ("pixel", "blade", "origami", "kite", "retro_mac") else "round"
    cap = "square" if k == "pixel" else "round"
    if s.get("outer_stroke"):
        return (
            f'<path d="{d}" fill="{f}" stroke="{s["outer_stroke"]}" stroke-width="{sw + 1.8}" stroke-linejoin="{join}" stroke-linecap="{cap}"/>'
            f'<path d="{d}" fill="none" stroke="{s["stroke"]}" stroke-width="{sw - 0.3}" stroke-linejoin="{join}" stroke-linecap="{cap}"/>'
        )
    return f'<path d="{d}" fill="{f}" stroke="{s["stroke"]}" stroke-width="{sw}" stroke-linejoin="{join}" stroke-linecap="{cap}"/>'


def pointer_svg(s: dict, scale: float = 1.0, tx: float = 0.0, ty: float = 0.0) -> str:
    k = s["pointer_kind"]
    if k == "classic":
        inner = _stroke("M 16,10 L 16,78 L 33,62 L 45,87 L 55,82 L 43,57 L 66,57 Z", s)
    elif k == "dart":
        d = "M 16,10 L 26,74 L 42,54 L 70,54 Z"
        inner = _stroke(d, s) + f'<path d="M 16,10 L 42,54 L 26,74 Z" fill="{s["shade"]}"/>' + _stroke(d, s, "none")
    elif k == "pebble":
        d = "M 18,14 C 18,10 23,9 26,12 L 66,48 C 70,52 67,57 61,57 L 46,58 L 54,78 C 56,83 50,86 46,83 L 42,80 L 34,62 L 25,71 C 21,74 17,71 17,66 Z"
        inner = _stroke(d, s, sw=2.1)
    elif k == "hollow":
        inner = _stroke("M 16,10 L 16,78 L 33,62 L 45,87 L 55,82 L 43,57 L 66,57 Z", s, sw=1.9)
    elif k == "origami":
        d = "M 16,10 L 24,76 L 40,58 L 50,84 L 54,56 L 72,49 Z"
        inner = (
            _stroke(d, s)
            + f'<path d="M 16,10 L 40,58 L 50,84 L 54,56 Z" fill="{s["shade"]}"/>'
            + f'<line x1="16" y1="10" x2="40" y2="58" stroke="{BLACK}" stroke-width="2.0"/>'
            + _stroke(d, s, "none")
        )
    elif k == "needle":
        inner = _stroke("M 15,9 L 22,76 L 35,58 L 47,85 L 54,81 L 42,55 L 66,47 Z", s, sw=1.7)
    elif k == "pixel":
        d = "M 16,10 H 22 V 16 H 28 V 22 H 34 V 28 H 40 V 34 H 46 V 40 H 52 V 46 H 58 V 52 H 64 V 58 H 46 V 64 H 52 V 76 H 46 V 82 H 40 V 70 H 34 V 64 H 28 V 70 H 22 V 76 H 16 Z"
        inner = _stroke(d, s, sw=1.9)
    elif k == "wing":
        d = "M 15,10 Q 42,29 72,47 Q 47,53 42,60 Q 34,69 21,80 Q 27,48 15,10 Z"
        inner = _stroke(d, s) + f'<path d="M 15,10 Q 32,44 21,80 Q 34,60 42,60 Q 30,38 15,10 Z" fill="{s["shade"]}"/>' + _stroke(d, s, "none")
    elif k == "nib":
        # 09 Fountain Nib: strictly symmetric along 45-deg axis from (16,10)
        d = "M 16,10 C 37,15 53,27 62,43 L 49,56 C 33,47 21,31 16,10 Z"
        slit = f'<line x1="16" y1="10" x2="38" y2="32" stroke="{BLACK}" stroke-width="2.2" stroke-linecap="round"/><circle cx="40" cy="34" r="3.0" fill="{BLACK}"/>'
        cuff = f'<path d="M 49,56 L 62,43 L 71,52 L 58,65 Z" fill="{s["shade"]}" stroke="{BLACK}" stroke-width="3.0" stroke-linejoin="round"/>'
        inner = _stroke(d, s) + slit + cuff
    elif k == "detached":
        head = "M 16,10 L 18,68 L 37,54 L 68,54 Z"
        tail = "M 42,61 L 51,83 C 53,86 47,89 45,86 L 36,64 C 34,61 40,58 42,61 Z"
        inner = _stroke(head, s, sw=2.0) + _stroke(tail, s, sw=2.0)
    elif k == "blade":
        d = "M 16,10 L 32,74 L 49,86 L 55,77 L 41,53 L 66,45 Z"
        inner = _stroke(d, s) + f'<path d="M 16,10 L 41,53 L 55,77 L 49,86 L 32,74 Z" fill="{s["shade"]}"/>' + _stroke(d, s, "none")
    elif k == "crescent":
        inner = _stroke("M 16,10 C 44,24 66,45 64,68 C 52,55 35,55 26,72 C 19,51 16,32 16,10 Z", s)
    elif k == "chevron":
        # 13 Double Chevron: two strictly symmetric parallel 45-deg chevrons
        top_v = "M 16,10 L 66,38 L 54,48 L 30,28 L 36,56 L 26,68 Z"
        bot_v = "M 32,26 L 70,54 L 58,64 L 40,48 L 46,74 L 36,86 Z"
        inner = _stroke(bot_v, s, s["shade"], 3.0) + _stroke(top_v, s, sw=2.0)
    elif k == "stencil":
        inner = (
            _stroke("M 16,10 L 16,72 L 31,58 L 24,24 Z", s, sw=1.9)
            + _stroke("M 24,14 L 68,51 L 47,53 L 34,36 Z", s, sw=1.9)
            + _stroke("M 36,63 L 45,86 L 55,81 L 45,59 Z", s, sw=1.9)
        )
    elif k == "kite":
        d = "M 16,10 L 64,41 L 52,77 L 25,63 Z"
        inner = _stroke(d, s) + f'<path d="M 16,10 L 52,77 L 25,63 Z" fill="{s["shade"]}"/>' + _stroke(d, s, "none")
    elif k == "ribbon":
        inner = (
            _stroke("M 36,65 L 55,79 L 42,87 L 24,73 Z", s, s["shade"], 3.0)
            + _stroke("M 22,36 L 55,57 L 36,65 L 18,52 Z", s, s["shade"], 3.0)
            + _stroke("M 16,10 L 66,41 L 43,49 L 22,36 Z", s, sw=2.0)
        )
    elif k == "swiss_dot":
        inner = _stroke("M 16,12 C 16,9 20,9 22,11 L 65,47 C 68,50 66,55 61,55 L 41,56 L 26,69 C 22,72 16,69 16,64 Z", s, sw=2.0)
    elif k == "retro_mac":
        inner = _stroke("M 16,10 L 16,77 L 33,61 L 46,86 L 56,81 L 43,56 L 66,56 Z", s, sw=2.2)
    elif k == "floating_ring":
        arc = f'<path d="M 30,74 A 18,18 0 0,0 59,56" fill="none" stroke="{BLACK}" stroke-width="4.4" stroke-linecap="round"/><path d="M 30,74 A 18,18 0 0,0 59,56" fill="none" stroke="{WHITE}" stroke-width="3.0" stroke-linecap="round"/>'
        inner = arc + _stroke("M 16,10 L 22,65 L 38,53 L 64,49 Z", s, sw=2.0)
    else:  # compass
        d = "M 16,10 L 66,45 L 44,53 L 52,82 L 39,62 L 24,73 Z"
        inner = _stroke(d, s) + '<polygon points="33,38 42,44 37,51 31,45" fill="#000000"/>'
    return f'<g transform="translate({tx},{ty}) scale({scale})">{inner}</g>'


def link_hand_svg(s: dict) -> str:
    """Clean, minimal hand silhouette (zero oversized thumb, zero random stickers)."""
    k = s["pointer_kind"]
    if k == "pixel":
        d = (
            "M8,1 h3 v7 h1 v-1 h3 v1 h3 v1 h2 v9 h-1 v2 h-1 v2 h-9 v-2 h-2 v-2 h-2 v-2 h-1 v-3 h3 v-1 h2 v1 h1 v-12 z"
        )
        w_d = (
            "M9,2 h1 v10 h-1 z M11,9 h1 v4 h-1 z M12,8 h2 v5 h-2 z M15,9 h2 v4 h-2 z M18,10 h1 v6 h-1 z "
            "M9,12 h10 v6 h-1 v2 h-1 v1 h-7 v-1 h-1 v-2 h-2 v-2 h-2 v-2 h2 v1 h2 z"
        )
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" shape-rendering="crispEdges"><path fill="{BLACK}" d="{d}"/><path fill="{WHITE}" d="{w_d}"/><path fill="{BLACK}" d="M11,9 h1 v4 h-1 z M14,9 h1 v4 h-1 z M17,10 h1 v4 h-1 z"/></svg>'

    hand_d = (
        "M 39,14 C 39,9 46,9 46,14 L 46,40 "
        "C 47,36 54,36 54,41 L 54,42 "
        "C 55,38 62,38 62,43 L 62,45 "
        "C 64,42 70,43 70,48 L 70,66 "
        "C 70,78 62,86 50,86 L 44,86 "
        "C 34,86 28,79 25,70 L 21,59 "
        "C 19,55 24,51 28,54 L 39,62 Z"
    )
    knuckles = f'<path d="M 46,40 L 46,53 M 54,42 L 54,53 M 62,45 L 62,54" fill="none" stroke="{s["stroke"]}" stroke-width="2.4" stroke-linecap="round"/>'
    if k == "origami" or k in ("blade", "kite", "ribbon"):
        sh = f'<path d="M 46,52 L 70,54 C 69,75 62,86 50,86 L 44,86 Z" fill="{s["shade"]}"/>'
        return _wrap(_stroke(hand_d, s, sw=1.9) + sh + _stroke(hand_d, s, "none", sw=1.9) + knuckles)
    if k == "hollow":
        return _wrap(_stroke(hand_d, s, sw=1.8) + knuckles)
    if k == "wing":
        return _wrap(f'<g transform="rotate(-7 50 50)">{_stroke(hand_d, s, sw=1.9) + knuckles}</g>')
    if k == "needle":
        return _wrap(_stroke(hand_d, s, sw=2.5) + knuckles)
    if k == "retro_mac":
        lines = f'<path d="M 42,60 V 74 M 50,60 V 74 M 58,60 V 74" fill="none" stroke="{BLACK}" stroke-width="2.4" stroke-linecap="round"/>'
        return _wrap(_stroke(hand_d, s, sw=2.1) + knuckles + lines)
    return _wrap(_stroke(hand_d, s, sw=1.9) + knuckles)


def spinner_svg(s: dict, angle_deg: float, cx: float = 50, cy: float = 50, r: float = 24) -> str:
    sp = s["spinner_kind"]
    st, fl = _colors(s)
    if sp == "hex":
        pts = " ".join(f"{cx + r*0.95*math.cos(math.radians(60*i + angle_deg)):.1f},{cy + r*0.95*math.sin(math.radians(60*i + angle_deg)):.1f}" for i in range(6))
        return f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="5.0" stroke-linejoin="round"/><polygon points="{pts}" fill="none" stroke="{fl}" stroke-width="3.6" stroke-linejoin="round"/>'
    if sp == "octagon":
        pts = " ".join(f"{cx + r*0.92*math.cos(math.radians(45*i + angle_deg)):.1f},{cy + r*0.92*math.sin(math.radians(45*i + angle_deg)):.1f}" for i in range(8))
        return f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="5.0" stroke-linejoin="miter"/><polygon points="{pts}" fill="none" stroke="{fl}" stroke-width="3.6" stroke-linejoin="miter"/>'
    if sp == "diamond":
        pts = " ".join(f"{cx + r*0.96*math.cos(math.radians(90*i + angle_deg)):.1f},{cy + r*0.96*math.sin(math.radians(90*i + angle_deg)):.1f}" for i in range(4))
        return f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="5.0" stroke-linejoin="round"/><polygon points="{pts}" fill="none" stroke="{fl}" stroke-width="3.6" stroke-linejoin="round"/>'
    if sp == "crescent":
        return f'<g transform="rotate({angle_deg} {cx} {cy})"><path d="M {cx-r*0.25:.1f},{cy-r*0.85:.1f} A {r*0.92:.1f},{r*0.92:.1f} 0 1,1 {cx-r*0.25:.1f},{cy+r*0.85:.1f} A {r*1.12:.1f},{r*1.12:.1f} 0 0,0 {cx-r*0.25:.1f},{cy-r*0.85:.1f} Z" fill="{fl}" stroke="{st}" stroke-width="3.0" stroke-linejoin="round"/></g>'
    if sp == "clock":
        mx = cx + r * 0.54 * math.cos(math.radians(angle_deg - 90))
        my = cy + r * 0.54 * math.sin(math.radians(angle_deg - 90))
        hx = cx + r * 0.34 * math.cos(math.radians(angle_deg * 0.25))
        hy = cy + r * 0.34 * math.sin(math.radians(angle_deg * 0.25))
        return f'<circle cx="{cx}" cy="{cy}" r="{r*0.9}" fill="{fl}" stroke="{st}" stroke-width="3.2"/><line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{st}" stroke-width="2.6" stroke-linecap="round"/><line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{st}" stroke-width="3.0" stroke-linecap="round"/>'
    if sp == "dot_ring":
        return "".join(f'<circle cx="{cx + r*0.85*math.cos(math.radians(i*45 + angle_deg)):.1f}" cy="{cy + r*0.85*math.sin(math.radians(i*45 + angle_deg)):.1f}" r="{r*(0.08 + 0.015*i):.1f}" fill="{fl}" stroke="{st}" stroke-width="1.8"/>' for i in range(8))
    if sp == "orbit_dot":
        dx = cx + r * 0.85 * math.cos(math.radians(angle_deg))
        dy = cy + r * 0.85 * math.sin(math.radians(angle_deg))
        return f'<circle cx="{cx}" cy="{cy}" r="{r*0.85}" fill="none" stroke="{st}" stroke-width="4.4"/><circle cx="{cx}" cy="{cy}" r="{r*0.85}" fill="none" stroke="{fl}" stroke-width="3.0"/><circle cx="{dx:.1f}" cy="{dy:.1f}" r="{r*0.22}" fill="{fl}" stroke="{st}" stroke-width="2.5"/>'
    if sp in ("dashed", "stencil_ring"):
        return f'<g transform="rotate({angle_deg} {cx} {cy})"><circle cx="{cx}" cy="{cy}" r="{r*0.82}" fill="none" stroke="{st}" stroke-width="4.8" stroke-dasharray="14 10"/><circle cx="{cx}" cy="{cy}" r="{r*0.82}" fill="none" stroke="{fl}" stroke-width="3.4" stroke-dasharray="14 10"/></g>'
    if sp == "orbital":
        return f'<g transform="rotate({angle_deg} {cx} {cy})"><ellipse cx="{cx}" cy="{cy}" rx="{r*0.9}" ry="{r*0.4}" transform="rotate(-30 {cx} {cy})" fill="none" stroke="{st}" stroke-width="4.0"/><ellipse cx="{cx}" cy="{cy}" rx="{r*0.9}" ry="{r*0.4}" transform="rotate(-30 {cx} {cy})" fill="none" stroke="{fl}" stroke-width="2.8"/><circle cx="{cx}" cy="{cy}" r="{r*0.46}" fill="none" stroke="{st}" stroke-width="5.2"/><circle cx="{cx}" cy="{cy}" r="{r*0.46}" fill="none" stroke="{fl}" stroke-width="2.4"/></g>'
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r*0.82}" fill="none" stroke="{st}" stroke-width="5.0"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r*0.82}" fill="none" stroke="{s["shade"]}" stroke-width="3.6" opacity="0.5"/>'
        f'<g transform="rotate({angle_deg} {cx} {cy})"><path d="M {cx},{cy-r*0.82} A {r*0.82},{r*0.82} 0 0,1 {cx+r*0.82},{cy}" fill="none" stroke="{fl}" stroke-width="3.8" stroke-linecap="round"/></g>'
    )


def _text_svg(s: dict) -> str:
    k = s["pointer_kind"]
    if k == "pebble":
        d = "M 40,14 C 34,14 34,22 40,22 H 45 V 78 H 40 C 34,78 34,86 40,86 H 60 C 66,86 66,78 60,78 H 55 V 22 H 60 C 66,22 66,14 60,14 Z"
    elif k in ("dart", "origami"):
        d = "M 34,14 L 50,23 L 66,14 L 66,20 L 53,27 V 73 L 66,80 L 66,86 L 50,77 L 34,86 L 34,80 L 47,73 V 27 L 34,20 Z"
    elif k == "needle":
        d = "M 40,14 H 60 V 18 H 52 V 82 H 60 V 86 H 40 V 82 H 48 V 18 H 40 Z"
    elif k == "blade":
        d = "M 36,14 H 64 L 54,28 V 72 L 64,86 H 36 L 46,72 V 28 Z"
    elif k == "crescent":
        d = "M 42,14 Q 50,21 58,14 Q 52,50 58,86 Q 50,79 42,86 Q 48,50 42,14 Z"
    elif k == "kite":
        d = "M 50,12 L 60,22 L 53,29 V 71 L 60,78 L 50,88 L 40,78 L 47,71 V 29 L 40,22 Z"
    elif k == "detached":
        t = "M 36,16 Q 50,23 64,16 V 21 Q 53,25 53,30 V 44 H 47 V 30 Q 47,25 36,21 Z"
        b = "M 47,56 H 53 V 70 Q 53,75 64,79 V 84 Q 50,77 36,84 V 79 Q 47,75 47,70 Z"
        return _wrap(_stroke(t, s, sw=1.8) + _stroke(b, s, sw=1.8))
    elif k == "wing":
        d = "M 36,14 H 64 V 20 H 53 V 80 H 64 V 86 H 36 V 80 H 47 V 20 H 36 Z"
        return _wrap(f'<g transform="rotate(-7 50 50)">{_stroke(d, s, sw=1.8)}</g>')
    else:
        d = "M 36,14 H 64 V 20 H 53 V 80 H 64 V 86 H 36 V 80 H 47 V 20 H 36 Z"
    return _wrap(_stroke(d, s, sw=1.8))


def _double_arrow(s: dict, rot: float = 0.0) -> str:
    k = s["pointer_kind"]
    if k == "pebble":
        d = "M 50,14 C 54,14 63,24 63,28 C 63,31 57,31 54,31 V 69 C 57,69 63,69 63,72 C 63,76 54,86 50,86 C 46,86 37,76 37,72 C 37,69 43,69 46,69 V 31 C 43,31 37,31 37,28 C 37,24 46,14 50,14 Z"
    elif k == "needle":
        d = "M 50,12 L 59,28 H 52.5 V 72 H 59 L 50,88 L 41,72 H 47.5 V 28 H 41 Z"
    elif k in ("detached", "stencil"):
        return _wrap(f'<g transform="rotate({rot} 50 50)">{_stroke("M 50,12 L 62,28 H 38 Z", s, sw=1.8) + _stroke("M 47,35 H 53 V 65 H 47 Z", s, sw=1.8) + _stroke("M 50,88 L 62,72 H 38 Z", s, sw=1.8)}</g>')
    elif k == "kite":
        d = "M 50,10 L 61,25 L 53.5,32 V 68 L 61,75 L 50,90 L 39,75 L 46.5,68 V 32 L 39,25 Z"
    else:
        d = "M 50,12 L 64,28 H 54 V 72 H 64 L 50,88 L 36,72 H 46 V 28 H 36 Z"
    return _wrap(f'<g transform="rotate({rot} 50 50)">{_stroke(d, s, sw=1.8)}</g>')


def role_svg(s: dict, role: str, angle: float = 0.0) -> str:
    st, fl = _colors(s)
    k = s["pointer_kind"]
    if role == "normal":
        return _wrap(pointer_svg(s, scale=0.80, tx=2, ty=2))
    if role == "link":
        return link_hand_svg(s)
    if role == "busy":
        return _wrap(spinner_svg(s, angle, 50, 50, 24))
    if role == "working":
        return _wrap(pointer_svg(s, scale=0.80, tx=2, ty=2) + spinner_svg(s, angle, 70, 72, 16))
    if role == "help":
        q = (
            f'<path d="M 66,58 C 66,51 78,51 78,58 C 78,63 72,64 72,70" fill="none" stroke="{st}" stroke-width="4.8" stroke-linecap="round"/>'
            f'<path d="M 66,58 C 66,51 78,51 78,58 C 78,63 72,64 72,70" fill="none" stroke="{fl}" stroke-width="3.2" stroke-linecap="round"/>'
            f'<circle cx="72" cy="79" r="3.8" fill="{fl}" stroke="{st}" stroke-width="2.2"/>'
        )
        return _wrap(pointer_svg(s, scale=0.80, tx=2, ty=2) + q)
    if role == "text":
        return _text_svg(s)
    if role == "precision":
        gap = 10
        body = (
            f'<path d="M 50,15 V {50-gap} M 50,{50+gap} V 85 M 15,50 H {50-gap} M {50+gap},50 H 85" stroke="{st}" stroke-width="4.4" stroke-linecap="round"/>'
            f'<path d="M 50,15 V {50-gap} M 50,{50+gap} V 85 M 15,50 H {50-gap} M {50+gap},50 H 85" stroke="{fl}" stroke-width="2.0" stroke-linecap="round"/>'
            f'<circle cx="50" cy="50" r="2.6" fill="{fl}" stroke="{st}" stroke-width="1.4"/>'
        )
        return _wrap(body)
    if role == "unavailable":
        if k in ("origami", "kite"):
            pts = "50,19 81,50 50,81 19,50"
            return _wrap(f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="5.6"/><line x1="33" y1="33" x2="67" y2="67" stroke="{st}" stroke-width="5.4"/><polygon points="{pts}" fill="none" stroke="{fl}" stroke-width="2.6"/><line x1="33" y1="33" x2="67" y2="67" stroke="{fl}" stroke-width="2.4"/>')
        return _wrap(f'<circle cx="50" cy="50" r="27" fill="none" stroke="{st}" stroke-width="5.6"/><line x1="31" y1="31" x2="69" y2="69" stroke="{st}" stroke-width="5.6" stroke-linecap="round"/><circle cx="50" cy="50" r="27" fill="none" stroke="{fl}" stroke-width="2.6"/><line x1="31" y1="31" x2="69" y2="69" stroke="{fl}" stroke-width="2.6" stroke-linecap="round"/>')
    if role == "handwriting":
        return _wrap(_stroke("M 20,80 L 28,62 L 68,22 C 72,18 77,18 80,21 C 83,24 83,29 79,33 L 39,73 Z", s, sw=1.9))
    if role == "size_ns":
        return _double_arrow(s, 0.0)
    if role == "size_we":
        return _double_arrow(s, 90.0)
    if role == "size_nwse":
        return _double_arrow(s, -45.0)
    if role == "size_nesw":
        return _double_arrow(s, 45.0)
    if role == "move":
        d = "M 50,12 L 61,25 H 53.5 V 46.5 H 75 V 39 L 88,50 L 75,61 V 53.5 H 53.5 V 75 H 61 L 50,88 L 39,75 H 46.5 V 53.5 H 25 V 61 L 12,50 L 25,39 V 46.5 H 46.5 V 25 H 39 Z"
        return _wrap(_stroke(d, s, sw=1.7))
    if role == "alternate":
        return _wrap(_stroke("M 50,12 L 66,36 H 54.5 V 84 H 45.5 V 36 H 34 Z", s, sw=1.9))
    if role == "pin":
        return _wrap(_stroke("M 50,16 C 35,16 24,27 24,42 C 24,59 50,85 50,85 C 50,85 76,59 76,42 C 76,27 65,16 50,16 Z", s, sw=1.9) + f'<circle cx="50" cy="41" r="8" fill="{st}"/>')
    if role == "person":
        return _wrap(_stroke("M 50,20 A 13,13 0 1,1 49.9,20 Z", s, sw=1.9) + _stroke("M 26,82 C 26,61 36,54 50,54 C 64,54 74,61 74,82 Z", s, sw=1.9))
    return _wrap(pointer_svg(s))
