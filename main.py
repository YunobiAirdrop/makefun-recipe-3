"""Write the one-line recipe entry to /output/entry.txt."""

import os

# Revised after research: grams for all three ingredients (cabbage,
# butter, miso), three timed steps, dry-sear so no unnamed oil is
# implied, core-in wedges so they hold together, near-black checkpoint.
LINE = (
    "600g cabbage, 3cm core-in wedges: dry-sear untouched 5min/side "
    "till near-black, cover 6min to silk, glaze 60s in 40g foaming "
    "butter+25g miso\u2014toffee-umami char."
)

assert 1 <= len(LINE) <= 160, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
