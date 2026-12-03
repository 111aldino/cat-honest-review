path = "/output/entry.txt"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

assert text.strip() != "", "whitespace only"
assert 1 <= len(text) <= 120, f"length {len(text)} out of range"
assert "\n" not in text.strip(), "must be one line"

print(f"PASS {len(text)} chars")
print(text)
