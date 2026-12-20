"""One Packet, One Genius Upgrade — a single-sentence make.fun entry.

The upgrade: Japanese mayo whisked with an egg yolk, tempered with hot
broth so it never scrambles, then stirred back in. It is the cheapest
restaurant trick I know for instant noodles — the yolk and mayo emulsify
into the soup and turn thin, salty water into a silky, golden,
tonkotsu-style broth that actually coats every noodle.
"""

import os

LINE = (
    "Whisk a spoonful of Japanese mayo with an egg yolk, temper it with "
    "the steaming broth, and stir it back into a silky, golden, "
    "tonkotsu-rich soup clinging to every noodle."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"entry must be 1-180 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
