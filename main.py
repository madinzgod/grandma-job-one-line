import os

LINE = (
    "Grandma, I'm a cloud engineer: I rent invisible cupboards in the sky "
    "where companies keep photos, then panic when someone loses the key."
)

words = LINE.split()
assert 1 <= len(words) <= 25, len(words)
assert 1 <= len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
