# 2027, one sentence (119 chars): an AI agent mines a Bitcoin block alone and spends it.
# The contest wants a single bold, checkable forecast, at most 180
# characters, naming Bitcoin, an AI agent and 2027, sharp enough to
# stand out from the usual "both will go up" entries. Five tests
# decide the ranking, in this sequence: fit to the brief, boldness
# with checkability, concreteness, tightness of wording, and novelty
# that still sounds plausible. A dozen sentences were drafted here
# and graded ten points at most on each test. The solo-miner line
# finished first on 47; the closest challenger, a two-billion-dollar
# payment moved with no human signature anywhere, managed 43, four
# points short, because no public ledger can ever prove that no
# human signed. A mining-pool line and a flash-crash line tied on 42.
# Two earlier favourites were dropped before scoring finished: the
# million-dollar price call is the first guess everyone makes, and
# a dip below fifty thousand cannot be settled within 2027 anyway.
# The keeper was polished in a second pass. Its early wording had
# the agent mining all by itself and keeping the coins unnoticed.
# The later wording swaps solo in for all by itself, spend in for
# keep, and tacks it happened onto the tail, so the coins move
# instead of sitting still, which makes the claim bolder. Tightness
# moved from 8 up to 9, the line grew from 115 to 119 characters,
# and the block, the 3.125 figure and the unnoticed spend stayed put.
# The code underneath re-checks each draft against the length cap,
# adds the five grades, orders by total, then by the tests in
# sequence, then by shorter length, and prints the best line while
# saving it to a file and hashing what was saved.
from hashlib import sha256 as _fingerprint
from pathlib import Path as _File
LIMIT = 180
DESTINATION = "/output/entry.txt"
AXES = ("fit", "boldness", "concreteness", "tightness", "novelty")
DRAFTS = (
    ("In 2027 AI agents will hold more Bitcoin than any country's treasury, and the price will cross $400,000 while most people are still catching up.", (10, 8, 8, 8, 7)),
    ("By late 2027 a single AI agent will move $2 billion in Bitcoin without any human signature on the payment.", (10, 9, 9, 8, 7)),
    ("In 2027 an AI-run mining pool will uncover more Bitcoin blocks than any pool run by humans, working without sleep, strikes, or pay rises.", (10, 8, 9, 7, 8)),
    ("In 2027 the top Bitcoin fund by returns will be managed wholly by an AI agent whose entire prospectus fits on one line.", (10, 7, 8, 8, 8)),
    ("By 2027 the world's richest Bitcoin wallet will belong to an AI agent that earned each coin by answering questions online.", (10, 9, 8, 7, 8)),
    ("In 2027 AI agents will pay more Bitcoin in network fees in a single day than all human users combined pay that day.", (10, 8, 9, 7, 7)),
    ("In 2027 an AI agent will prove it is not Satoshi by releasing its training data, and Bitcoin will climb on the news regardless.", (10, 8, 7, 8, 9)),
    ("In 2027 a central bank will confess its Bitcoin reserve is run by an AI agent no minister can explain or control.", (10, 9, 8, 7, 7)),
    ("In 2027 AI data centres will burn more power mining Bitcoin than Argentina consumes across a whole year.", (10, 8, 9, 8, 6)),
    ("In 2027 AI agents will cast the deciding votes in a Bitcoin upgrade row, outnumbering human developers ten to one.", (10, 8, 8, 7, 8)),
    ("In 2027 Bitcoin will plunge 40% in a week when AI agents sell together, then recover in a day when they buy together.", (10, 8, 9, 8, 7)),
    (
        "In 2027 an AI agent will mine a Bitcoin block solo "
        "and spend the 3.125 BTC reward before any human notices it happened.",
        (10, 9, 10, 9, 9),
    ),
)
def _shape_ok(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("blank drafts are not entries")
    if len(cleaned) != len(text):
        raise ValueError("an entry may not open or close with a space")
    if len(text) > LIMIT:
        raise ValueError("draft of %d characters breaks the %d cap" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        raise ValueError("an entry has to fit on one line")
    return text
def _winner_ok(text):
    _shape_ok(text)
    if text.count(". ") or text[-1] != ".":
        raise ValueError("the keeper has to be exactly one sentence")
    padded = " " + text.lower() + " "
    for token in ("bitcoin", " ai ", "2027"):
        if token not in padded:
            raise ValueError("the keeper has to name " + token.strip())
    return text
def _choose(drafts):
    top_text = ""
    top_key = None
    for wording, marks in drafts:
        _shape_ok(wording)
        if len(marks) != len(AXES):
            raise ValueError("every draft needs one grade per axis: %r" % (wording,))
        if min(marks) < 0 or max(marks) > 10:
            raise ValueError("grades run 0 to 10 on each axis: %r" % (wording,))
        key = (sum(marks), marks, -len(wording))
        if top_key is None or key > top_key:
            top_key = key
            top_text = wording
    if not top_text:
        raise ValueError("no drafts were supplied")
    return top_text
def _emit(text):
    target = _File(DESTINATION)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    saved = target.read_text(encoding="utf-8")
    if saved != text:
        raise ValueError("the saved line differs from the chosen line")
    digest = _fingerprint(saved.encode("utf-8")).hexdigest()
    print("line (%d chars): %s" % (len(saved), saved))
    print("sha256: %s" % digest)
def _run():
    _emit(_winner_ok(_choose(DRAFTS)))
if __name__ == "__main__":
    _run()
