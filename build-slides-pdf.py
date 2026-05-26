#!/usr/bin/env python3
"""
Build a professional multi-page PDF from captured slide PNGs.
Process: convert PNG → high-quality JPEG → embed in PDF page.
This reduces file size ~10x vs embedding raw PNGs.
"""

import json
import os
import sys
import tempfile
from pathlib import Path
from fpdf import FPDF
from PIL import Image

SRC_DIR = Path(__file__).resolve().parent / '.slide-captures'
OUTPUT = Path(__file__).resolve().parent / 'devops-vs-devsecops-slides.pdf'

# 16:9 landscape format
# 1920px @ 180 DPI = 270.9mm wide × 152.4mm tall
MM_W = 270.9
MM_H = 152.4


def main():
    meta_path = SRC_DIR / '_meta.json'
    if not meta_path.exists():
        print(f"ERROR: Run capture-slides.mjs first — no captures at {SRC_DIR}")
        sys.exit(1)

    meta = json.loads(meta_path.read_text())
    total = meta['total']

    pngs = sorted(SRC_DIR.glob('*.png'))
    if not pngs:
        print("ERROR: No PNG files found.")
        sys.exit(1)

    print(f"Building PDF from {len(pngs)} slides")

    pdf = FPDF(orientation='L', unit='mm', format=(MM_W, MM_H))
    pdf.set_auto_page_break(False)

    tmpdir = Path(tempfile.mkdtemp(prefix='slide_jpg_'))

    for i, p in enumerate(pngs):
        jpg_path = tmpdir / f'{p.stem}.jpg'
        # Convert PNG → high-quality JPEG (Pillow)
        img = Image.open(p).convert('RGB')
        # Ensure even dimensions (JPEG requirement for some codecs)
        w, h = img.size
        img = img.crop((0, 0, w - w % 2, h - h % 2))
        img.save(jpg_path, format='JPEG', quality=88, optimize=True, progressive=True)
        img.close()

        pdf.add_page()
        pdf.image(str(jpg_path), x=0, y=0, w=MM_W, h=MM_H)
        print(f"  [{i+1}/{len(pngs)}] {p.name} → {jpg_path.name}")

    pdf.output(str(OUTPUT))

    # Cleanup temp files
    for f in tmpdir.glob('*'):
        f.unlink()
    tmpdir.rmdir()

    size_mb = os.path.getsize(OUTPUT) / (1024 * 1024)
    print(f"\n✓ {total} pages · {size_mb:.1f} MB")
    print(f"  → {OUTPUT}")


if __name__ == '__main__':
    main()
