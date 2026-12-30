from pathlib import Path

ENTRY = "We heard you say “just a quick jog” and locked ourselves in before you could tie us to your shoelace again."

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
