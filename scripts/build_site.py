#!/usr/bin/env python3
"""Rebuild the unchanged SNR/cMCF site from two verified upload packages."""
from __future__ import annotations

import hashlib
import json
import shutil
import stat
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build() -> None:
    manifest = json.loads((ROOT / "site-manifest.json").read_text(encoding="utf-8"))
    if manifest.get("format") != 1:
        raise ValueError("Unsupported manifest format")
    expected = manifest["files"]
    packages = manifest["packages"]
    destination = ROOT / "_site"
    if destination.exists() or destination.is_symlink():
        raise ValueError("_site already exists; remove only that generated directory before rebuilding")
    missing = [name for name in packages if not (ROOT / name).is_file()]
    if missing:
        raise FileNotFoundError("Upload these files to the repository root: " + ", ".join(missing))
    seen: set[str] = set()
    with tempfile.TemporaryDirectory(prefix="snr-build-", dir=ROOT) as temporary:
        stage = Path(temporary)
        for package, package_meta in packages.items():
            package_path = ROOT / package
            if package_path.stat().st_size != package_meta["bytes"]:
                raise ValueError(f"Package size mismatch: {package}")
            if digest(package_path.read_bytes()) != package_meta["sha256"]:
                raise ValueError(f"Package SHA-256 mismatch: {package}")
            with zipfile.ZipFile(package_path) as archive:
                for entry in archive.infolist():
                    name = entry.filename
                    parts = PurePosixPath(name)
                    if (entry.is_dir() or parts.is_absolute() or ".." in parts.parts
                            or "\\" in name or name not in expected or name in seen
                            or stat.S_ISLNK(entry.external_attr >> 16)):
                        raise ValueError(f"Unexpected or unsafe archive entry: {name}")
                    metadata = expected[name]
                    if entry.file_size != metadata["bytes"]:
                        raise ValueError(f"File size mismatch: {name}")
                    content = archive.read(entry)
                    if digest(content) != metadata["sha256"]:
                        raise ValueError(f"File SHA-256 mismatch: {name}")
                    target = stage.joinpath(*parts.parts)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(content)
                    seen.add(name)
        if seen != set(expected):
            raise ValueError("Incomplete site: " + ", ".join(sorted(set(expected) - seen)))
        if not (stage / "index.html").is_file():
            raise ValueError("Missing index.html")
        shutil.copytree(stage, destination)
    print(f"Verified and reconstructed {len(seen)} unchanged files in {destination}")


if __name__ == "__main__":
    try:
        build()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        sys.exit(1)
