"""Build crisp 4K-native (32/48/64/96) Windows cursor packs (.cur, 30fps .ani, Instalar.inf) from pure SVG."""
import io
from pathlib import Path
from PIL import Image
import resvg_py

from cursor_encoder import save_cur, save_ani
from svg_shapes import STYLES, role_svg

ROLES = [
    ("normal", "01_normal.cur", (0.148, 0.10), False),
    ("help", "02_help.cur", (0.148, 0.10), False),
    ("working", "03_working.ani", (0.148, 0.10), True),
    ("busy", "04_busy.ani", (0.50, 0.50), True),
    ("precision", "05_precision.cur", (0.50, 0.50), False),
    ("text", "06_text.cur", (0.50, 0.50), False),
    ("handwriting", "07_handwriting.cur", (0.18, 0.82), False),
    ("unavailable", "08_unavailable.cur", (0.50, 0.50), False),
    ("size_ns", "09_size_ns.cur", (0.50, 0.50), False),
    ("size_we", "10_size_we.cur", (0.50, 0.50), False),
    ("size_nwse", "11_size_nwse.cur", (0.50, 0.50), False),
    ("size_nesw", "12_size_nesw.cur", (0.50, 0.50), False),
    ("move", "13_move.cur", (0.50, 0.50), False),
    ("alternate", "14_alternate.cur", (0.50, 0.10), False),
    ("link", "15_link.cur", (0.38, 0.12), False),
    ("pin", "16_pin.cur", (0.50, 0.86), False),
    ("person", "17_person.cur", (0.50, 0.50), False),
]

SIZES = (32, 48, 64, 96)


def render_svg(svg: str, size: int) -> Image.Image:
    hi = 384
    png_bytes = resvg_py.svg_to_bytes(svg, width=hi, height=hi)
    img = Image.open(io.BytesIO(png_bytes)).convert("RGBA")
    return img.resize((size, size), Image.Resampling.LANCZOS)


def make_svg_frames(svg: str, hs_norm: tuple[float, float]) -> list[tuple[Image.Image, tuple[int, int]]]:
    return [
        (
            render_svg(svg, sz),
            (
                max(0, min(sz - 1, round(hs_norm[0] * sz))),
                max(0, min(sz - 1, round(hs_norm[1] * sz))),
            ),
        )
        for sz in SIZES
    ]


def write_inf(pack_dir: Path, scheme_name: str) -> None:
    inf = f"""[Version]
signature="$CHICAGO$"

[DefaultInstall]
CopyFiles = Scheme.Cur
AddReg    = Scheme.Reg

[DestinationDirs]
Scheme.Cur = 10,"%CUR_DIR%"

[Scheme.Reg]
HKCU,"Control Panel\\Cursors\\Schemes","%SCHEME_NAME%",,"%10%\\%CUR_DIR%\\%pointer%,%10%\\%CUR_DIR%\\%help%,%10%\\%CUR_DIR%\\%work%,%10%\\%CUR_DIR%\\%busy%,%10%\\%CUR_DIR%\\%Cross%,%10%\\%CUR_DIR%\\%Text%,%10%\\%CUR_DIR%\\%Hand%,%10%\\%CUR_DIR%\\%Unavailiable%,%10%\\%CUR_DIR%\\%Vert%,%10%\\%CUR_DIR%\\%Horz%,%10%\\%CUR_DIR%\\%Dgn1%,%10%\\%CUR_DIR%\\%Dgn2%,%10%\\%CUR_DIR%\\%move%,%10%\\%CUR_DIR%\\%alternate%,%10%\\%CUR_DIR%\\%link%,%10%\\%CUR_DIR%\\%pin%,%10%\\%CUR_DIR%\\%person%"

[Scheme.Cur]
"01_normal.cur"
"02_help.cur"
"03_working.ani"
"04_busy.ani"
"05_precision.cur"
"06_text.cur"
"07_handwriting.cur"
"08_unavailable.cur"
"09_size_ns.cur"
"10_size_we.cur"
"11_size_nwse.cur"
"12_size_nesw.cur"
"13_move.cur"
"14_alternate.cur"
"15_link.cur"
"16_pin.cur"
"17_person.cur"

[Strings]
CUR_DIR     = "Cursors\\{pack_dir.name}"
SCHEME_NAME = "{scheme_name}"
pointer     = "01_normal.cur"
help        = "02_help.cur"
work        = "03_working.ani"
busy        = "04_busy.ani"
Cross       = "05_precision.cur"
Text        = "06_text.cur"
Hand        = "07_handwriting.cur"
Unavailiable= "08_unavailable.cur"
Vert        = "09_size_ns.cur"
Horz        = "10_size_we.cur"
Dgn1        = "11_size_nwse.cur"
Dgn2        = "12_size_nesw.cur"
move        = "13_move.cur"
alternate   = "14_alternate.cur"
link        = "15_link.cur"
pin         = "16_pin.cur"
person      = "17_person.cur"
"""
    (pack_dir / "Instalar.inf").write_text(inf, encoding="utf-8")


def main() -> None:
    root = Path(r"C:\Users\caque\Documents\My Workspace\Antigravity\Mods_e_Softwares\Softwares\CustomCursorPack")
    rel_dir = root / "release"
    rel_dir.mkdir(parents=True, exist_ok=True)

    for folder_name, style in STYLES.items():
        pack_dir = rel_dir / folder_name
        pack_dir.mkdir(parents=True, exist_ok=True)
        for role_key, fname, hs, animated in ROLES:
            out_file = pack_dir / fname
            if animated:
                # 24 frames at jiffies=2 (30 FPS silky smooth)
                ani_frames = [make_svg_frames(role_svg(style, role_key, angle=i * 15.0), hs) for i in range(24)]
                save_ani(ani_frames, out_file, jiffies=2)
            else:
                save_cur(make_svg_frames(role_svg(style, role_key), hs), out_file)

        write_inf(pack_dir, style["name"])
        print(f"Built 4K-polished {folder_name}")


if __name__ == "__main__":
    main()
