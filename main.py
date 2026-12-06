import os

# Entry for make.fun: One Line, 2027.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "By the end of 2027, Bitcoin eats gold's lunch: every central bank that stocked up on gold in 2026 will be quietly stacking sats."
# 128 characters — inside the 1–200 character gate.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
