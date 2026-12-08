"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Bloom a spoonful of white miso in the hot broth, then finish with cold "
    "sesame oil and a torn sheet of nori: the bowl turns silky, smoky, "
    "suddenly the $18 ramen across town."
)


def main() -> None:
    # Gate: entry must be UTF-8 text of 1 to 180 characters, not only
    # whitespace — validate before writing so a bad entry never ships.
    encoded = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= 180) or not ENTRY.strip():
        raise ValueError(
            f"entry must be 1-180 non-blank chars, got {len(ENTRY)}"
        )
    if encoded.decode("utf-8") != ENTRY:
        raise ValueError("entry is not valid UTF-8 text")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
