#!/usr/bin/env python3
"""Install the unchanged experimental Decker site as an OPTIONAL separate Pages route."""
from __future__ import annotations

import hashlib
import io
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PARTS = [ROOT / f"snr-decker-{i:02d}.part" for i in range(1, 6)]
SIZES = [22000000, 22000000, 22000000, 22000000, 21515077]
SHA256 = "f19b33eada6cee0b6666cfb4325da4c38f02d438bdeed9f9897fe2657d4aaf26"
DEST = ROOT / "_site" / "decker-experimentos"
REQUIRED = {
    "snr-experiments-deck.html",
    "fig-evolution.html",
    "fig-tissot.html",
    "fig-checker.html",
    "evolution/index.json",
    "evolution/viewer-evo.js",
    "spheregrid/index.json",
    "spheregrid/viewer.js",
    "support/vendor/reveal/dist/reveal.js",
}

def build() -> None:
    if not all(p.is_file() for p in PARTS):
        missing = [p.name for p in PARTS if not p.is_file()]
        print("Decker not deployed. Upload all five original packages: " + ", ".join(missing))
        return
    data = bytearray()
    for p, size in zip(PARTS, SIZES):
        blob = p.read_bytes()
        if len(blob) != size:
            raise ValueError("Size mismatch: " + p.name)
        data.extend(blob)
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("Decker package SHA-256 mismatch")
    if DEST.exists():
        raise ValueError("Destination unexpectedly exists: " + str(DEST))
    DEST.mkdir(parents=True)
    seen = set()
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for member in archive.infolist():
            name = member.filename
            path = PurePosixPath(name)
            if (member.is_dir() or path.is_absolute() or not path.parts
                or ".." in path.parts or "\\" in name or name in seen
                or stat.S_ISLNK(member.external_attr >> 16)):
                raise ValueError("Invalid Decker archive entry: " + name)
            if member.file_size > 15_000_000:
                raise ValueError("Unexpectedly large site file: " + name)
            seen.add(name)
            dest = DEST.joinpath(*path.parts)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(archive.read(member))
    missing = REQUIRED - seen
    if missing:
        raise ValueError("Incomplete Decker: " + ",".join(sorted(missing)))
    (DEST / "index.html").write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta http-equiv="refresh" content="0;url=snr-experiments-deck.html">'
        '<title>SNR experiments</title></head><body>'
        '<a href="snr-experiments-deck.html">Open the Decker presentation</a>'
        '</body></html>', encoding="utf-8")
    print(f"Decker published to /decker-experimentos/ with {len(seen)} original files")

if __name__ == "__main__":
    try:
        build()
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print("Decker build failed:", exc, file=sys.stderr)
        sys.exit(1)
