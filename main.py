from pathlib import Path


ENTRY = "I saw you back into the CEO's Porsche at 8:59 and figured you'd rather have a late employee than a witness."


if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
