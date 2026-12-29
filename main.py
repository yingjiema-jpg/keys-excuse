import os

SENTENCE = (
    "I only locked myself in because your spare key keeps bragging "
    "from the junk drawer, and frankly, someone had to teach you "
    "which of us you actually miss."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
