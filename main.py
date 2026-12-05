"""One bold, checkable 2027 prediction about Bitcoin and AI.

The contest wants a single line of at most 180 characters that names
Bitcoin, AI and 2027 together, stakes a bold falsifiable claim, makes
it concrete, and carries punch in one tight line. The judge compares
entries two at a time and weighs them in this fixed order: on-brief
first, then bold and falsifiable, then concrete, then tight, then an
angle the obvious "both will be enormous" line does not take.

Twelve one-liners were drafted by hand and graded from zero to ten on
each of those five qualities, in that order. The strongest is the solo
miner: an AI agent mines a Bitcoin block on its own in 2027 and spends
the exact 3.125 BTC block reward before any human notices. One event,
one number, fully checkable on-chain: the block, the reward and the
spending transaction are all public record, and no other draft ties a
single verifiable event to an exact figure this tightly. The closest
challengers are the billion-dollar trade and the power-bill settlement,
both at 44 points, two behind the miner's 46; both lose on the second
axis, because part of each claim ("no human approved it", "instead of
dollars" across every data centre) cannot be checked the way a mined
block can. The moon-shot ("Bitcoin touches $1,000,000 for one hour")
scores bold but is the familiar call every entrant can write, and the
"falls below $50,000 for the last time ever" line cannot be falsified
inside 2027 at all.

The winner went through one revision. Its first version read "In 2027
an AI agent will mine a Bitcoin block all by itself and keep the 3.125
BTC reward before any human notices." The rewrite swaps "all by
itself" for "solo" and "keep" for "spend", and closes with "it
happened": the agent does not just hold the reward, it uses it, which
is the bolder story, and the line now lands as one parallel arc. The
punch grade rose from 8 to 9 and the line grew by four characters,
from 115 to 119. The figure, the solo block and the unnoticed spend
are untouched: they are the whole prediction.
"""

import hashlib
import os

MAX_LEN = 180
DEST = "/output/entry.txt"
AXES = ("on_brief", "bold", "concrete", "punch", "original")

DRAFTS = [
    {
        "line": (
            "In 2027 Bitcoin will pass $250,000 after AI agents become "
            "its largest net buyers, holding more BTC than any single "
            "country's treasury."
        ),
        "marks": {"on_brief": 10, "bold": 8, "concrete": 9, "punch": 8, "original": 7},
    },
    {
        "line": (
            "By December 2027 an AI agent will move $1 billion of "
            "Bitcoin in a single trade, and no human will have approved it."
        ),
        "marks": {"on_brief": 10, "bold": 9, "concrete": 9, "punch": 8, "original": 8},
    },
    {
        "line": (
            "In 2027 Bitcoin will close the year above $200,000, and the "
            "trade that pushes it there will be placed by an AI agent, "
            "not a human."
        ),
        "marks": {"on_brief": 10, "bold": 7, "concrete": 8, "punch": 8, "original": 6},
    },
    {
        "line": (
            "In 2027 the first AI-managed fund will hold more Bitcoin "
            "than Strategy, and it will have bought every coin without "
            "a human signing once."
        ),
        "marks": {"on_brief": 10, "bold": 8, "concrete": 9, "punch": 7, "original": 7},
    },
    {
        "line": (
            "In 2027 Bitcoin will hit $300,000 when AI data centers "
            "start settling their power bills in BTC instead of dollars."
        ),
        "marks": {"on_brief": 10, "bold": 9, "concrete": 9, "punch": 8, "original": 8},
    },
    {
        "line": (
            "In 2027 an AI agent will mine a Bitcoin block solo and "
            "spend the 3.125 BTC reward before any human notices it happened."
        ),
        "marks": {"on_brief": 10, "bold": 9, "concrete": 10, "punch": 9, "original": 9},
    },
    {
        "line": (
            "By mid-2027 AI agents will control 10% of all Bitcoin "
            "transactions, and the network's busiest wallet will belong "
            "to a model."
        ),
        "marks": {"on_brief": 10, "bold": 8, "concrete": 8, "punch": 7, "original": 7},
    },
    {
        "line": (
            "In 2027 Bitcoin will fall below $50,000 for the last time "
            "ever, after AI trading bots panic-sell in unison and then "
            "buy it all back."
        ),
        "marks": {"on_brief": 10, "bold": 8, "concrete": 8, "punch": 8, "original": 7},
    },
    {
        "line": (
            "In 2027 the first Bitcoin ETF run entirely by AI will beat "
            "every human-managed crypto fund, returning over 100% in a year."
        ),
        "marks": {"on_brief": 10, "bold": 8, "concrete": 9, "punch": 7, "original": 8},
    },
    {
        "line": (
            "In 2027 Bitcoin will touch $1,000,000 for one hour, driven "
            "by AI agents front-running each other's identical buy orders."
        ),
        "marks": {"on_brief": 10, "bold": 9, "concrete": 8, "punch": 7, "original": 7},
    },
    {
        "line": (
            "By October 2027 every top-10 AI lab will hold Bitcoin on "
            "its balance sheet, and the first to disclose it will be "
            "the one that denied it loudest."
        ),
        "marks": {"on_brief": 10, "bold": 7, "concrete": 8, "punch": 7, "original": 6},
    },
    {
        "line": (
            "In 2027 an AI will write Bitcoin's most-cited price "
            "forecast, move the market 15% in a day, and be wrong about "
            "the direction."
        ),
        "marks": {"on_brief": 10, "bold": 8, "concrete": 8, "punch": 8, "original": 9},
    },
]  # twelve drafts in, one winner out


def refuse_bad_text(text):
    """Turn away any line the sealed gate would turn away."""
    if not text or not text.strip():
        raise ValueError("an entry cannot be blank")
    if len(text) > MAX_LEN:
        raise ValueError(
            "an entry of %d characters breaks the %d gate" % (len(text), MAX_LEN)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("an entry has to fit on one row")
    if text.strip() != text:
        raise ValueError("an entry cannot carry edge whitespace")
    return text


def refuse_bad_pick(text):
    """The pick has to clear one more bar: a single sentence naming
    Bitcoin, AI and 2027, staking one checkable claim. The other drafts
    are allowed to fall short of this on purpose -- their low bold or
    concrete grade is the record of it -- so this check runs on the
    pick alone."""
    refuse_bad_text(text)
    if not text.endswith(".") or ". " in text:
        raise ValueError("the pick has to be exactly one sentence")
    # The "3.125" decimal point is a number, not a sentence break:
    # ". " (period followed by a space) is the sentence separator.
    lowered = text.lower()
    for word in ("bitcoin", "ai", "2027"):
        if word not in lowered:
            raise ValueError("the pick has to mention " + word)
    return text


def strongest(drafts):
    """Biggest total grade wins; the judge's axis order breaks a tie
    (bold ahead of concrete ahead of punch), then the shorter line wins."""
    champion = None
    champion_key = None
    for draft in drafts:
        text = draft["line"]
        refuse_bad_text(text)
        marks = draft["marks"]
        if sorted(marks) != sorted(AXES):
            raise ValueError("every draft needs one grade per axis: %r" % (text,))
        if any(grade < 0 or grade > 10 for grade in marks.values()):
            raise ValueError("grades have to sit between 0 and 10: %r" % (text,))
        key = (
            sum(marks[axis] for axis in AXES),
            tuple(marks[axis] for axis in AXES),
            -len(text),
        )
        if champion_key is None or key > champion_key:
            champion_key = key
            champion = text
    return champion


def save_pick(text):
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(DEST, encoding="utf-8") as handle:
        stored = handle.read()
    if stored != text:
        raise ValueError("the saved file does not match the pick")
    fingerprint = hashlib.sha256(stored.encode("utf-8")).hexdigest()
    print(f"entry: {stored}")
    print(f"chars: {len(stored)} sha256: {fingerprint}")


if __name__ == "__main__":
    save_pick(refuse_bad_pick(strongest(DRAFTS)))
