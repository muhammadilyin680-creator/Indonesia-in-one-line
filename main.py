"""Indonesia in One Line — make.fun entry.

Writes a single line (<=280 chars) promoting Indonesia to
/output/entry.txt, as the bounty requires. No network, no secrets,
no files outside this repository.
"""

LINE = (
    "Wake up in Yogyakarta to the smell of clove smoke and rain on "
    "teak roofs, then watch the sun break over Borobudur before the "
    "crowds arrive \u2014 Indonesia doesn't ask you to visit, it dares "
    "you to stay."
)

if __name__ == "__main__":
    import os

    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")
