#!/usr/bin/env python3
"""The Friday Globe — entry program for make.fun news-image-20261204.

Copies the front-page image (entry.png, drawn in this session with Pillow)
to the grader's output directory. Standard library only, no network,
deterministic: the same bytes in, the same bytes out, on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"), os.path.join(OUT, "entry.png"))
print("copied entry.png to " + os.path.join(OUT, "entry.png"))
