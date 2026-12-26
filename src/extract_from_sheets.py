"""Extract exact Pointer, Link Hand, Text I-Beam, and Wait icons directly from the approved concept sheets."""
from collections import deque
from pathlib import Path
import numpy as np
from PIL import Image


def extract_card_icons(sheet_path: Path, is_second_sheet: bool = False) -> list[list[Image.Image]]:
    """Return list of 10 cards, each containing [pointer, hand, text, wait] RGBA images."""
    img = Image.open(sheet_path).convert("RGB")
    arr = np.array(img, dtype=np.float32)
    H, W, _ = arr.shape

    # Detect card rectangles by finding slate-colored regions (approx RGB 85-105, 95-115, 105-125)
    # In both 1344x756 sheets, 2 rows x 5 cols of cards are evenly spaced.
    # Let's locate exact card bounding boxes via row/col projection of dark-slate vs light outer background.
    # Outer background is bright (>180), cards are medium-dark slate (~80..120).
    is_slate = (arr.mean(axis=2) > 65) & (arr.mean(axis=2) < 135)
    row_cov = is_slate.mean(axis=1)
    col_cov = is_slate.mean(axis=0)

    def find_spans(cov: np.ndarray, thresh: float = 0.25, min_len: int = 100) -> list[tuple[int, int]]:
        spans = []
        in_span = False
        start = 0
        for i, v in enumerate(cov):
            if v > thresh and not in_span:
                in_span = True
                start = i
            elif v <= thresh and in_span:
                in_span = False
                if i - start >= min_len:
                    spans.append((start, i))
        if in_span and len(cov) - start >= min_len:
            spans.append((start, len(cov)))
        return spans

    row_spans = find_spans(row_cov, 0.30, 150)
    col_spans = find_spans(col_cov, 0.30, 150)
    assert len(row_spans) == 2 and len(col_spans) == 5, f"Found rows={row_spans}, cols={col_spans}"

    cards_icons = []
    for r0, r1 in row_spans:
        for c0, c1 in col_spans:
            card = arr[r0:r1, c0:c1]
            ch, cw, _ = card.shape
            # Icon band: middle vertical slice (avoid top title and bottom label)
            y_top = int(ch * (0.30 if is_second_sheet else 0.28))
            y_bot = int(ch * (0.62 if is_second_sheet else 0.72))
            band = card[y_top:y_bot, int(cw * 0.06):int(cw * 0.94)]

            # Estimate card background color from top-left of band
            bg = np.median(band[:10, :10], axis=(0, 1))
            dist = np.linalg.norm(band - bg, axis=2)

            # Find 4 horizontal icon spans
            fg_mask = dist > 22.0
            col_fg = fg_mask.any(axis=0)
            # Merge tiny 1-2px gaps inside an icon, split on >= 6px gaps between icons
            x_spans = []
            in_x = False
            xs = 0
            gap = 0
            for x, has_fg in enumerate(col_fg):
                if has_fg:
                    if not in_x:
                        in_x = True
                        xs = x
                    gap = 0
                else:
                    if in_x:
                        gap += 1
                        if gap >= 5:
                            end_x = x - gap + 1
                            if end_x - xs >= 6:
                                x_spans.append((xs, end_x))
                            in_x = False
            if in_x:
                end_x = len(col_fg)
                if end_x - xs >= 6:
                    x_spans.append((xs, end_x))

            # Keep the 4 largest horizontal spans if any stray noise appeared
            if len(x_spans) > 4:
                x_spans = sorted(x_spans, key=lambda sp: sp[1] - sp[0], reverse=True)[:4]
                x_spans.sort(key=lambda sp: sp[0])

            icons_out = []
            for x0, x1 in x_spans:
                # Pad slightly
                px0 = max(0, x0 - 4)
                px1 = min(band.shape[1], x1 + 4)
                sub = band[:, px0:px1]
                sub_dist = dist[:, px0:px1]
                # Tight vertical crop
                ys = np.where((sub_dist > 22.0).any(axis=1))[0]
                if len(ys) == 0:
                    icons_out.append(Image.new("RGBA", (48, 48), (0, 0, 0, 0)))
                    continue
                py0 = max(0, int(ys[0]) - 4)
                py1 = min(sub.shape[0], int(ys[-1]) + 5)
                patch = sub[py0:py1].copy()
                pdist = sub_dist[py0:py1]

                # Flood-fill background from all 4 borders so enclosed white interiors stay 100% opaque,
                # while exterior (and hollow interiors that are slate-colored!) become transparent.
                ph, pw = pdist.shape
                visited = np.zeros((ph, pw), dtype=bool)
                q = deque()
                for x in range(pw):
                    if pdist[0, x] < 24.0:
                        visited[0, x] = True
                        q.append((0, x))
                    if pdist[ph - 1, x] < 24.0:
                        visited[ph - 1, x] = True
                        q.append((ph - 1, x))
                for y in range(ph):
                    if pdist[y, 0] < 24.0 and not visited[y, 0]:
                        visited[y, 0] = True
                        q.append((y, 0))
                    if pdist[y, pw - 1] < 24.0 and not visited[y, pw - 1]:
                        visited[y, pw - 1] = True
                        q.append((y, pw - 1))

                while q:
                    cy, cx = q.popleft()
                    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < ph and 0 <= nx < pw and not visited[ny, nx]:
                            if pdist[ny, nx] < 28.0:
                                visited[ny, nx] = True
                                q.append((ny, nx))

                # Remove isolated faint background grid dots (low contrast < 42 and small isolated area)
                strong = pdist > 45.0
                # Dilate strong mask by 3px iteratively to keep anti-aliased edges of real icons, drop isolated faint dots
                keep = strong.copy()
                for _ in range(4):
                    padded = np.pad(keep, 1, mode="constant", constant_values=False)
                    keep = (
                        padded[:-2, :-2] | padded[:-2, 1:-1] | padded[:-2, 2:] |
                        padded[1:-1, :-2] | padded[1:-1, 1:-1] | padded[1:-1, 2:] |
                        padded[2:, :-2] | padded[2:, 1:-1] | padded[2:, 2:]
                    )
                is_slate_interior = pdist < 14.0
                bg_mask = visited | is_slate_interior | (~keep)

                alpha = np.where(bg_mask, 0.0, 255.0)
                # Feather 1px boundary where pdist is between 14 and 32
                edge = (~bg_mask) & (pdist < 34.0)
                alpha[edge] = np.clip((pdist[edge] - 12.0) / 22.0, 0.0, 1.0) * 255.0

                # Tight crop again after removing dots
                nz = np.where(alpha > 15)
                if len(nz[0]) == 0:
                    icons_out.append(Image.new("RGBA", (48, 48), (0, 0, 0, 0)))
                    continue
                cy0, cy1 = int(nz[0].min()), int(nz[0].max()) + 1
                cx0, cx1 = int(nz[1].min()), int(nz[1].max()) + 1

                rgba = np.zeros((ph, pw, 4), dtype=np.uint8)
                rgba[:, :, :3] = np.clip(patch, 0, 255).astype(np.uint8)
                rgba[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
                icons_out.append(Image.fromarray(rgba[cy0:cy1, cx0:cx1], "RGBA"))

            cards_icons.append(icons_out)
    return cards_icons


if __name__ == "__main__":
    root = Path(r"C:\Users\caque\Documents\My Workspace\Antigravity\Mods_e_Softwares\Softwares\CustomCursorPack")
    for sheet_name, is_s2, out_name in [
        ("10_silhuetas_branco.jpg", False, "verify_extracted_01_10.png"),
        ("20_silhuetas_branco.jpg", True, "verify_extracted_11_20.png"),
    ]:
        cards = extract_card_icons(root / "assets" / sheet_name, is_second_sheet=is_s2)
        prev = Image.new("RGB", (900, 620), "#2E3440")
        for idx, icons in enumerate(cards):
            col, row = idx % 2, idx // 2
            x0, y0 = 30 + col * 440, 20 + row * 120
            for i, ic in enumerate(icons):
                ic_fit = ic.copy()
                ic_fit.thumbnail((56, 56), Image.Resampling.LANCZOS)
                prev.paste(ic_fit, (x0 + i * 85, y0 + 20), ic_fit)
        prev.save(root / "assets" / out_name, "PNG")
        print(f"{sheet_name}: extracted {len(cards)} cards -> {[len(c) for c in cards]}")
