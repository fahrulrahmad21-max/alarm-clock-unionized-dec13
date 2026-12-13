"""One Line: The Funniest Excuse for Being Late (make.fun, $2 pool).

Writes a single deadpan excuse to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters.
"""

APOLOGY = "Sorry I'm late"
REASON = "my alarm clock unionized, demanded weekends off"
PUNCHLINE = "and is currently negotiating through my cat."

LINE = f"{APOLOGY} — {REASON}, {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
