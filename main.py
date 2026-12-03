import os

TEXT = "He dangles one bare ankle off the bed every night, then acts betrayed when I hunt it at 3 a.m."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
