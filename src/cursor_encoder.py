"""Encode RGBA Pillow images into Windows .cur (multi-size 32/48) and animated .ani files."""
import struct
from pathlib import Path
from PIL import Image


def _img_to_dib(img: Image.Image) -> bytes:
    """Convert an RGBA image to a 32-bit BGRA ICO/CUR DIB (with 1-bit AND mask)."""
    w, h = img.size
    rgba = img.convert("RGBA")
    raw = rgba.tobytes("raw", "BGRA")
    # Flip vertically (bottom-up DIB)
    stride = w * 4
    xor_rows = b"".join(raw[y * stride:(y + 1) * stride] for y in range(h - 1, -1, -1))
    # 1-bit AND mask (all 0s since alpha channel handles transparency), padded to 4-byte boundary
    mask_row_bytes = ((w + 31) // 32) * 4
    and_mask = b"\x00" * (mask_row_bytes * h)
    # BITMAPINFOHEADER: biHeight is 2*h for XOR + AND masks
    bih = struct.pack(
        "<IIIHHIIIIII",
        40,          # biSize
        w,           # biWidth
        h * 2,       # biHeight (XOR + AND)
        1,           # biPlanes
        32,          # biBitCount
        0,           # biCompression (BI_RGB)
        len(xor_rows) + len(and_mask),
        0, 0, 0, 0,
    )
    return bih + xor_rows + and_mask


def save_cur(frames: list[tuple[Image.Image, tuple[int, int]]], out_path: Path) -> None:
    """Save multi-resolution (e.g. 32x32, 48x48) Windows .cur file.
    frames: list of (RGBA Image, (hotspot_x, hotspot_y))
    """
    count = len(frames)
    header = struct.pack("<HHH", 0, 2, count)  # type=2 for CUR
    entries = []
    dibs = []
    offset = 6 + 16 * count
    for img, (hx, hy) in frames:
        w, h = img.size
        dib = _img_to_dib(img)
        entries.append(
            struct.pack(
                "<BBBBHHII",
                w if w < 256 else 0,
                h if h < 256 else 0,
                0,
                0,
                hx,
                hy,
                len(dib),
                offset,
            )
        )
        dibs.append(dib)
        offset += len(dib)
    out_path.write_bytes(header + b"".join(entries) + b"".join(dibs))


def cur_bytes(frames: list[tuple[Image.Image, tuple[int, int]]]) -> bytes:
    """Return .cur binary payload in memory (used inside .ani RIFF frames)."""
    count = len(frames)
    header = struct.pack("<HHH", 0, 2, count)
    entries = []
    dibs = []
    offset = 6 + 16 * count
    for img, (hx, hy) in frames:
        w, h = img.size
        dib = _img_to_dib(img)
        entries.append(
            struct.pack(
                "<BBBBHHII",
                w if w < 256 else 0,
                h if h < 256 else 0,
                0,
                0,
                hx,
                hy,
                len(dib),
                offset,
            )
        )
        dibs.append(dib)
        offset += len(dib)
    return header + b"".join(entries) + b"".join(dibs)


def _riff_chunk(tag: bytes, payload: bytes) -> bytes:
    pad = b"\x00" if len(payload) % 2 == 1 else b""
    return tag + struct.pack("<I", len(payload)) + payload + pad


def save_ani(frame_list: list[list[tuple[Image.Image, tuple[int, int]]]], out_path: Path, jiffies: int = 4) -> None:
    """Save Windows .ani RIFF file. jiffies: 1/60s ticks per frame (4 = ~15fps smooth)."""
    n = len(frame_list)
    # anih: cbSize(36), nFrames, nSteps, iWidth, iHeight, iBitCount, nPlanes, iDispRate, bfAttributes(1=icon/cur)
    anih_data = struct.pack("<9I", 36, n, n, 0, 0, 0, 0, jiffies, 1)
    anih_chunk = _riff_chunk(b"anih", anih_data)
    icon_chunks = b"".join(_riff_chunk(b"icon", cur_bytes(frames)) for frames in frame_list)
    fram_list = _riff_chunk(b"LIST", b"fram" + icon_chunks)
    acon_body = b"ACON" + anih_chunk + fram_list
    out_path.write_bytes(_riff_chunk(b"RIFF", acon_body))
