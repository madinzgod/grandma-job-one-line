import os

LINE = (
    "Grandma, I make phone buttons so clear you can pay bills "
    "without glasses, a prayer, or summoning a grandchild."
)

words = LINE.split()
assert 1 <= len(words) <= 25, len(words)
assert 1 <= len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
