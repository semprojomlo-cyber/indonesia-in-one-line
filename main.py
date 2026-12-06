"""Indonesia in One Line entry for make.fun.

Running this program writes my one line promoting Indonesia
to the world into /output/entry.txt.
"""

import os

TEXT = "Indonesia is 17,508 islands of volcanoes, jungles and coral reefs stitched together by 700 languages, the world's best rendang, and strangers who become family over one glass of sweet tea."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
