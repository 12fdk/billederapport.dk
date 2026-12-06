#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=11.3"]
# ///
"""
Pull the framed screenshots from the sibling app repo and re-encode them as
AVIF + WebP at the sizes the site needs.

Source: $APP_FRAMED_DIR/<device>/<flow>/<file>.png, produced by
`make screenshots` and `make screenshots-trades` in app.billederapport.dk.

Output in assets/screenshots/:
  <slug>-<w>.{avif,webp}            iPhone (front-page carousel, hero)
  <slug>-tablet-<w>.{avif,webp}     iPad
  <slug>-desktop-<w>.{avif,webp}    desktop
  trade-<key>-<w>.{avif,webp}       iPhone hero on the trade subpages

Replaces the old import-screenshots.sh (ImageMagick + cwebp): Pillow ≥ 11.3
writes both formats, so this runs the same on the Mac and on the spark.

Usage:
  scripts/import-screenshots.py [path/to/output-framed]
"""

import os
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DST = ROOT / "assets" / "screenshots"
DEFAULT_SRC = ROOT.parent / "app.billederapport.dk" / "sites/app/tests/screenshots/output-framed"

# slug, path under each device dir, iPhone / iPad / desktop width (None = skip)
ENTRIES = [
    ("hero-overview", "overview-populated/01-overview-with-data.png", 720, None, None),
    ("reports-list", "reports-list/01-reports-list-default.png", 500, 1200, 1800),
    ("report-create", "report-create/01-new-report-form.png", 500, 1200, 1800),
    ("report-fill-status", "report-fill/02-status-pill-selected.png", 500, 1200, 1800),
    ("report-fill-photo", "report-fill/04-photo-uploaded.png", 500, 1200, 1800),
    ("report-send", "report-finished/03-send-confirm-dialog.png", 500, 1200, 1800),
    ("customer-detail", "customer-private/04-customer-detail.png", 500, 1200, 1800),
    ("settings-templates", "settings/05-settings-templates-standard.png", 500, 1200, 1800),
    ("settings-company", "settings/02-settings-company.png", 500, 1200, 1800),
]

# Trade showcase: every PNG in iphone-16-pro/trades/ (NN-<key>.png).
TRADE_WIDTHS = (360, 720)

DEVICES = {"mobile": "iphone-16-pro", "tablet": "ipad-pro", "desktop": "desktop"}

# Mobile shots display small; the larger tablet/desktop variants get more
# quality so they stay sharp on retina.
QUALITY = {"mobile": (82, 60), "large": (85, 65)}  # (webp, avif)


def encode(src: Path, base: str, width: int, large: bool) -> None:
    webp_q, avif_q = QUALITY["large" if large else "mobile"]
    with Image.open(src) as im:
        im = im.convert("RGBA")
        height = round(im.height * width / im.width)
        im = im.resize((width, height), Image.LANCZOS)
        im.save(DST / f"{base}.webp", "WEBP", quality=webp_q, method=6)
        im.save(DST / f"{base}.avif", "AVIF", quality=avif_q, speed=4)
    print(f"    {base + '.{avif,webp}':<44} {width}×{height}")


def main() -> int:
    src = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("APP_FRAMED_DIR", DEFAULT_SRC))
    if not src.is_dir():
        print(f"error: source dir not found: {src}\n       run 'make screenshots' in app.billederapport.dk first", file=sys.stderr)
        return 1
    DST.mkdir(parents=True, exist_ok=True)

    written = skipped = 0
    for slug, rel, *widths in ENTRIES:
        print(f"[{slug}]")
        for kind, width in zip(DEVICES, widths):
            if width is None:
                continue
            path = src / DEVICES[kind] / rel
            if not path.is_file():
                print(f"    SKIP {kind} (missing: {path.relative_to(src)})", file=sys.stderr)
                skipped += 1
                continue
            base = slug if kind == "mobile" else f"{slug}-{kind}"
            encode(path, f"{base}-{width}", width, large=kind != "mobile")
            written += 1

    trades = sorted((src / "iphone-16-pro" / "trades").glob("*.png"))
    if trades:
        print("[trades]")
    for path in trades:
        key = path.stem.split("-", 1)[1]  # 03-tag → tag
        for width in TRADE_WIDTHS:
            encode(path, f"trade-{key}-{width}", width, large=False)
            written += 1

    print(f"\nWrote {written * 2} files ({written} variants × 2 formats) to {DST.relative_to(ROOT)}/")
    if skipped:
        print(f"Skipped {skipped} variant(s), see SKIP lines above.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
