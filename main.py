import os

LINE = (
    "Grandma, I'm in cybersecurity: I guard the company's diary from "
    "burglars who knock politely, smile, and ask for the password."
)

words = LINE.split()
assert 1 <= len(words) <= 25, len(words)
assert 1 <= len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
