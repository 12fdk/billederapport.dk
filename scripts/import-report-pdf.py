# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=11.3", "pypdfium2>=4.30"]
# ///
"""Render the demo PDF report into AVIF + WebP page previews and copy the PDF in.

The source PDF comes from `make demo-report` in the app repo. Output:
  assets/report/<slug>-page-<n>-<width>.{avif,webp}
  assets/report/<filename>.pdf

Usage: APP_REPORT_PDF=/path/to.pdf uv run --script scripts/import-report-pdf.py
"""

import os
import shutil
import sys
from pathlib import Path

import pypdfium2
from PIL import Image

SLUG = "rottespaerre-servicekontrol-sokrogvej-7"
PAGES = 3  # cover, service log with photos, the last points
# width -> (webp quality, avif quality)
WIDTHS = {500: (85, 60), 1200: (85, 65)}
DPI = 200

src = Path(os.environ.get("APP_REPORT_PDF", ""))
dst = Path(__file__).resolve().parent.parent / "assets" / "report"

if not src.is_file():
    sys.exit(f"error: source PDF not found: {src}\n       set APP_REPORT_PDF")

pdf = pypdfium2.PdfDocument(src)
if len(pdf) < PAGES:
    sys.exit(f"error: expected at least {PAGES} pages, got {len(pdf)}")

for n in range(PAGES):
    page = pdf[n].render(scale=DPI / 72).to_pil().convert("RGB")
    for width, (webp_q, avif_q) in WIDTHS.items():
        img = page.resize((width, round(page.height * width / page.width)), Image.LANCZOS)
        base = dst / f"{SLUG}-page-{n + 1}-{width}"
        img.save(base.with_suffix(".webp"), quality=webp_q, method=6)
        img.save(base.with_suffix(".avif"), quality=avif_q)
        print(f"  {base.name}.{{avif,webp}}  {img.width}x{img.height}")

shutil.copyfile(src, dst / src.name)
print(f"  {src.name}  {src.stat().st_size} bytes, {len(pdf)} pages")
