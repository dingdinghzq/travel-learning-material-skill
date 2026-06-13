#!/usr/bin/env python
"""Assemble imagegen front pages and an optional appendix PDF into one A4 PDF."""

from __future__ import annotations

import argparse
import re
import tempfile
from pathlib import Path

from PIL import Image, ImageFilter
from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


W, H = A4


def natural_key(path: Path):
    parts = re.split(r"(\d+)", path.stem)
    return [int(p) if p.isdigit() else p.lower() for p in parts]


def collect_images(front_dir: Path):
    exts = {".png", ".jpg", ".jpeg", ".webp"}
    page_images = [p for p in front_dir.iterdir() if p.suffix.lower() in exts and p.stem.lower().startswith("page-")]
    images = page_images or [
        p
        for p in front_dir.iterdir()
        if p.suffix.lower() in exts and "contact" not in p.stem.lower()
    ]
    images = sorted(images, key=natural_key)
    if not images:
        raise SystemExit(f"No image files found in {front_dir}")
    return images


def prepare_jpeg(src: Path, tmp_dir: Path, index: int, width_px: int, quality: int) -> Path:
    im = Image.open(src).convert("RGB")
    ratio = im.height / im.width
    height_px = int(width_px * ratio)
    im = im.resize((width_px, height_px), Image.Resampling.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=85, threshold=3))
    out = tmp_dir / f"front-{index:02d}.jpg"
    im.save(out, quality=quality, subsampling=0, optimize=True)
    return out


def add_full_page_image(c: canvas.Canvas, image_path: Path):
    img = ImageReader(str(image_path))
    iw, ih = img.getSize()
    scale = max(W / iw, H / ih)
    nw, nh = iw * scale, ih * scale
    c.drawImage(img, (W - nw) / 2, (H - nh) / 2, nw, nh, mask="auto")
    c.showPage()


def build_front_pdf(images, out_pdf: Path, width_px: int, quality: int):
    with tempfile.TemporaryDirectory() as td:
        tmp_dir = Path(td)
        c = canvas.Canvas(str(out_pdf), pagesize=A4)
        for i, src in enumerate(images, 1):
            jpg = prepare_jpeg(src, tmp_dir, i, width_px, quality)
            add_full_page_image(c, jpg)
        c.save()


def merge_pdfs(front_pdf: Path, appendix_pdf: Path | None, out_pdf: Path):
    writer = PdfWriter()
    for page in PdfReader(str(front_pdf)).pages:
        writer.add_page(page)
    if appendix_pdf:
        for page in PdfReader(str(appendix_pdf)).pages:
            writer.add_page(page)
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with out_pdf.open("wb") as f:
        writer.write(f)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--front-dir", required=True, type=Path, help="Directory of sortable imagegen page images.")
    parser.add_argument("--appendix-pdf", type=Path, help="Optional appendix PDF to append after image pages.")
    parser.add_argument("--out", required=True, type=Path, help="Output PDF path.")
    parser.add_argument("--width-px", type=int, default=1800, help="JPEG page width before PDF embedding.")
    parser.add_argument("--quality", type=int, default=92, help="JPEG quality, 1-95.")
    args = parser.parse_args()

    images = collect_images(args.front_dir)
    if args.appendix_pdf and not args.appendix_pdf.exists():
        raise SystemExit(f"Appendix PDF not found: {args.appendix_pdf}")

    with tempfile.TemporaryDirectory() as td:
        front_pdf = Path(td) / "front.pdf"
        build_front_pdf(images, front_pdf, args.width_px, args.quality)
        merge_pdfs(front_pdf, args.appendix_pdf, args.out)

    print(args.out)


if __name__ == "__main__":
    main()
