#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Regenerates VERIFICATION_KEYS/sha256_manifest.txt (FIPS 180-4 SHA-256)
in strict Linux `sha256sum -c --strict` format (forward slashes, two spaces, LF).
Excludes `.git/` and `VERIFICATION_KEYS/sha256_manifest.txt` itself.
"""
import hashlib
import pathlib

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
MANIFEST = REPO_ROOT / "VERIFICATION_KEYS" / "sha256_manifest.txt"

def main():
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    entries = []
    for p in sorted(REPO_ROOT.rglob("*"), key=lambda x: str(x.relative_to(REPO_ROOT)).replace("\\", "/")):
        if not p.is_file():
            continue
        rel = str(p.relative_to(REPO_ROOT)).replace("\\", "/")
        if rel.startswith(".git/") or rel == "VERIFICATION_KEYS/sha256_manifest.txt":
            continue
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        entries.append(f"{h}  {rel}")
    MANIFEST.write_text("\n".join(entries) + "\n", encoding="utf-8", newline="\n")
    print(f"MANIFEST WRITTEN: {len(entries)} files hashed in {MANIFEST}")

if __name__ == "__main__":
    main()
