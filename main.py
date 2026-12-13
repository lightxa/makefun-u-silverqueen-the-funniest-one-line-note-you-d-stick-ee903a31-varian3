"""Write one bathroom-mirror sticky note to /output/entry.txt.

The note leans on a detail only a bathroom mirror can offer: steam
wiped from one side, and the morning face that still looks foggy.
A small act of care opens it, a gentle tease turns it, and the last
word lands warm so the joke never tips into meanness.
"""

import os

NOTE = (
    "Wiped the steam off your side of the mirror. "
    "If it's still foggy, that's your morning face \u2014 coffee's on, gorgeous."
)


def main() -> None:
    """Write the single-line note, creating /output when needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
