import os

LINE = (
    "Grandma, I'm a data analyst: I read a million shopping receipts to "
    "prove you'll buy milk on Fridays, then act surprised."
)

words = LINE.split()
assert 1 <= len(words) <= 25, len(words)
assert 1 <= len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
