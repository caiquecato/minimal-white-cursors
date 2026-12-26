"""Generate a clean visual preview sheet of 10 tasteful Windows cursor themes."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

THEMES = [
    ("01. Obsidian Minimal", "#18181B", "#FAFAFA", "#D97706", "Grafite fosco + borda branca + âmbar"),
    ("02. Porcelain Clean", "#F8FAFC", "#1E293B", "#2563EB", "Marfim limpo + contorno grafite + azul"),
    ("03. Nord Frost", "#2E3440", "#ECEFF4", "#88C0D0", "Ardósia nórdica + neve + azul-gelo"),
    ("04. Warm Terracotta", "#1C1917", "#FEF3C7", "#EA580C", "Carvão quente + creme + cobre"),
    ("05. Sage Botanical", "#162A20", "#F4F7F5", "#52B788", "Musgo escuro + linho + sálvia"),
    ("06. Glass Outline", "#18181B88", "#FFFFFF", "#38BDF8", "Centro semitransparente + borda nítida"),
    ("07. Catppuccin Soft", "#1E1E2E", "#CDD6F4", "#FAB387", "Noite suave + lavanda + pêssego"),
    ("08. Swiss Precision", "#09090B", "#FFFFFF", "#DC2626", "Geométrico reto + ponto vermelho"),
    ("09. Titanium Silver", "#475569", "#F8FAFC", "#0EA5E9", "Cinza titânio + borda clara + aço"),
    ("10. Midnight Indigo", "#0F172A", "#F1F5F9", "#818CF8", "Índigo profundo + gelo + violeta"),
]


def hex_to_rgba(h: str) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    if len(h) == 6:
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16))


def draw_arrow(size: int, fill, stroke, accent, swiss: bool = False) -> Image.Image:
    s = size * 4
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pts = [
        (s * 0.18, s * 0.10),
        (s * 0.18, s * 0.84),
        (s * 0.36, s * 0.67),
        (s * 0.50, s * 0.90),
        (s * 0.61, s * 0.84),
        (s * 0.47, s * 0.61),
        (s * 0.72, s * 0.61),
    ]
    d.polygon(pts, fill=fill, outline=stroke, width=max(2, s // 28))
    if swiss:
        r = s * 0.055
        cx, cy = s * 0.18, s * 0.10
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=accent, outline=stroke, width=2)
    return img.resize((size, size), Image.Resampling.LANCZOS)


def draw_hand(size: int, fill, stroke, accent) -> Image.Image:
    s = size * 4
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    w = max(2, s // 28)
    # Clean stylized pointer hand
    # Palm
    d.rounded_rectangle((s * 0.28, s * 0.44, s * 0.76, s * 0.86), radius=s * 0.12, fill=fill, outline=stroke, width=w)
    # Index finger
    d.rounded_rectangle((s * 0.35, s * 0.12, s * 0.49, s * 0.56), radius=s * 0.07, fill=fill, outline=stroke, width=w)
    # Other fingers
    for x0 in (0.48, 0.59, 0.69):
        d.rounded_rectangle((s * x0, s * 0.36, s * (x0 + 0.10), s * 0.58), radius=s * 0.05, fill=fill, outline=stroke, width=w)
    # Thumb
    d.rounded_rectangle((s * 0.18, s * 0.50, s * 0.36, s * 0.66), radius=s * 0.07, fill=fill, outline=stroke, width=w)
    # Tiny accent dot on fingertip
    d.ellipse((s * 0.39, s * 0.17, s * 0.45, s * 0.23), fill=accent)
    return img.resize((size, size), Image.Resampling.LANCZOS)


def draw_ibeam(size: int, fill, stroke) -> Image.Image:
    s = size * 4
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    w = max(2, s // 26)
    # Outer stroke
    d.rectangle((s * 0.44, s * 0.16, s * 0.56, s * 0.84), fill=fill, outline=stroke, width=w)
    d.rectangle((s * 0.30, s * 0.14, s * 0.70, s * 0.24), fill=fill, outline=stroke, width=w)
    d.rectangle((s * 0.30, s * 0.76, s * 0.70, s * 0.86), fill=fill, outline=stroke, width=w)
    return img.resize((size, size), Image.Resampling.LANCZOS)


def draw_busy(size: int, stroke, accent) -> Image.Image:
    s = size * 4
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pad = s * 0.18
    d.arc((pad, pad, s - pad, s - pad), start=0, end=360, fill=(stroke[0], stroke[1], stroke[2], 90), width=int(s * 0.12))
    d.arc((pad, pad, s - pad, s - pad), start=-90, end=140, fill=accent, width=int(s * 0.12))
    return img.resize((size, size), Image.Resampling.LANCZOS)


def main():
    cols, rows = 2, 5
    card_w, card_h = 540, 175
    pad = 24
    W = cols * card_w + (cols + 1) * pad
    H = rows * card_h + (rows + 1) * pad + 60
    canvas = Image.new("RGB", (W, H), "#0B0D12")
    d = ImageDraw.Draw(canvas)

    try:
        font_title = ImageFont.truetype("C:\\Windows\\Fonts\\segoeuib.ttf", 22)
        font_sub = ImageFont.truetype("C:\\Windows\\Fonts\\segoeui.ttf", 15)
        font_hdr = ImageFont.truetype("C:\\Windows\\Fonts\\segoeuib.ttf", 26)
    except Exception:
        font_title = font_sub = font_hdr = ImageFont.load_default()

    d.text((pad, 18), "10 Opcoes de Cursor — Escolha o numero (1 a 10)", fill="#F8FAFC", font=font_hdr)

    for idx, (name, fill_h, stroke_h, acc_h, desc) in enumerate(THEMES):
        r, c = divmod(idx, cols)
        x0 = pad + c * (card_w + pad)
        y0 = 64 + pad + r * (card_h + pad)
        d.rounded_rectangle((x0, y0, x0 + card_w, y0 + card_h), radius=14, fill="#151922", outline="#272D3B", width=2)

        # Light & Dark preview strip
        strip_y = y0 + 62
        d.rounded_rectangle((x0 + 18, strip_y, x0 + 270, strip_y + 92), radius=10, fill="#F1F5F9")
        d.rounded_rectangle((x0 + 280, strip_y, x0 + 522, strip_y + 92), radius=10, fill="#090B10")

        fill = hex_to_rgba(fill_h)
        stroke = hex_to_rgba(stroke_h)
        acc = hex_to_rgba(acc_h)
        swiss = "Swiss" in name

        d.text((x0 + 18, y0 + 14), name, fill="#F8FAFC", font=font_title)
        d.text((x0 + 18, y0 + 40), desc, fill="#94A3B8", font=font_sub)

        # Palette dots
        for pi, col_h in enumerate((fill_h, stroke_h, acc_h)):
            cx = x0 + card_w - 78 + pi * 24
            cy = y0 + 26
            d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=hex_to_rgba(col_h), outline="#475569", width=1)

        icons = [
            draw_arrow(48, fill, stroke, acc, swiss=swiss),
            draw_hand(48, fill, stroke, acc),
            draw_ibeam(48, fill, stroke),
            draw_busy(48, stroke, acc),
        ]
        # Paste on light strip
        for ii, ic in enumerate(icons):
            canvas.paste(ic, (x0 + 28 + ii * 58, strip_y + 22), ic)
            canvas.paste(ic, (x0 + 290 + ii * 58, strip_y + 22), ic)

    out_path = Path(r"C:\Users\caque\Documents\My Workspace\Antigravity\Mods_e_Softwares\Softwares\CustomCursorPack\assets\10_opcoes_cursores.png")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, "PNG")
    print("Saved:", out_path)


if __name__ == "__main__":
    main()
