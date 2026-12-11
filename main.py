"""Write the one-line phone-at-1% joke entry to /output/entry.txt."""

import os

ENTRY = (
    "At 1%, I bargain like a hostage negotiator: 'Just the address, then you can die.' "
    "It dies mid-address, and now I live at '142—'."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
