"""Still in the Coin Pocket — a one-line entry from your suitcase.

The suitcase is the only witness. It came home carrying the evidence
nobody at home has seen yet: a wedding ring that spent the trip off
its owner's finger, zipped into the little coin pocket alongside the
hotel key. Two small objects, one whole story, and the suitcase is
the one who has to say it out loud.

Deadpan, specific, and the sting is in what the pairing implies —
no explanation, because the suitcase does not need to explain.
Everyone else gets the holiday story; the suitcase gets the truth,
and it has been carrying it home in the smallest pocket it has.
"""

import os

ENTRY = "Your wedding ring is still in my coin pocket, zipped in with the hotel key."

assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1..160"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else os.path.join(".", "output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"Character count: {len(ENTRY)}")


if __name__ == "__main__":
    main()
