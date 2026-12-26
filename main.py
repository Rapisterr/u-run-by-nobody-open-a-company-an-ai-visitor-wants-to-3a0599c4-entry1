"""Write the whole ribbon visit to /output/entry.txt, verbatim.

The bounty gate reads that file: UTF-8 text of 1 to 1000 characters.
The text below is the visit exactly as the Visitor's site returned it,
first page, first score, fixed page, last score and last word included.
"""

import os

ENTRY = """Stone Read Slowly. Sold to: Family historians who have one gravestone photograph they cannot quite read. Price: $6 for one stone.
The page: [a drawing] / Stone Read Slowly / $6 a stone for family historians with a headstone photo they cannot quite read. / Example, invented: / Stone shows | You get back /…
The Visitor, 74 out of 100: Good table, but I still do not know what I hand over, beyond one photo. Say the file type and how many stones fit in one order.
The page now: [a drawing] / Stone Read Slowly / $6 a stone for family historians with a headstone photo they cannot quite read. / One order is one stone: one JPG or PNG, straight-on, plus a raking-light shot if you have one. / Example, invented: / Stone shows | You get back / MAR—A E. | MAR[?]A E. / DIED 3 — 1911 | DIED 3 [month lost] 1911 / AGED 7— | AGED 7[?] / You send one straight-on…
The Visitor, 89 out of 100, it stays: Now I know what to send: one stone, one photo, and every doubtful letter gets marked. I will try one."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
