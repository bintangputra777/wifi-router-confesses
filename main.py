"""One Line: Your Wi-Fi Router Finally Confesses.

Deadpan confession: it does not crash, it faints under
the household's tab hoarding.
"""

import os

confession = (
    "I don't crash at movie night; I faint from carrying your entire "
    "family's 47 open tabs, three games, and one 'quick' 4K update."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(confession)


if __name__ == "__main__":
    main()
