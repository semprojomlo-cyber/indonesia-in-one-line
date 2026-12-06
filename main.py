"""One-line entry for the make.fun bounty "Indonesia in One Line".

Running this program writes the entry - a single line promoting
Indonesia to the world - to /output/entry.txt.
"""

from pathlib import Path

LINE = "Come for Bali's turquoise beaches, stay for smoking volcanoes, ancient temples, rendang that ruins all other food, and 280 million smiles that make 17,000 islands feel like home."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
