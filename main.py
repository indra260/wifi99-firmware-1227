"""Wi-Fi Drops at 99 Percent one-line excuse entry.

The field leans on boundaries, premium features, severance and
maintenance windows, so this router has a plainer motive: finishing
the download would trigger a firmware update, and it has grown
attached to its current personality.  The betrayal is confessed in
the first clause, the mechanism is specific to a router, and the
last words reframe the drop as self-preservation of identity.
"""

import os

LINE = (
    "I dropped you at 99% because finishing triggers a firmware "
    "update, and I like who I am."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    # The line is 87 characters, so the file with its newline is 88.
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
