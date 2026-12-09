import os
import sys

# One Instant Noodle Pack, One Genius Upgrade — a single plain-text
# sentence (max 180 chars) naming the single best real-world upgrade.
ENTRY = "Simmer a parmesan rind in the broth for five minutes and the thin packet soup turns silky, salty, and deeply savoury."

assert len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, limit is 180"
assert ENTRY.count(".") == 1, "entry must be a single sentence"

output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
