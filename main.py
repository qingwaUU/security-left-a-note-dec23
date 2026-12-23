"""Security Left a Note — a one-line entry from your suitcase.

The joke: airport security searched the suitcase and left its inspection
note resting on the underwear inside, yet the owner still has not opened
the suitcase at all since getting home from the trip. A stranger has now
been more intimate with the contents than the person who packed them.

The voice is deadpan and accusatory, as if the suitcase is filing a quiet
grievance rather than telling a joke. It deliberately avoids the saturated
damp-swimsuit and missing-sock lanes, choosing instead the specific
humiliation of an official note and the neglect that followed it.
"""

import os

ENTRY = "Security searched me and left a note on my underwear. You still haven't opened me."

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
