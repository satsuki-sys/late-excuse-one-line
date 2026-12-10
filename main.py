import os

# Revised from the keys-in-pocket draft: a courtesy standoff is more
# specific, more visual, and lands drier than a familiar lost-keys story.
LINE = (
    "Sorry, the bus stopped for a duck, the duck stopped for the bus, "
    "and eleven minutes of courtesy later, here I am."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    assert "\n" not in line
    assert 1 <= len(line) <= 120
    return line


os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(validate(LINE) + "\n")
