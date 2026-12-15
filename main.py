"""The Fridge Texts at 3AM.

Dry, slightly needy, observant appliance voice.
Gate: /output/entry.txt, UTF-8, 1-160 characters, not only whitespace.
Revised: four checks + unchanged leftovers carry the observant joke.
"""

import os

TEXT = (
    "We need to talk. It's 3am, you've checked me four times, and the "
    "leftovers are still leftovers. Eat the cheese, close me gently, sleep."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
