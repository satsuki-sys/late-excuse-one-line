import os

# Revised from the keys-in-pocket draft: a courtesy standoff is more
# specific, more visual, and lands drier than a familiar lost-keys story.
LINE = (
    "Sorry, the bus stopped for a duck, the duck stopped for the bus, "
    "and eleven minutes of courtesy later, here I am."
)

assert "\n" not in LINE
assert 1 <= len(LINE) <= 120

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
