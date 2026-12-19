import os

LINE = (
    "Grandma, I make apps so simple you can pay, call, and show off "
    "photos yourself — no glasses, no grandchild on speed dial."
)

words = LINE.split()
assert 1 <= len(words) <= 25, len(words)
assert 1 <= len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
