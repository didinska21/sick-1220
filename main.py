"""Sick-day excuse entry: the cough that learned office speak.

The joke needs the exact wording, so the line lives in one constant and
the program's only job is to land it, byte for byte, where the gate reads.
"""

import os

COUGH_THREAD = (
    "Can't come in today: my voice is gone, but my cough has learned "
    "to say 'per my last email,' and it's already started a thread."
)


def deliver() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(COUGH_THREAD)


if __name__ == "__main__":
    deliver()
