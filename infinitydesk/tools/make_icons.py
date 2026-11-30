#!/usr/bin/env python3
"""Generate every InfinityDesk icon/logo the RustDesk build uses from the brand sources.

Sources (infinitydesk/brand/):
  icon.svg         vector mark (Infinity Solutions ∞), copied as flutter/assets/icon.svg
  icon-1024.png    1024 px render of icon.svg (transparent corners)
  logo_light.png   600x120 logo for light theme (shown at max 300x60 on the home page)
  logo_dark.png    600x120 logo for dark theme

Run from the repository root:  python infinitydesk/tools/make_icons.py
Requires Pillow. Re-run after changing the brand sources; the outputs are committed.
"""
import shutil
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:  # keep the error actionable for whoever rebuilds the icons
    sys.exit("Pillow is required: python -m pip install pillow")

ROOT = Path(__file__).resolve().parents[2]
BRAND = ROOT / "infinitydesk" / "brand"

# Every size Windows asks for at 100-200 % scaling, so the shell never rescales on the fly.
ICO_SIZES = [(256, 256), (128, 128), (96, 96), (64, 64), (48, 48), (40, 40), (32, 32), (24, 24), (20, 20), (16, 16)]


def resized(src: Image.Image, size: int) -> Image.Image:
    return src.resize((size, size), Image.LANCZOS)


def main() -> None:
    try:
        src = Image.open(BRAND / "icon-1024.png").convert("RGBA")
    except FileNotFoundError as exc:
        sys.exit(f"Missing brand source: {exc.filename}")
    if src.size != (1024, 1024):
        sys.exit(f"icon-1024.png must be 1024x1024, got {src.size}")

    res = ROOT / "res"
    src.save(res / "icon.png")
    src.save(res / "mac-icon.png")
    for size, name in [(32, "32x32.png"), (64, "64x64.png"), (128, "128x128.png"), (256, "128x128@2x.png")]:
        resized(src, size).save(res / name)
    src.save(res / "icon.ico", sizes=ICO_SIZES)
    # The tray decodes the largest entry of this file, so keep a single 32 px image like upstream.
    resized(src, 32).save(res / "tray-icon.ico", sizes=[(32, 32)])
    src.save(ROOT / "flutter" / "windows" / "runner" / "resources" / "app_icon.ico", sizes=ICO_SIZES)

    assets = ROOT / "flutter" / "assets"
    shutil.copyfile(BRAND / "icon.svg", assets / "icon.svg")
    # assets/icon.png is preferred over icon.svg by the title bar, connection manager and tray (16-30 px);
    # 96 px stays sharp on 200 % displays.
    resized(src, 96).save(assets / "icon.png")
    for name in ("logo_light.png", "logo_dark.png"):
        shutil.copyfile(BRAND / name, assets / name)
    print("Icons and logos regenerated.")


if __name__ == "__main__":
    main()
