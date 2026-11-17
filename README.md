# PaddleMarks

Minimal landing page for the PaddleMarks Pickleball Progress Tracker journal and its free printable companion scoresheet.

## Current status

- Free printable scoresheet: [downloads/pickleball-scoresheet.pdf](downloads/pickleball-scoresheet.pdf) (available; US Letter PDF).
- The public scoresheet has five game-scoring rows, Notes, optional skill reflection, the approved copyright/disclaimer, and a lower-right QR code.
- QR destination: `https://npecom.github.io/PaddleMarks/`
- Amazon/KDP journal listing: **not yet verified or linked**. The landing page labels it as coming soon; do not publish an invented purchase URL.
- No email signup required for the free download.

## Reproducible scoresheet build

- Preserved original source PDF: `downloads/backups/pickleball-scoresheet-original-2026-11-16.pdf`
- Public output PDF: `downloads/pickleball-scoresheet.pdf`
- Builder: `tools/build_scoresheet_qr_proof.py`
- QR asset: `assets/paddlemarks-landing-page-qr.png`

Run the builder from the repository root:

    python tools/build_scoresheet_qr_proof.py

The builder verifies the preserved original PDF checksum, retains the five-game layout and writing areas, replaces only the former bottom tagline with the approved copyright/disclaimer text, and creates the high-resolution black-and-white QR with a five-module quiet zone. Validate the rebuilt PDF by rendering it at 300 DPI and decoding the QR before publishing a future revision.

## Three-arrow method

↑ Improved · → Steady · ↓ Needs practice. Track only chosen skills; this is a record, not an assignment.

## Files

- `index.html` — landing page with live PDF link and pending Amazon status.
- `downloads/pickleball-scoresheet.pdf` — public US Letter printable scoresheet.
- `downloads/backups/` — preserved historical scoresheet source files.
- `tools/build_scoresheet_qr_proof.py` — reproducible scoresheet builder.
- `assets/paddlemarks-landing-page-qr.png` — reusable landing-page QR asset.

## Publishing safeguards

Do not publish the full journal interior in this repository. Do not add an Amazon URL until the KDP listing is live and verified. Before publishing a revised scoresheet, preserve the prior public PDF and verify its print layout and QR decode.
