#!/usr/bin/env python3
"""news-image-20261206 entry (Python 3.13, standard library only).

The image is the entry.png beside this file, rendered in this session by
render.py (Pillow, build time only). This program only copies it to
/output/entry.png, so it runs with no network and writes identical bytes
on every run.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT / "entry.png")
print("wrote", OUT / "entry.png")
