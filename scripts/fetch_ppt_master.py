#!/usr/bin/env python3
"""Restore heavy ppt-master assets (templates/, references/) kept out of git.

Run once after cloning if you need ppt-master templates or references:

    python3 scripts/fetch_ppt_master.py
    python3 scripts/fetch_ppt_master.py --check

Restored directories are added to .git/info/exclude so they are never committed.
"""
import argparse
import hashlib
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "sanjeevafk/agent-skills"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_excluded(paths):
    exclude = ROOT / ".git" / "info" / "exclude"
    if not exclude.parent.is_dir():
        return
    have = set(exclude.read_text().splitlines()) if exclude.exists() else set()
    add = [f"/{p}/" for p in paths if f"/{p}/" not in have]
    if add:
        with open(exclude, "a") as fh:
            fh.write("\n".join(add) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="verify directories exist; do not download")
    args = ap.parse_args()

    lock = json.loads((ROOT / "ppt-master-assets.lock").read_text())
    missing = [p for p in lock["paths"] if not (ROOT / p).is_dir()]
    if args.check:
        print(f"{len(missing)} of {len(lock['paths'])} ppt-master asset dirs missing")
        return 1 if missing else 0
    if not missing:
        ensure_excluded(lock["paths"])
        print("All ppt-master asset directories present.")
        return 0

    cache = ROOT / ".cache" / "media"
    cache.mkdir(parents=True, exist_ok=True)
    zpath = cache / lock["asset"]
    if not zpath.is_file() or sha256(zpath) != lock["sha256"]:
        url = f"https://github.com/{REPO}/releases/download/{lock['tag']}/{lock['asset']}"
        print(f"Downloading {url}")
        urllib.request.urlretrieve(url, zpath)
        if sha256(zpath) != lock["sha256"]:
            print(f"error: checksum mismatch for {lock['asset']}", file=sys.stderr)
            return 1

    with zipfile.ZipFile(zpath) as z:
        for member in z.namelist():
            target = (ROOT / member).resolve()
            if ROOT not in target.parents:
                print(f"error: unsafe path {member}", file=sys.stderr)
                return 1
        z.extractall(ROOT)

    ensure_excluded(lock["paths"])
    print("Restored and verified ppt-master assets.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
