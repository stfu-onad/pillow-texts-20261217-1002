import os

ENTRY = "Midnight check-in: one earbud in, one sock off, and me folded like a taco. This isn't rest, it's improv."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
