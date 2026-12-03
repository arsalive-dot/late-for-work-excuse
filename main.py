"""Late-for-work excuse entry.

Writes one line of text -- the funniest excuse for being late to work --
to /output/entry.txt. Stdlib only.
"""

import os

ENTRY = "Sorry I'm late \u2014 my cat pushed my laptop into the bath, then sat on the keyboard and emailed my resignation to everyone."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
