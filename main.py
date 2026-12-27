"""The Printer Behind the Desk.

Writes the router's one-line excuse to /output/entry.txt.
"""

import os

ENTRY = (
    "I stopped at 99% after remembering the printer: it finished every "
    "job you gave it, and now it lives unplugged behind your desk."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
