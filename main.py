"""Entry writer for the 2024 TODO alibi competition."""

from pathlib import Path


OPENING = "I meant to fix my 2024 TODO, but 58 releases and"
MIDDLE = "three model upgrades later, support quotes it as policy,"
TURN = "new agents inherit it as context, and deleting it now"
ENDING = "is a breaking change with mourners."


def assemble_entry():
    """Join the sentence fragments into one single line."""
    fragments = [
        OPENING,
        MIDDLE,
        TURN,
        ENDING,
    ]
    return " ".join(fragments)


def main():
    """Write the assembled entry to the output file."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_text = assemble_entry()
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry_text, encoding="utf-8")


if __name__ == "__main__":
    main()
