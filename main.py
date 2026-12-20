"""Not Recognized: The classic umbrella failure is reframed as a
deliberate disguise: flipping inside out becomes loyalty, not weather
damage. This script validates the entry length, writes it to
/output/entry.txt, reads it back, and prints it.
"""

import os

ENTRY = "I flipped inside out at the bus stop because your ex was coming and I figured you'd rather not be recognized."


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"Entry must be 1-280 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("Written entry does not match ENTRY")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
