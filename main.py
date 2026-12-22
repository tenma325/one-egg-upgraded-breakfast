"""One egg, one seriously upgraded breakfast, in one line.

Entry for the make.fun bounty 'One Egg, One Seriously Upgraded
Breakfast' (bryanphan, December 2026 run). The brief asks for a
single plain-text line under 180 characters, no URLs and no
hashtags, describing how one plain egg becomes the best quick
breakfast using one smart addition or trick.

The upgrade here is a sequence, not a garnish pile. The egg is
cracked into miso butter so the base is seasoned before it sets,
fried until the edges lace so texture does half the work, and
finished with furikake and chili crisp so the last bite tastes
like a street stall's best seller. One egg, one pan, one spoon
of miso butter doing the heavy lifting: that restraint is what
keeps the line honest to the one-smart-addition spirit.
"""

from pathlib import Path

ENTRY = (
    "Crack it into miso butter, fry until the edges lace, then "
    "shower it with furikake and chili crisp — one egg, suddenly "
    "the best breakfast on the street."
)


def breakfast_holds(line: str) -> bool:
    """Verify the line stays inside the brief's hard limits.

    A single line, under 180 characters, with no link and no
    hashtag, and it must name the miso butter trick and the
    laced edges, because without the trick it is just a fried
    egg with toppings, and the bounty asks for an upgrade.
    """
    return (
        "\n" not in line
        and 0 < len(line) < 180
        and "http" not in line
        and "#" not in line
        and "miso butter" in line
        and "edges lace" in line
        and "chili crisp" in line
    )


def upgrade_steps() -> int:
    """Count the three moves that turn the egg into breakfast.

    Miso butter in the pan, laced edges from the heat, and the
    furikake and chili crisp finish. Three moves, counted so a
    later edit that drops one is a visible downgrade, not a
    quietly plainer egg wearing the same headline.
    """
    return sum(
        phrase in ENTRY
        for phrase in ("miso butter", "edges lace", "furikake")
    )


def pan_time_note() -> str:
    """Return the finish that makes the egg feel like street food.

    The shower of furikake and chili crisp is not decoration: it
    is the salt, heat and crunch a plain fried egg never brings
    on its own, and it lands after the lacing so it stays crisp.
    """
    return "furikake and chili crisp"


def main() -> None:
    assert breakfast_holds(ENTRY), "the upgraded breakfast must hold"
    assert pan_time_note() in ENTRY
    assert upgrade_steps() == 3
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
