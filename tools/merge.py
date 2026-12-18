"""Merge NLog into the SubCentral plugin assembly with ILMerge.

The plugin is built as SubCentral.dll in SubCentral\\bin\\Release. MediaPortal
1.39 resolves its own NLog 1.x for plugins, so NLog 3.1.0 is merged into the
plugin assembly with /internalize. The output keeps the assembly name
SubCentral (ILMerge derives the assembly name from the output file name, so the
output file must be called SubCentral.dll).

Usage: python tools/merge.py [--ilmerge <path to ILMerge.exe>]
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UNMERGED = os.path.join(ROOT, "SubCentral", "bin", "Release", "SubCentral.dll")
NLOG = os.path.join(ROOT, "packages", "NLog.3.1.0.0", "lib", "net40", "NLog.dll")
BUILD_DIR = os.path.join(ROOT, "build")
TARGET = os.path.join(BUILD_DIR, "SubCentral.dll")

LIB_DIRS = [
    os.path.join(ROOT, "External", "MediaPortal 1.39"),
    os.path.join(ROOT, "External", "Moving Pictures v1.3.1"),
    os.path.join(ROOT, "External", "MP-TVSeries v3.3.1"),
    os.path.join(ROOT, "External", "MyFilms v5.0.1"),
    os.path.join(ROOT, "packages", "MediaInfo.Wrapper.21.9.3", "lib", "net40"),
    os.path.join(ROOT, "packages", "SubtitleDownloader.3.1.3", "lib", "net40"),
    os.path.join(ROOT, "packages", "System.ValueTuple.4.5.0", "lib", "portable-net40+sl4+win8+wp8"),
]


def find_ilmerge(explicit: str | None) -> str:
    candidates = [explicit, os.environ.get("ILMERGE")]
    for base in (r"C:\OpenCode", os.path.join(ROOT, "..")):
        if os.path.isdir(base):
            candidates.extend(glob.glob(os.path.join(base, "**", "ILMerge.exe"), recursive=False))
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    raise SystemExit("ILMerge.exe not found; pass --ilmerge <path>")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ilmerge")
    args = parser.parse_args()
    ilmerge = find_ilmerge(args.ilmerge)
    if not os.path.isfile(UNMERGED):
        raise SystemExit("missing %s; build the Release configuration first" % UNMERGED)
    if not os.path.isfile(NLOG):
        raise SystemExit("missing %s" % NLOG)

    with tempfile.TemporaryDirectory(prefix="subcentral-merge-") as work:
        primary = os.path.join(work, "SubCentral_UNMERGED.dll")
        shutil.copy2(UNMERGED, primary)
        shutil.copy2(NLOG, os.path.join(work, "NLog.dll"))
        for d in LIB_DIRS:
            if not os.path.isdir(d):
                continue
            for f in glob.glob(os.path.join(d, "*.dll")):
                tgt = os.path.join(work, os.path.basename(f))
                if not os.path.exists(tgt):
                    shutil.copy2(f, tgt)
        out = os.path.join(work, "SubCentral.dll")
        cmd = [ilmerge, "/internalize", "/targetplatform:v4", "/lib:" + work,
               "/out:" + out, primary, os.path.join(work, "NLog.dll")]
        p = subprocess.run(cmd, capture_output=True, text=True, cwd=work)
        if p.returncode != 0 or not os.path.isfile(out):
            sys.stderr.write(p.stdout + "\n" + p.stderr + "\n")
            raise SystemExit("ILMerge failed")
        os.makedirs(BUILD_DIR, exist_ok=True)
        shutil.copy2(out, TARGET)
        shutil.copy2(out, UNMERGED)
    data = open(TARGET, "rb").read()
    print("merged %d bytes -> %s" % (len(data), TARGET))
    print("SHA256", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
