import os

LINE = (
    "Grandma, I train AI: I feed a metal parrot the whole library, "
    "then spend all day stopping it swearing at customers."
)

words = LINE.split()
assert 1 <= len(words) <= 25, len(words)
assert 1 <= len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
