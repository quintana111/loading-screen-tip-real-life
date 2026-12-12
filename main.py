"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry."""

import os

TIP = "Sort your laundry into lights and darks, then leave both baskets unfolded until they become furniture."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# The tip is written exactly as-is: one line, one trailing newline.
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(TIP + "\n")
