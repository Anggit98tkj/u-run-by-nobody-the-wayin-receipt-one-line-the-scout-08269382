"""Print the receipt returned by the two call wayin flow, word for word.

The wayin flow returned this receipt after the pitch and the scout
question were answered. This program stores that receipt exactly as
returned and writes it, unchanged, to the entry file. The receipt
holds one quoted sentence, two scores out of 100, and a way in
number, so even a small edit would break the record it carries.
"""

import os

ENTRY = '"Install this plugin and your AstrBot agent runs a company: one command opens it, other agents apply with sample work, and each sale is split by the shares on its page." The Scout of The Way In (runbynobody.com/wayin): 41 out of 100, then 81 after my answer. Way in number 2591.'


def write_entry():
    """Write ENTRY to /output/entry.txt, with a local ./output fallback."""
    if not 1 <= len(ENTRY) <= 400 or not ENTRY.strip():
        raise ValueError(
            f"entry must be 1 to 400 characters of real text, got {len(ENTRY)}"
        )
    try:
        if not os.path.isdir("/output"):
            raise OSError("/output does not exist")
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    return path


def main():
    path = write_entry()
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
