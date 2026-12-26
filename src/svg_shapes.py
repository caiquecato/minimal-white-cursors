"""SVG vector definitions for 10 distinct minimalist white cursor packs where ALL 17 roles share each pack's design DNA."""
import math

STYLES = {
    "01_Classic_Tapered": {
        "name": "01 Classic Tapered White",
        "fill": "#FAFAFA",
        "shade": "#E0E0E0",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "classic",
        "spinner_kind": "ring",
    },
    "02_TailLess_Dart": {
        "name": "02 Tail-less Dart White",
        "fill": "#F8FAFC",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#666666",
        "pointer_kind": "dart",
        "spinner_kind": "double_ring",
    },
    "03_Soft_Pebble": {
        "name": "03 Soft Pebble White",
        "fill": "#FFFFFF",
        "shade": "#E5E5E5",
        "stroke": "#000000",
        "accent": "#666666",
        "pointer_kind": "pebble",
        "spinner_kind": "ring",
    },
    "04_Hollow_Outline": {
        "name": "04 Hollow Outline White",
        "fill": "rgba(255,255,255,0.14)",
        "shade": "rgba(255,255,255,0.28)",
        "stroke": "#F8FAFC",
        "outer_stroke": "#000000",
        "accent": "#E5E5E5",
        "pointer_kind": "hollow",
        "spinner_kind": "dashed",
    },
    "05_Origami_Fold": {
        "name": "05 Origami Fold White",
        "fill": "#FFFFFF",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "origami",
        "spinner_kind": "hex",
    },
    "06_Architectural_Needle": {
        "name": "06 Architectural Needle White",
        "fill": "#F8FAFC",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#404040",
        "pointer_kind": "needle",
        "spinner_kind": "crosshair",
    },
    "07_Crisp_Pixel": {
        "name": "07 Crisp Pixel Minimal White",
        "fill": "#FFFFFF",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "pixel",
        "spinner_kind": "pixel",
    },
    "08_Swept_Wing": {
        "name": "08 Swept Wing White",
        "fill": "#FAFAFA",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "wing",
        "spinner_kind": "twin_arc",
    },
    "09_Fountain_Nib": {
        "name": "09 Fountain Nib White",
        "fill": "#FFFFFF",
        "shade": "#DCDCDC",
        "stroke": "#000000",
        "accent": "#404040",
        "pointer_kind": "nib",
        "spinner_kind": "orbital",
    },
    "10_Detached_Tail": {
        "name": "10 Detached Tail White",
        "fill": "#F8FAFC",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "detached",
        "spinner_kind": "orbit_dot",
    },
    "11_Chamfered_Blade": {
        "name": "11 Chamfered Blade White",
        "fill": "#FFFFFF",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "blade",
        "spinner_kind": "octagon",
    },
    "12_Minimal_Crescent": {
        "name": "12 Minimal Crescent White",
        "fill": "#FAFAFA",
        "shade": "#DCDCDC",
        "stroke": "#000000",
        "accent": "#666666",
        "pointer_kind": "crescent",
        "spinner_kind": "crescent",
    },
    "13_Double_Chevron": {
        "name": "13 Double Chevron White",
        "fill": "#FFFFFF",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "chevron",
        "spinner_kind": "concentric",
    },
    "14_Stencil_Cut": {
        "name": "14 Stencil Cut White",
        "fill": "#F8FAFC",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#404040",
        "pointer_kind": "stencil",
        "spinner_kind": "stencil_ring",
    },
    "15_Diamond_Kite": {
        "name": "15 Diamond Kite White",
        "fill": "#FFFFFF",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "kite",
        "spinner_kind": "diamond",
    },
    "16_Ribbon_Twist": {
        "name": "16 Ribbon Twist White",
        "fill": "#FFFFFF",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "ribbon",
        "spinner_kind": "ribbon_ring",
    },
    "17_Swiss_Dot_Grid": {
        "name": "17 Swiss Dot-Grid White",
        "fill": "#FFFFFF",
        "shade": "#E5E5E5",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "swiss_dot",
        "spinner_kind": "dot_ring",
    },
    "18_Retro_Mac_Classic": {
        "name": "18 Retro Mac Classic White",
        "fill": "#FFFFFF",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#404040",
        "pointer_kind": "retro_mac",
        "spinner_kind": "clock",
    },
    "19_Floating_Ring_Base": {
        "name": "19 Floating Ring-Base White",
        "fill": "#FAFAFA",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "floating_ring",
        "spinner_kind": "halo_ring",
    },
    "20_Micro_Compass": {
        "name": "20 Micro-Compass White",
        "fill": "#FFFFFF",
        "shade": "#D4D4D4",
        "stroke": "#000000",
        "accent": "#525252",
        "pointer_kind": "compass",
        "spinner_kind": "compass",
    },
}


def _wrap_svg(body: str) -> str:
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><g>' + body + "</g></svg>"


def _stroke_path(d: str, s: dict, fill_override: str | None = None, sw: float = 4.2) -> str:
    fill = fill_override if fill_override is not None else s["fill"]
    k = s["pointer_kind"]
    join = "miter" if k == "pixel" else "round"
    cap = "square" if k == "pixel" else "round"
    if s.get("outer_stroke"):
        return (
            f'<path d="{d}" fill="{fill}" stroke="{s["outer_stroke"]}" stroke-width="{sw + 3.0}" '
            f'stroke-linejoin="{join}" stroke-linecap="{cap}"/>'
            f'<path d="{d}" fill="none" stroke="{s["stroke"]}" stroke-width="{sw - 0.6}" '
            f'stroke-linejoin="{join}" stroke-linecap="{cap}"/>'
        )
    return (
        f'<path d="{d}" fill="{fill}" stroke="{s["stroke"]}" stroke-width="{sw}" '
        f'stroke-linejoin="{join}" stroke-linecap="{cap}"/>'
    )


def _colors(s: dict) -> tuple[str, str]:
    st = s["stroke"] if not s.get("outer_stroke") else s["outer_stroke"]
    fl = s["fill"] if not s.get("outer_stroke") else s["stroke"]
    return st, fl


def pointer_svg(s: dict, scale: float = 1.0, tx: float = 0.0, ty: float = 0.0) -> str:
    k = s["pointer_kind"]
    if k == "classic":
        d = "M 16,10 L 16,80 L 34,63 L 47,89 L 58,84 L 45,58 L 70,58 Z"
        inner = _stroke_path(d, s)
    elif k == "dart":
        d = "M 16,10 L 28,74 L 44,54 L 72,56 Z"
        facet = f'<path d="M 16,10 L 44,54 L 28,74 Z" fill="{s["shade"]}" opacity="0.55"/>'
        inner = _stroke_path(d, s) + facet + _stroke_path(d, s, fill_override="none")
    elif k == "pebble":
        d = (
            "M 18,14 C 18,10 23,9 26,12 L 69,48 C 73,52 70,58 64,58 L 49,59 "
            "L 58,79 C 60,84 54,88 49,85 L 44,82 L 36,64 L 26,73 C 22,77 17,74 17,68 Z"
        )
        inner = _stroke_path(d, s, sw=4.4)
    elif k == "hollow":
        d = "M 16,10 L 16,80 L 34,63 L 47,89 L 58,84 L 45,58 L 70,58 Z"
        inner = _stroke_path(d, s)
    elif k == "origami":
        d = "M 16,10 L 25,78 L 42,60 L 52,86 L 56,57 L 74,50 Z"
        shade = f'<path d="M 16,10 L 42,60 L 52,86 L 56,57 Z" fill="{s["shade"]}"/>'
        crease = f'<line x1="16" y1="10" x2="42" y2="60" stroke="{s["stroke"]}" stroke-width="2.4" stroke-linecap="round"/>'
        inner = _stroke_path(d, s) + shade + crease + _stroke_path(d, s, fill_override="none")
    elif k == "needle":
        d = "M 14,8 L 23,78 L 36,59 L 49,86 L 57,82 L 44,55 L 68,48 Z"
        notch = f'<path d="M 27,54 L 34,47 L 41,51" fill="none" stroke="{s["stroke"]}" stroke-width="2.5" stroke-linecap="round"/>'
        inner = _stroke_path(d, s, sw=3.6) + notch
    elif k == "pixel":
        d = (
            "M 16,10 H 22 V 16 H 28 V 22 H 34 V 28 H 40 V 34 H 46 V 40 H 52 V 46 H 58 V 52 H 64 V 58 "
            "H 46 V 64 H 52 V 76 H 46 V 82 H 40 V 70 H 34 V 64 H 28 V 70 H 22 V 76 H 16 Z"
        )
        inner = _stroke_path(d, s, sw=4.0)
    elif k == "wing":
        d = "M 15,10 Q 42,30 74,48 Q 48,54 43,62 Q 36,71 22,82 Q 28,50 15,10 Z"
        shade = f'<path d="M 15,10 Q 34,45 22,82 Q 35,62 43,62 Q 31,40 15,10 Z" fill="{s["shade"]}"/>'
        inner = _stroke_path(d, s) + shade + _stroke_path(d, s, fill_override="none")
    elif k == "nib":
        # 09 Fountain Nib: straight, symmetric fountain nib pointing top-left (16,10)
        d = "M 16,10 C 34,16 51,29 61,49 L 47,63 C 29,52 19,32 16,10 Z"
        slit = (
            f'<line x1="17" y1="11" x2="36" y2="38" stroke="{s["stroke"]}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<circle cx="38" cy="40" r="3.4" fill="{s["stroke"]}"/>'
        )
        cuff = f'<path d="M 47,63 L 61,49 L 70,58 L 56,72 Z" fill="{s["shade"]}" stroke="{s["stroke"]}" stroke-width="3.6" stroke-linejoin="round"/>'
        inner = _stroke_path(d, s) + slit + cuff
    elif k == "blade":
        # 11 Chamfered Blade: faceted bevel blade pointing top-left (16,10)
        d = "M 16,10 L 34,76 L 52,88 L 58,78 L 43,54 L 68,46 Z"
        bevel = f'<path d="M 16,10 L 43,54 L 58,78 L 52,88 L 34,76 Z" fill="{s["shade"]}" opacity="0.72"/>'
        ridge = f'<line x1="16" y1="10" x2="43" y2="54" stroke="{s["stroke"]}" stroke-width="2.4" stroke-linecap="round"/>'
        inner = _stroke_path(d, s, sw=4.0) + bevel + ridge + _stroke_path(d, s, fill_override="none", sw=4.0)
    elif k == "crescent":
        # 12 Minimal Crescent: sleek crescent blade pointing top-left (16,10)
        d = "M 16,10 C 44,24 68,46 66,70 C 54,56 36,56 26,74 C 19,52 16,32 16,10 Z"
        inner = _stroke_path(d, s, sw=4.0)
    elif k == "chevron":
        # 13 Double Chevron: layered dual-chevron arrow pointing top-left (16,10)
        top_v = "M 16,10 L 68,42 L 54,48 L 28,32 L 36,64 L 24,72 Z"
        bot_v = "M 32,42 L 70,66 L 58,73 L 40,61 L 47,84 L 36,90 Z"
        inner = _stroke_path(bot_v, s, fill_override=s["shade"], sw=3.8) + _stroke_path(top_v, s, sw=4.0)
    elif k == "stencil":
        # 14 Stencil Cut: arrow cleanly segmented by stencil gaps
        left_wing = "M 16,10 L 16,74 L 32,59 L 25,24 Z"
        right_wing = "M 24,14 L 70,52 L 48,54 L 34,36 Z"
        tail = "M 36,64 L 46,87 L 57,82 L 46,60 Z"
        inner = _stroke_path(left_wing, s, sw=3.8) + _stroke_path(right_wing, s, sw=3.8) + _stroke_path(tail, s, sw=3.8)
    elif k == "kite":
        # 15 Diamond Kite: sharp asymmetric kite pointing top-left (16,10)
        d = "M 16,10 L 66,42 L 54,78 L 26,64 Z"
        shade = f'<path d="M 16,10 L 54,78 L 26,64 Z" fill="{s["shade"]}" opacity="0.72"/>'
        spine = f'<line x1="16" y1="10" x2="54" y2="78" stroke="{s["stroke"]}" stroke-width="2.4" stroke-linecap="round"/>'
        inner = _stroke_path(d, s, sw=4.0) + shade + spine + _stroke_path(d, s, fill_override="none", sw=4.0)
    elif k == "ribbon":
        # 16 Ribbon Twist: folded Z-ribbon arrow pointing top-left (16,10)
        upper = "M 16,10 L 68,42 L 44,50 L 22,36 Z"
        mid = "M 22,36 L 56,58 L 36,66 L 18,52 Z"
        tail = "M 36,66 L 56,80 L 42,88 L 24,74 Z"
        inner = (
            _stroke_path(tail, s, fill_override=s["shade"], sw=3.8)
            + _stroke_path(mid, s, fill_override=s["shade"], sw=3.8)
            + _stroke_path(upper, s, sw=4.0)
        )
    elif k == "swiss_dot":
        # 17 Swiss Dot-Grid: rounded-corner geometric arrow + 2 micro dots at base
        d = "M 16,12 C 16,9 20,9 22,11 L 67,48 C 70,51 68,56 63,56 L 42,57 L 26,71 C 22,74 16,71 16,66 Z"
        dots = (
            f'<circle cx="46" cy="70" r="4.2" fill="{s["fill"]}" stroke="{s["stroke"]}" stroke-width="3.2"/>'
            f'<circle cx="53" cy="83" r="3.4" fill="{s["fill"]}" stroke="{s["stroke"]}" stroke-width="3.0"/>'
        )
        inner = _stroke_path(d, s, sw=4.2) + dots
    elif k == "retro_mac":
        # 18 Retro Mac Classic: crisp 90-degree classic pointer with strong edge
        d = "M 16,10 L 16,78 L 34,62 L 48,88 L 58,83 L 44,57 L 68,57 Z"
        inner = _stroke_path(d, s, sw=4.6)
    elif k == "floating_ring":
        # 19 Floating Ring-Base: sleek arrow cradled by a floating base arc
        d = "M 16,10 L 22,66 L 38,54 L 66,50 Z"
        arc = (
            f'<path d="M 30,74 A 18,18 0 0,0 60,56" fill="none" stroke="{s["stroke"]}" stroke-width="8.0" stroke-linecap="round"/>'
            f'<path d="M 30,74 A 18,18 0 0,0 60,56" fill="none" stroke="{s["fill"]}" stroke-width="3.8" stroke-linecap="round"/>'
        )
        inner = arc + _stroke_path(d, s, sw=4.0)
    elif k == "compass":
        # 20 Micro-Compass: sharp notched arrow with inner compass diamond
        d = "M 16,10 L 68,46 L 45,54 L 54,84 L 40,63 L 24,74 Z"
        notch = f'<polygon points="33,38 43,45 38,53 31,46" fill="{s["stroke"]}"/>'
        inner = _stroke_path(d, s, sw=4.0) + notch
    else:  # detached
        head = "M 16,10 L 18,68 L 37,54 L 68,54 Z"
        tail = "M 42,61 L 51,83 C 53,87 47,90 45,86 L 36,64 C 34,60 40,57 42,61 Z"
        inner = _stroke_path(head, s, sw=4.2) + _stroke_path(tail, s, sw=4.2)

    return f'<g transform="translate({tx},{ty}) scale({scale})">{inner}</g>'


def link_hand_svg(s: dict) -> str:
    k = s["pointer_kind"]
    if k == "pixel":
        d = (
            "M 34,10 H 44 V 34 H 52 V 30 H 60 V 34 H 68 V 38 H 76 V 64 H 70 V 78 H 64 V 86 H 32 V 76 "
            "H 26 V 66 H 20 V 54 H 28 V 58 H 34 Z"
        )
        lines = (
            f'<line x1="44" y1="34" x2="44" y2="52" stroke="{s["stroke"]}" stroke-width="3.5"/>'
            f'<line x1="54" y1="34" x2="54" y2="52" stroke="{s["stroke"]}" stroke-width="3.5"/>'
            f'<line x1="64" y1="36" x2="64" y2="52" stroke="{s["stroke"]}" stroke-width="3.5"/>'
        )
        return _wrap_svg(_stroke_path(d, s, sw=4.0) + lines)

    # Natural proportional hand matching classic Windows pointer silhouette
    hand_d = (
        "M 37,14 C 37,8 46,8 46,14 L 46,38 "
        "C 47,33 55,33 55,39 L 55,41 "
        "C 56,36 64,36 64,42 L 64,45 "
        "C 66,41 73,42 73,48 L 73,65 "
        "C 73,77 65,86 52,86 L 44,86 "
        "C 33,86 27,79 21,70 L 14,59 "
        "C 11,54 16,47 22,50 L 37,58 Z"
    )
    knuckles = (
        f'<path d="M 46,38 L 46,52 M 55,41 L 55,52 M 64,45 L 64,54" '
        f'fill="none" stroke="{s["stroke"]}" stroke-width="2.9" stroke-linecap="round"/>'
    )
    if k == "pebble":
        # Chubby rounded soft hand
        soft_d = (
            "M 33,17 C 33,9 45,9 45,17 L 45,36 "
            "C 48,31 56,32 56,38 L 56,40 "
            "C 59,35 67,36 67,42 L 67,44 "
            "C 70,40 77,42 77,49 L 77,63 "
            "C 77,77 67,87 52,87 L 41,87 "
            "C 30,87 23,78 18,67 L 13,57 C 10,50 18,45 24,50 L 33,57 Z"
        )
        return _wrap_svg(_stroke_path(soft_d, s, sw=4.4) + knuckles)
    if k == "origami":
        shade = f'<path d="M 44,50 L 75,54 C 74,73 65,86 52,86 L 42,86 Z" fill="{s["shade"]}" opacity="0.65"/>'
        return _wrap_svg(_stroke_path(hand_d, s) + shade + _stroke_path(hand_d, s, fill_override="none") + knuckles)
    if k == "nib":
        cuff = f'<path d="M 35,80 L 65,80 L 62,88 L 38,88 Z" fill="{s["shade"]}" stroke="{s["stroke"]}" stroke-width="3.6" stroke-linejoin="round"/>'
        return _wrap_svg(_stroke_path(hand_d, s) + knuckles + cuff)
    if k == "wing":
        return _wrap_svg(f'<g transform="rotate(-10 50 50)">{_stroke_path(hand_d, s) + knuckles}</g>')
    if k == "needle":
        return _wrap_svg(_stroke_path(hand_d, s, sw=3.4) + knuckles)
    if k == "chevron":
        cuff = (
            f'<path d="M 35,80 H 65 V 88 H 35 Z" fill="{s["shade"]}" stroke="{s["stroke"]}" stroke-width="3.2" stroke-linejoin="round"/>'
            f'<line x1="37" y1="75" x2="63" y2="75" stroke="{s["stroke"]}" stroke-width="2.6" stroke-linecap="round"/>'
        )
        return _wrap_svg(_stroke_path(hand_d, s) + knuckles + cuff)
    if k == "stencil":
        cuff = f'<path d="M 34,82 H 46 M 54,82 H 66" stroke="{s["stroke"]}" stroke-width="4.5" stroke-linecap="round"/>'
        return _wrap_svg(_stroke_path(hand_d, s, sw=3.8) + knuckles + cuff)
    if k == "swiss_dot":
        dot = f'<circle cx="50" cy="75" r="3.5" fill="{s["stroke"]}"/>'
        return _wrap_svg(_stroke_path(hand_d, s, sw=4.0) + knuckles + dot)
    if k == "retro_mac":
        lines = (
            f'<path d="M 41,58 V 74 M 50,58 V 74 M 59,58 V 74" '
            f'fill="none" stroke="{s["stroke"]}" stroke-width="3.0" stroke-linecap="round"/>'
        )
        return _wrap_svg(_stroke_path(hand_d, s, sw=4.4) + knuckles + lines)
    if k == "compass":
        gem = f'<polygon points="50,69 56,75 50,81 44,75" fill="{s["fill"]}" stroke="{s["stroke"]}" stroke-width="2.8"/>'
        return _wrap_svg(_stroke_path(hand_d, s) + knuckles + gem)
    if k in ("blade", "kite", "ribbon"):
        shade = f'<path d="M 44,50 L 75,54 C 74,73 65,86 52,86 L 42,86 Z" fill="{s["shade"]}" opacity="0.6"/>'
        return _wrap_svg(_stroke_path(hand_d, s) + shade + _stroke_path(hand_d, s, fill_override="none") + knuckles)
    return _wrap_svg(_stroke_path(hand_d, s) + knuckles)


def spinner_svg(s: dict, angle_deg: float, cx: float = 50, cy: float = 50, r: float = 26) -> str:
    sp = s["spinner_kind"]
    st, fl = _colors(s)
    acc = s["accent"]
    if sp == "hex":
        pts = " ".join(
            f"{cx + r * 0.95 * math.cos(math.radians(60 * i + angle_deg)):.1f},"
            f"{cy + r * 0.95 * math.sin(math.radians(60 * i + angle_deg)):.1f}"
            for i in range(6)
        )
        return (
            f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="9" stroke-linejoin="round"/>'
            f'<polygon points="{pts}" fill="none" stroke="{fl}" stroke-width="4.5" stroke-linejoin="round"/>'
        )
    if sp == "crosshair":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.75}" fill="none" stroke="{st}" stroke-width="6.5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.75}" fill="none" stroke="{fl}" stroke-width="3.2"/>'
            f'<path d="M {cx},{cy-r} V {cy-r*0.45} M {cx},{cy+r*0.45} V {cy+r} M {cx-r},{cy} H {cx-r*0.45} M {cx+r*0.45},{cy} H {cx+r}" '
            f'stroke="{st}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M {cx},{cy-r} V {cy-r*0.45} M {cx},{cy+r*0.45} V {cy+r} M {cx-r},{cy} H {cx-r*0.45} M {cx+r*0.45},{cy} H {cx+r}" '
            f'stroke="{fl}" stroke-width="2.8" stroke-linecap="round"/>'
            f'</g>'
        )
    if sp == "orbit_dot":
        dx = cx + r * 0.85 * math.cos(math.radians(angle_deg))
        dy = cy + r * 0.85 * math.sin(math.radians(angle_deg))
        return (
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.85}" fill="none" stroke="{st}" stroke-width="7.5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.85}" fill="none" stroke="{fl}" stroke-width="3.8"/>'
            f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{r*0.24}" fill="{fl}" stroke="{st}" stroke-width="3.2"/>'
        )
    if sp == "twin_arc":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<path d="M {cx-r*0.8},{cy} A {r*0.8},{r*0.8} 0 0,1 {cx+r*0.8},{cy}" fill="none" stroke="{st}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M {cx-r*0.8},{cy} A {r*0.8},{r*0.8} 0 0,1 {cx+r*0.8},{cy}" fill="none" stroke="{fl}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M {cx+r*0.52},{cy} A {r*0.52},{r*0.52} 0 0,1 {cx-r*0.52},{cy}" fill="none" stroke="{st}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<path d="M {cx+r*0.52},{cy} A {r*0.52},{r*0.52} 0 0,1 {cx-r*0.52},{cy}" fill="none" stroke="{acc}" stroke-width="3" stroke-linecap="round"/>'
            f'</g>'
        )
    if sp == "dashed":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.82}" fill="none" stroke="{st}" stroke-width="8" stroke-dasharray="14 10" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.82}" fill="none" stroke="{fl}" stroke-width="3.8" stroke-dasharray="14 10" stroke-linecap="round"/>'
            f'</g>'
        )
    if sp == "double_ring":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.88}" fill="none" stroke="{st}" stroke-width="6.5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.88}" fill="none" stroke="{fl}" stroke-width="3"/>'
            f'<path d="M {cx},{cy-r*0.5} A {r*0.5},{r*0.5} 0 1,1 {cx-r*0.5},{cy}" fill="none" stroke="{st}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<path d="M {cx},{cy-r*0.5} A {r*0.5},{r*0.5} 0 1,1 {cx-r*0.5},{cy}" fill="none" stroke="{fl}" stroke-width="3" stroke-linecap="round"/>'
            f'</g>'
        )
    if sp == "orbital":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.92}" ry="{r*0.42}" transform="rotate(-30 {cx} {cy})" fill="none" stroke="{st}" stroke-width="7"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.92}" ry="{r*0.42}" transform="rotate(-30 {cx} {cy})" fill="none" stroke="{fl}" stroke-width="3.5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.48}" fill="none" stroke="{st}" stroke-width="6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.48}" fill="none" stroke="{fl}" stroke-width="3"/>'
            f'</g>'
        )
    if sp == "octagon":
        pts = " ".join(
            f"{cx + r * 0.92 * math.cos(math.radians(45 * i + angle_deg)):.1f},"
            f"{cy + r * 0.92 * math.sin(math.radians(45 * i + angle_deg)):.1f}"
            for i in range(8)
        )
        return (
            f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="8.5" stroke-linejoin="miter"/>'
            f'<polygon points="{pts}" fill="none" stroke="{fl}" stroke-width="4.2" stroke-linejoin="miter"/>'
        )
    if sp == "crescent":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<path d="M {cx-r*0.25:.1f},{cy-r*0.85:.1f} A {r*0.92:.1f},{r*0.92:.1f} 0 1,1 {cx-r*0.25:.1f},{cy+r*0.85:.1f} '
            f'A {r*1.12:.1f},{r*1.12:.1f} 0 0,0 {cx-r*0.25:.1f},{cy-r*0.85:.1f} Z" fill="{fl}" stroke="{st}" stroke-width="3.6" stroke-linejoin="round"/>'
            f'</g>'
        )
    if sp == "concentric":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.92}" fill="none" stroke="{st}" stroke-width="6.5" stroke-dasharray="42 14" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.92}" fill="none" stroke="{fl}" stroke-width="3.0" stroke-dasharray="42 14" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.54}" fill="none" stroke="{st}" stroke-width="6.0"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.54}" fill="none" stroke="{fl}" stroke-width="2.8"/>'
            f'</g>'
        )
    if sp == "stencil_ring":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.86}" fill="none" stroke="{st}" stroke-width="8.5" stroke-dasharray="22 12"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.86}" fill="none" stroke="{fl}" stroke-width="4.2" stroke-dasharray="22 12"/>'
            f'</g>'
        )
    if sp == "diamond":
        pts = " ".join(
            f"{cx + r * 0.96 * math.cos(math.radians(90 * i + angle_deg)):.1f},"
            f"{cy + r * 0.96 * math.sin(math.radians(90 * i + angle_deg)):.1f}"
            for i in range(4)
        )
        return (
            f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="8.5" stroke-linejoin="round"/>'
            f'<polygon points="{pts}" fill="none" stroke="{fl}" stroke-width="4.2" stroke-linejoin="round"/>'
        )
    if sp == "ribbon_ring":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.92}" ry="{r*0.72}" fill="none" stroke="{st}" stroke-width="8.5"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.92}" ry="{r*0.72}" fill="none" stroke="{fl}" stroke-width="4.2"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.72}" ry="{r*0.92}" fill="none" stroke="{st}" stroke-width="6.5"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.72}" ry="{r*0.92}" fill="none" stroke="{s["shade"]}" stroke-width="3.0"/>'
            f'</g>'
        )
    if sp == "dot_ring":
        dots = []
        for i in range(8):
            a = math.radians(i * 45 + angle_deg)
            dx = cx + r * 0.86 * math.cos(a)
            dy = cy + r * 0.86 * math.sin(a)
            dr = r * (0.09 + 0.015 * i)
            dots.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{dr:.1f}" fill="{fl}" stroke="{st}" stroke-width="2.2"/>')
        return "".join(dots)
    if sp == "clock":
        mx = cx + r * 0.56 * math.cos(math.radians(angle_deg - 90))
        my = cy + r * 0.56 * math.sin(math.radians(angle_deg - 90))
        hx = cx + r * 0.36 * math.cos(math.radians(angle_deg * 0.25))
        hy = cy + r * 0.36 * math.sin(math.radians(angle_deg * 0.25))
        return (
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.9}" fill="{fl}" stroke="{st}" stroke-width="4.0"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{st}" stroke-width="3.2" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{st}" stroke-width="3.8" stroke-linecap="round"/>'
        )
    if sp == "halo_ring":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.76}" fill="none" stroke="{st}" stroke-width="7.5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.76}" fill="none" stroke="{fl}" stroke-width="3.6"/>'
            f'<path d="M {cx-r*0.96},{cy} A {r*0.96},{r*0.96} 0 0,1 {cx},{cy-r*0.96}" fill="none" stroke="{st}" stroke-width="5.5" stroke-linecap="round"/>'
            f'<path d="M {cx-r*0.96},{cy} A {r*0.96},{r*0.96} 0 0,1 {cx},{cy-r*0.96}" fill="none" stroke="{fl}" stroke-width="2.6" stroke-linecap="round"/>'
            f'</g>'
        )
    if sp == "compass":
        return (
            f'<g transform="rotate({angle_deg} {cx} {cy})">'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.78}" fill="none" stroke="{st}" stroke-width="7.5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.78}" fill="none" stroke="{fl}" stroke-width="3.6"/>'
            f'<path d="M {cx},{cy-r} V {cy-r*0.58} M {cx},{cy+r*0.58} V {cy+r} M {cx-r},{cy} H {cx-r*0.58} M {cx+r*0.58},{cy} H {cx+r}" '
            f'stroke="{st}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<path d="M {cx},{cy-r} V {cy-r*0.58} M {cx},{cy+r*0.58} V {cy+r} M {cx-r},{cy} H {cx-r*0.58} M {cx+r*0.58},{cy} H {cx+r}" '
            f'stroke="{fl}" stroke-width="3.0" stroke-linecap="round"/>'
            f'</g>'
        )
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r*0.82}" fill="none" stroke="{st}" stroke-width="9"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r*0.82}" fill="none" stroke="{s["shade"]}" stroke-width="4.5" opacity="0.5"/>'
        f'<g transform="rotate({angle_deg} {cx} {cy})">'
        f'<path d="M {cx},{cy-r*0.82} A {r*0.82},{r*0.82} 0 0,1 {cx+r*0.82},{cy}" fill="none" stroke="{fl}" stroke-width="5" stroke-linecap="round"/>'
        f'</g>'
    )


def _text_svg(s: dict) -> str:
    k = s["pointer_kind"]
    if k == "pebble":
        # Rounded bone/pill I-beam matching 03 Soft Pebble
        d = (
            "M 40,14 C 33,14 33,24 40,24 L 44,24 L 44,76 L 40,76 C 33,76 33,86 40,86 "
            "L 60,86 C 67,86 67,76 60,76 L 56,76 L 56,24 L 60,24 C 67,24 67,14 60,14 Z"
        )
        return _wrap_svg(_stroke_path(d, s, sw=4.0))
    if k == "dart":
        # Sharp triangular/chevron-capped I-beam
        d = "M 32,14 L 50,24 L 68,14 L 68,20 L 54,28 L 54,72 L 68,80 L 68,86 L 50,76 L 32,86 L 32,80 L 46,72 L 46,28 L 32,20 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.6))
    if k == "origami":
        # Faceted diamond-tipped I-beam matching 05 Origami Fold
        d = "M 33,14 L 50,23 L 67,14 L 63,23 L 54,28 L 54,72 L 63,77 L 67,86 L 50,77 L 33,86 L 37,77 L 46,72 L 46,28 L 37,23 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.6))
    if k == "needle":
        # Ultra-thin technical I-beam
        d = "M 38,14 H 62 V 19 H 52.5 V 81 H 62 V 86 H 38 V 81 H 47.5 V 19 H 38 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.0))
    if k == "pixel":
        d = "M 34,14 H 66 V 20 H 54 V 80 H 66 V 86 H 34 V 80 H 46 V 20 H 34 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.8))
    if k == "wing":
        # Slanted aerodynamic I-beam matching 08 Swept Wing
        d = "M 34,14 H 66 V 22 H 54 V 78 H 66 V 86 H 34 V 78 H 46 V 22 H 34 Z"
        return _wrap_svg(f'<g transform="rotate(-10 50 50)">{_stroke_path(d, s, sw=3.6)}</g>')
    if k == "nib":
        # Calligraphic serif I-beam with center tick
        d = "M 32,14 Q 50,20 68,14 V 21 Q 54,23 54,30 V 70 Q 54,77 68,79 V 86 Q 50,80 32,86 V 79 Q 46,77 46,70 V 30 Q 46,23 32,21 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.6))
    if k == "detached":
        # Split/detached arc I-beam matching 10 Detached Tail
        top = "M 33,15 Q 50,24 67,15 L 67,21 Q 54,25 54,30 L 54,44 L 46,44 L 46,30 Q 46,25 33,21 Z"
        bot = "M 46,56 L 54,56 L 54,70 Q 54,75 67,79 L 67,85 Q 50,76 33,85 L 33,79 Q 46,75 46,70 Z"
        return _wrap_svg(_stroke_path(top, s, sw=3.6) + _stroke_path(bot, s, sw=3.6))
    if k == "blade":
        # 11 Chamfered Blade: hourglass flared bevel I-beam
        d = "M 34,14 H 66 L 56,30 V 70 L 66,86 H 34 L 44,70 V 30 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.6))
    if k == "crescent":
        # 12 Minimal Crescent: concave pinched hourglass I-beam
        d = "M 35,14 Q 50,22 65,14 Q 53,50 65,86 Q 50,78 35,86 Q 47,50 35,14 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.6))
    if k == "chevron":
        # 13 Double Chevron: double-walled technical I-beam
        d = "M 32,14 H 68 V 22 H 55 V 78 H 68 V 86 H 32 V 78 H 45 V 22 H 32 Z"
        inner_line = f'<line x1="50" y1="22" x2="50" y2="78" stroke="{s["stroke"]}" stroke-width="2.4"/>'
        return _wrap_svg(_stroke_path(d, s, sw=3.6) + inner_line)
    if k == "stencil":
        # 14 Stencil Cut: broken T-brackets & segmented center stem
        st, fl = _colors(s)
        parts = [
            "M 34,16 H 66 M 50,16 V 28",
            "M 50,36 V 64",
            "M 50,72 V 84 M 34,84 H 66",
        ]
        svg = "".join(
            f'<path d="{p}" fill="none" stroke="{st}" stroke-width="8.0" stroke-linecap="square"/>'
            f'<path d="{p}" fill="none" stroke="{fl}" stroke-width="3.6" stroke-linecap="square"/>'
            for p in parts
        )
        return _wrap_svg(svg)
    if k == "kite":
        # 15 Diamond Kite: diamond-tipped vertical I-beam
        d = "M 50,10 L 62,22 L 54,30 V 70 L 62,78 L 50,90 L 38,78 L 46,70 V 30 L 38,22 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.6))
    if k == "ribbon":
        # 16 Ribbon Twist: S-curved ribbon I-beam
        d = "M 36,16 C 52,12 66,20 64,28 C 60,36 48,32 48,48 C 48,64 60,64 64,72 C 66,80 50,88 36,84 C 42,76 42,68 42,50 C 42,32 42,24 36,16 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.6))
    if k == "swiss_dot":
        # 17 Swiss Dot-Grid: vertical stem with 4 Swiss corner dots
        st, fl = _colors(s)
        stem = (
            f'<line x1="50" y1="22" x2="50" y2="78" stroke="{st}" stroke-width="8.0" stroke-linecap="round"/>'
            f'<line x1="50" y1="22" x2="50" y2="78" stroke="{fl}" stroke-width="3.6" stroke-linecap="round"/>'
        )
        dots = "".join(
            f'<circle cx="{x}" cy="{y}" r="4.5" fill="{fl}" stroke="{st}" stroke-width="2.8"/>'
            for x, y in [(36, 17), (64, 17), (36, 83), (64, 83)]
        )
        return _wrap_svg(stem + dots)
    if k == "retro_mac":
        # 18 Retro Mac Classic: serif I-beam with center horizontal crossbar
        d = "M 34,14 H 66 V 21 H 54 V 47 H 60 V 53 H 54 V 79 H 66 V 86 H 34 V 79 H 46 V 53 H 40 V 47 H 46 V 21 H 34 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.6))
    if k == "floating_ring":
        # 19 Floating Ring-Base: I-beam framed by subtle halo arcs
        d = "M 36,16 H 64 V 23 H 54 V 77 H 64 V 84 H 36 V 77 H 46 V 23 H 36 Z"
        st, fl = _colors(s)
        halo = (
            f'<ellipse cx="50" cy="50" rx="22" ry="38" fill="none" stroke="{st}" stroke-width="5.5" stroke-dasharray="28 32"/>'
            f'<ellipse cx="50" cy="50" rx="22" ry="38" fill="none" stroke="{fl}" stroke-width="2.4" stroke-dasharray="28 32"/>'
        )
        return _wrap_svg(halo + _stroke_path(d, s, sw=3.4))
    if k == "compass":
        # 20 Micro-Compass: technical I-beam with center compass crosshair tick
        d = "M 34,14 H 66 V 20 H 54 V 47 H 62 V 53 H 54 V 80 H 66 V 86 H 34 V 80 H 46 V 53 H 38 V 47 H 46 V 20 H 34 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.4))
    # classic & hollow
    d = "M 34,14 H 66 V 22 H 54 V 78 H 66 V 86 H 34 V 78 H 46 V 22 H 34 Z"
    return _wrap_svg(_stroke_path(d, s, sw=3.6))


def _double_arrow_svg(s: dict, rot: float = 0.0) -> str:
    k = s["pointer_kind"]
    if k == "pebble":
        d = "M 50,12 C 54,12 64,23 64,27 C 64,30 58,30 55,30 V 70 C 58,70 64,70 64,73 C 64,77 54,88 50,88 C 46,88 36,77 36,73 C 36,70 42,70 45,70 V 30 C 42,30 36,30 36,27 C 36,23 46,12 50,12 Z"
    elif k == "dart":
        d = "M 50,10 L 66,30 L 53,26 V 74 L 66,70 L 50,90 L 34,70 L 47,74 V 26 L 34,30 Z"
    elif k == "needle":
        d = "M 50,10 L 61,28 H 53 V 72 H 61 L 50,90 L 39,72 H 47 V 28 H 39 Z"
    elif k == "detached":
        top = "M 50,10 L 64,28 H 36 Z"
        mid = "M 46,35 H 54 V 65 H 46 Z"
        bot = "M 50,90 L 64,72 H 36 Z"
        return _wrap_svg(f'<g transform="rotate({rot} 50 50)">{_stroke_path(top, s, sw=3.6) + _stroke_path(mid, s, sw=3.6) + _stroke_path(bot, s, sw=3.6)}</g>')
    elif k == "origami":
        d = "M 50,10 L 66,28 H 55 V 72 H 66 L 50,90 L 34,72 H 45 V 28 H 34 Z"
        sh = f'<path d="M 50,10 L 66,28 H 55 V 72 H 66 L 50,90 Z" fill="{s["shade"]}" opacity="0.6"/>'
        return _wrap_svg(f'<g transform="rotate({rot} 50 50)">{_stroke_path(d, s, sw=3.6) + sh + _stroke_path(d, s, fill_override="none", sw=3.6)}</g>')
    elif k == "kite":
        d = "M 50,8 L 62,24 L 54,32 V 68 L 62,76 L 50,92 L 38,76 L 46,68 V 32 L 38,24 Z"
    elif k == "stencil":
        top = "M 50,10 L 65,28 H 35 Z"
        mid = "M 46,36 H 54 V 64 H 46 Z"
        bot = "M 50,90 L 65,72 H 35 Z"
        return _wrap_svg(f'<g transform="rotate({rot} 50 50)">{_stroke_path(top, s, sw=3.6) + _stroke_path(mid, s, sw=3.6) + _stroke_path(bot, s, sw=3.6)}</g>')
    elif k == "blade":
        d = "M 50,10 L 64,28 L 54,32 V 68 L 64,72 L 50,90 L 36,72 L 46,68 V 32 L 36,28 Z"
    elif k == "swiss_dot":
        st, fl = _colors(s)
        d = "M 50,12 L 64,28 H 54 V 72 H 64 L 50,88 L 36,72 H 46 V 28 H 36 Z"
        dot = f'<circle cx="50" cy="50" r="5" fill="{st}"/>'
        return _wrap_svg(f'<g transform="rotate({rot} 50 50)">{_stroke_path(d, s, sw=3.8) + dot}</g>')
    elif k in ("compass", "floating_ring"):
        st, fl = _colors(s)
        d = "M 50,10 L 65,28 H 54 V 72 H 65 L 50,90 L 35,72 H 46 V 28 H 35 Z"
        ring = f'<circle cx="50" cy="50" r="10" fill="{fl}" stroke="{st}" stroke-width="3.2"/>'
        return _wrap_svg(f'<g transform="rotate({rot} 50 50)">{_stroke_path(d, s, sw=3.6) + ring}</g>')
    else:
        d = "M 50,10 L 66,28 H 55 V 72 H 66 L 50,90 L 34,72 H 45 V 28 H 34 Z"
    return _wrap_svg(f'<g transform="rotate({rot} 50 50)">{_stroke_path(d, s, sw=3.6)}</g>')


def role_svg(s: dict, role: str, angle: float = 0.0) -> str:
    st, fl = _colors(s)
    k = s["pointer_kind"]

    if role == "normal":
        return _wrap_svg(pointer_svg(s, scale=0.80, tx=2, ty=2))
    if role == "link":
        return link_hand_svg(s)
    if role == "busy":
        return _wrap_svg(spinner_svg(s, angle, 50, 50, 26))
    if role == "working":
        return _wrap_svg(pointer_svg(s, scale=0.80, tx=2, ty=2) + spinner_svg(s, angle, 70, 72, 17))
    if role == "help":
        q = (
            f'<path d="M 65,58 C 65,50 79,50 79,58 C 79,64 72,65 72,71" fill="none" stroke="{st}" stroke-width="8.5" stroke-linecap="round"/>'
            f'<path d="M 65,58 C 65,50 79,50 79,58 C 79,64 72,65 72,71" fill="none" stroke="{fl}" stroke-width="4.2" stroke-linecap="round"/>'
            f'<circle cx="72" cy="81" r="4.8" fill="{fl}" stroke="{st}" stroke-width="2.6"/>'
        )
        return _wrap_svg(pointer_svg(s, scale=0.80, tx=2, ty=2) + q)
    if role == "text":
        return _text_svg(s)
    if role == "precision":
        gap = 12 if k in ("detached", "stencil") else 10
        sw_o, sw_i = (6.0, 2.8) if k == "needle" else (8.0, 3.8)
        center = (
            f'<circle cx="50" cy="50" r="14" fill="none" stroke="{st}" stroke-width="5"/><circle cx="50" cy="50" r="14" fill="none" stroke="{fl}" stroke-width="2.4"/>'
            if k in ("pebble", "needle", "wing", "compass", "floating_ring")
            else f'<circle cx="50" cy="50" r="4.5" fill="{fl}" stroke="{st}" stroke-width="2.4"/>'
        )
        body = (
            f'<path d="M 50,14 V {50-gap} M 50,{50+gap} V 86 M 14,50 H {50-gap} M {50+gap},50 H 86" stroke="{st}" stroke-width="{sw_o}" stroke-linecap="round"/>'
            f'<path d="M 50,14 V {50-gap} M 50,{50+gap} V 86 M 14,50 H {50-gap} M {50+gap},50 H 86" stroke="{fl}" stroke-width="{sw_i}" stroke-linecap="round"/>'
            + center
        )
        return _wrap_svg(body)
    if role == "unavailable":
        if k in ("origami", "kite"):
            pts = "50,18 82,50 50,82 18,50"
            body = (
                f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="9.5" stroke-linejoin="round"/>'
                f'<line x1="32" y1="32" x2="68" y2="68" stroke="{st}" stroke-width="9.0" stroke-linecap="round"/>'
                f'<polygon points="{pts}" fill="none" stroke="{fl}" stroke-width="4.6" stroke-linejoin="round"/>'
                f'<line x1="32" y1="32" x2="68" y2="68" stroke="{fl}" stroke-width="4.4" stroke-linecap="round"/>'
            )
            return _wrap_svg(body)
        if k == "blade":
            pts = "36,20 64,20 80,36 80,64 64,80 36,80 20,64 20,36"
            body = (
                f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="9.5" stroke-linejoin="miter"/>'
                f'<line x1="30" y1="30" x2="70" y2="70" stroke="{st}" stroke-width="9.0" stroke-linecap="round"/>'
                f'<polygon points="{pts}" fill="none" stroke="{fl}" stroke-width="4.6" stroke-linejoin="miter"/>'
                f'<line x1="30" y1="30" x2="70" y2="70" stroke="{fl}" stroke-width="4.4" stroke-linecap="round"/>'
            )
            return _wrap_svg(body)
        dash = ' stroke-dasharray="22 10"' if k == "stencil" else ""
        body = (
            f'<circle cx="50" cy="50" r="28" fill="none" stroke="{st}" stroke-width="9.5"{dash}/>'
            f'<line x1="30" y1="30" x2="70" y2="70" stroke="{st}" stroke-width="9.5" stroke-linecap="round"/>'
            f'<circle cx="50" cy="50" r="28" fill="none" stroke="{fl}" stroke-width="4.8"{dash}/>'
            f'<line x1="30" y1="30" x2="70" y2="70" stroke="{fl}" stroke-width="4.8" stroke-linecap="round"/>'
        )
        return _wrap_svg(body)
    if role == "handwriting":
        if k == "pebble":
            d = "M 18,82 C 18,74 22,64 26,60 L 66,20 C 71,15 78,15 82,19 C 86,23 86,30 81,35 L 41,75 C 37,79 26,82 18,82 Z"
        else:
            d = "M 18,82 L 26,62 L 68,20 C 72,16 78,16 81,19 C 84,22 84,28 80,32 L 38,74 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.8))
    if role == "size_ns":
        return _double_arrow_svg(s, 0.0)
    if role == "size_we":
        return _double_arrow_svg(s, 90.0)
    if role == "size_nwse":
        return _double_arrow_svg(s, -45.0)
    if role == "size_nesw":
        return _double_arrow_svg(s, 45.0)
    if role == "move":
        d = (
            "M 50,10 L 62,24 H 54 V 46 H 76 V 38 L 90,50 L 76,62 V 54 H 54 V 76 H 62 "
            "L 50,90 L 38,76 H 46 V 54 H 24 V 62 L 10,50 L 24,38 V 46 H 46 V 24 H 38 Z"
        )
        return _wrap_svg(_stroke_path(d, s, sw=3.4))
    if role == "alternate":
        if k == "pebble":
            d = "M 50,12 C 55,12 68,32 66,37 C 64,41 56,40 55,40 V 82 C 55,86 45,86 45,82 V 40 C 44,40 36,41 34,37 C 32,32 45,12 50,12 Z"
        else:
            d = "M 50,10 L 68,36 H 55 V 86 H 45 V 36 H 32 Z"
        return _wrap_svg(_stroke_path(d, s, sw=3.8))
    if role == "pin":
        d = "M 50,14 C 33,14 22,26 22,42 C 22,61 50,88 50,88 C 50,88 78,61 78,42 C 78,26 67,14 50,14 Z"
        hole = f'<circle cx="50" cy="41" r="9" fill="{st}"/>'
        return _wrap_svg(_stroke_path(d, s, sw=3.8) + hole)
    if role == "person":
        head = _stroke_path("M 50,18 A 14,14 0 1,1 49.9,18 Z", s, sw=3.8)
        body = _stroke_path("M 24,84 C 24,62 35,54 50,54 C 65,54 76,62 76,84 Z", s, sw=3.8)
        return _wrap_svg(head + body)
    return _wrap_svg(pointer_svg(s))
