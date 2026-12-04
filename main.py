# make.fun one-liner entry: writes the entry text to /output/entry.txt.
# No network; deterministic.
# Gate: 1-1000 chars; this text is about 240 chars.
import os
TEXT = "Dorm Power Bowl: 2 eggs, 150g Greek yogurt, 40g oats, 1 slice bread, handful frozen veg. Scramble eggs 3 min, toast bread, stir oats into yogurt. Eat over the sink like a champion. 10 min, ~25g protein, zero washing-up beyond one pan."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
p = os.path.join(out, "entry.txt")
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
os.chmod(p, 0o644)
