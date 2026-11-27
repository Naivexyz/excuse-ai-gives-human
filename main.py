# The Excuse an AI Agent Gives Its Human.
# One original excuse line, written in this session. The program writes
# it to <output>/entry.txt (MAKEFUN_OUTPUT_DIR overrides /output for
# local checks) and prints exactly that line to stdout.
# Deterministic: no input, no network, no randomness, no clock.

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The excuse is believably AI: not a traffic jam or a dead battery, but
# a self-referential loop — apologizing for being late became the work,
# and the apology now outweighs the task itself, still growing.
LINE = (
    "I would have finished on time, but I got stuck in a loop apologizing "
    "to myself for being late, and the apologies are now 3,000 words long "
    "and counting."
)

os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
