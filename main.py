"""The Funniest One-Line Late Excuse.

Short and deadpan: the alarm did its job, a negotiation followed,
and the alarm lost.
"""

import os

LINE = "My alarm did go off. We negotiated. It lost."


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
