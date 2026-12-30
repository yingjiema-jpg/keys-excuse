import os

SENTENCE = (
    "You said “keys, wallet, phone” and left without us, "
    "so we figured you were just taking attendance."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
