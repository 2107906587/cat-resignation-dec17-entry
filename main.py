"""A house cat submits a formal resignation letter.

The entry is deliberately written in the cool, procedural register
of an office memo rather than as a pet complaint. A tiny delay to
breakfast and a change in seating are treated as contractual issues.
The humour comes from that mismatch: the cat is not pleading for
attention, it is serving notice until Friday and leaving the memo
on the counter. The chair, mentioned last, is the final demotion.
"""

import os


# The complete one-line entry. Keeping it as a named constant makes
# the submitted text easy to inspect and verify without running code.
ENTRY = (
    "Dear Management, effective Friday I resign: breakfast slipped "
    "from 6:00 to 6:14, chin scratches were rationed, and the new "
    "dog now has my chair."
)


def main() -> None:
    """Write the resignation line to the output file and print it."""
    output_path = "/output/entry.txt"
    # The output directory may not exist in a fresh environment.
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as output_file:
        output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
