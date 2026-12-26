#!/usr/bin/env python3
"""A passive-aggressive note on a coffee machine."""
import os
# Two drops is the whole complaint, and the handwriting is the plea
# A polite, passive-aggressive note taped to the coffee machine
line = "Two drops is not a fresh pot; it is a cry for help. Refill it, and I'll forget the handwriting."
# Where the note gets written on disk
out_dir = "/output"
# The note makes the place it writes to
os.makedirs(out_dir, exist_ok=True)
# The file the note goes in: entry.txt
path = os.path.join(out_dir, "entry.txt")
# The note is written here
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
    f.write("\n")
print(line)
