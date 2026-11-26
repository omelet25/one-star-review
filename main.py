"""One-star review of an everyday essential: toilet paper.

Writes a single line (<= 160 characters) to /output/entry.txt,
or to the path in ENTRY_OUTPUT when set.
"""

import os

REVIEW = (
    "One star. Sold as 'cloud-soft comfort,' yet it disintegrates on "
    "contact, leaving me to finish the job with nothing but my dignity "
    "and a damp handshake."
)


def main() -> None:
    line = REVIEW.strip()
    assert line, "review must not be blank"
    assert "\n" not in line, "review must be a single line"
    assert len(line) <= 160, f"review is {len(line)} chars, over the 160 limit"

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
