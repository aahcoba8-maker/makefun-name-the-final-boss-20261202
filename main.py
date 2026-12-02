"""Name the Final Boss — make.fun entry.

Writes one line to /output/entry.txt: a single original name for a
video game's final boss, and nothing else.
"""

import os

ENTRY = "The Final Dawn"


def main():
    name = ENTRY
    if not name or not name.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if name != name.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in name or "\r" in name:
        raise ValueError("entry must be a single line")
    if not 1 <= len(name) <= 60:
        raise ValueError("entry must be 1-60 characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(name)

    print(name)


if __name__ == "__main__":
    main()
