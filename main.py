import os

LINE = (
    "Grandma, I train AI chatbots: I raise a robot parrot on the whole "
    "internet, then apologize when it repeats the rude bits."
)

words = LINE.split()
assert 1 <= len(words) <= 25, len(words)
assert 1 <= len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
