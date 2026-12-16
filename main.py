"""The 2024 TODO Alibi, variant 3: one-line excuse entry."""

import os

ENTRY = (
    "I meant to fix my 2024 TODO, but 58 releases and three model "
    "upgrades later, support quotes it as policy, new agents inherit "
    "it as context, and deleting it now is a breaking change with "
    "mourners."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
