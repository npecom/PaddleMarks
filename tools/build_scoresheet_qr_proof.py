#!/usr/bin/env python3
"""Build the public PaddleMarks scoresheet from its preserved original PDF."""
from __future__ import annotations

import hashlib
from pathlib import Path

import fitz
import qrcode
from qrcode.constants import ERROR_CORRECT_H

ROOT = Path(__file__).resolve().parents[1]
SOURCE_PDF = ROOT / "downloads" / "backups" / "pickleball-scoresheet-original-2026-11-16.pdf"
SOURCE_SHA256 = "94846aac1adbe11d9d826f9ecd717f846d14adc2bc8679287ef391da5fb30e5d"
QR_PNG = ROOT / "assets" / "paddlemarks-landing-page-qr.png"
OUTPUT_PDF = ROOT / "downloads" / "pickleball-scoresheet.pdf"
TEMP_OUTPUT_PDF = ROOT / "downloads" / ".pickleball-scoresheet-build.tmp.pdf"
URL = "https://npecom.github.io/PaddleMarks/"

COPYRIGHT_AND_DISCLAIMER = (
    "Copyright © 2026 Perrigan Vale\n"
    "Published by PaddleMarks\n"
    "All rights reserved.\n"
    "DISCLAIMER\n"
    "This journal is intended for personal pickleball practice tracking and reflection."
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def create_qr() -> None:
    QR_PNG.parent.mkdir(parents=True, exist_ok=True)
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=20,
        border=5,
    )
    qr.add_data(URL)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(QR_PNG)


def build_pdf() -> None:
    if sha256(SOURCE_PDF) != SOURCE_SHA256:
        raise RuntimeError("Source scoresheet checksum differs from the inspected original.")

    source = fitz.open(SOURCE_PDF)
    if source.page_count != 1 or tuple(source[0].rect) != (0.0, 0.0, 612.0, 792.0):
        raise RuntimeError("Expected a one-page US Letter source scoresheet.")

    out = fitz.open()
    out.insert_pdf(source)
    page = out[0]

    # Replace only the legacy tagline; all fields, five game rows, notes lines,
    # and reflection content remain sourced from the preserved original unchanged.
    page.add_redact_annot(fitz.Rect(40, 572, 340, 601), fill=(1, 1, 1), cross_out=False)
    page.apply_redactions(images=0, graphics=0)

    result = page.insert_textbox(
        fitz.Rect(45, 622, 420, 680),
        COPYRIGHT_AND_DISCLAIMER,
        fontname="helv",
        fontsize=8.0,
        color=(0, 0, 0),
        lineheight=1.2,
    )
    if result < 0:
        raise RuntimeError("Copyright/disclaimer text did not fit its allocated area.")

    # 1.5-inch QR in the lower-right, including a five-module white quiet zone.
    page.insert_image(fitz.Rect(450, 630, 558, 738), filename=QR_PNG, keep_proportion=True)
    TEMP_OUTPUT_PDF.unlink(missing_ok=True)
    out.save(TEMP_OUTPUT_PDF, garbage=4, deflate=True)
    out.close()
    source.close()
    TEMP_OUTPUT_PDF.replace(OUTPUT_PDF)


if __name__ == "__main__":
    create_qr()
    build_pdf()
    print(f"Created {QR_PNG}")
    print(f"Created {OUTPUT_PDF}")
