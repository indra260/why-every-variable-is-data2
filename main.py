"""Write the one-line entry for the data2 renaming bounty."""

import os

ENTRY = (
    "I renamed every variable to data2 because data was already taken "
    "by the first variable, which I have also renamed to data2."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main():
    # Gate self-check: one non-blank UTF-8 line of 1-200 characters,
    # written with no trailing newline so every run is byte-identical.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
