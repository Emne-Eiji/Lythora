#!/usr/bin/env python3
"""Generate Lythora application icons from an original vector-style mark.

The mark is an original "play L" glyph drawn here with Pillow: a rounded
square tile, a burnt-orange field, and a cream L formed from a play
triangle with a base bar. Nothing is copied from Glint or any other
project. Output is a set of PNG/ICO/ICNS files in src-tauri/icons/.

Usage:
    python scripts/generate-icons.py

Requires Pillow (Python 3). The script is a build helper only; the
generated icon files are committed so builds do not depend on it.
"""

from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ICON_DIR = ROOT / "src-tauri" / "icons"

BG = (176, 84, 30, 255)  # burnt orange
FG = (247, 246, 243, 255)  # warm cream


def draw_mark(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    radius = int(size * 0.22)
    inset = int(size * 0.06)
    draw.rounded_rectangle(
        [inset, inset, size - inset - 1, size - inset - 1],
        radius=radius,
        fill=BG,
    )
    # L formed by a play triangle above a base bar, cream on orange.
    ux = int(size * 0.36)
    uy = int(size * 0.32)
    vx = int(size * 0.66)
    vy = int(size * 0.50)
    wz = int(size * 0.36)
    wz2 = int(size * 0.68)
    draw.polygon([(ux, uy), (vx, vy), (ux, wz2)], fill=FG)
    bar_y0 = int(size * 0.72)
    bar_y1 = int(size * 0.80)
    draw.rounded_rectangle(
        [ux, bar_y0, wz, bar_y1],
        radius=int(size * 0.04),
        fill=FG,
    )
    return img


def main() -> None:
    ICON_DIR.mkdir(parents=True, exist_ok=True)
    draw_mark(1024).save(ICON_DIR / "icon.png")
    draw_mark(32).save(ICON_DIR / "32x32.png")
    draw_mark(128).save(ICON_DIR / "128x128.png")
    draw_mark(256).save(ICON_DIR / "128x128@2x.png")
    draw_mark(512).save(ICON_DIR / "icon-512.png")
    # ICO with multiple resolutions embedded.
    sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    draw_mark(256).save(
        ICON_DIR / "icon.ico",
        sizes=sizes,
    )
    # ICNS: Pillow writes ICNS from a set of PNG sizes via the
    # multi-image API when given a list of (size, image) pairs.
    icns = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    icns.save(
        ICON_DIR / "icon.icns",
        format="ICNS",
        append_images=[draw_mark(s) for s in (16, 32, 48, 64, 128, 256, 512, 1024)],
        sizes=[(s, s) for s in (16, 32, 48, 64, 128, 256, 512, 1024)],
    )
    print(f"Wrote icons to {ICON_DIR}")


if __name__ == "__main__":
    main()