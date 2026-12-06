"""Indonesia in One Line entry for make.fun.

Running this program writes my one line promoting Indonesia
to the world into /output/entry.txt.
"""

import os

TEXT = "Come to Indonesia, where 17,508 islands serve volcano sunrises, jungle temples and coral seas in 700 languages — and every stranger feeds you rendang until you're family."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
