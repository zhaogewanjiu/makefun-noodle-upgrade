"""One Packet, One Genius Upgrade (make.fun entry, Python standard library only).

Writes exactly one sentence to /output/entry.txt and prints that same line.
Final after helper-team review: the single upgrade is emulsifying the
seasoning packet with one egg yolk so the sauce clings like carbonara
(155 of 180 characters, one sentence).
"""
import os

LINE = "Emulsify the seasoning packet with one egg yolk and a splash of hot noodle water, then toss off heat for glossy, peppery noodles that cling like carbonara."
CAP = 180


def main() -> None:
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} characters, cap is {CAP}"
    assert "\n" not in LINE and LINE.strip() == LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
