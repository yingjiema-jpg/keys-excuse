from pathlib import Path

ENTRY = "Sorry we kept quiet, but last time we rode in that pocket we got gum stuck in our teeth."


def main(output_dir=Path("/output")):
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
