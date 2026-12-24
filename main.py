"""Day Six — a one-line entry from your suitcase.

One scene only: the suitcase has sat zipped shut by the door for six days
since the trip, and today the owner came home carrying a brand-new
toothbrush. That small purchase says everything — rather than open the
suitcase and take out the toothbrush already inside, the owner simply
replaced it. The abandonment is now official, and permanent.

The day count makes the neglect concrete, the toothbrush is the single
specific detail, and the reversal lands in the final words. Deadpan,
quietly hurt, no explanation.
"""

import os

ENTRY = "Day six, still zipped shut, and you just came home with a new toothbrush."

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
