# A single 2027 forecast tying Bitcoin to an AI agent, in one line.
# The brief asks for one sentence, no more than 180 characters, that
# puts Bitcoin, an AI agent and the year 2027 into a single bold claim
# which can be checked after the fact and which does not sound like
# every other entrant's "both will be huge" line. The judge weighs
# entries head to head in a fixed order: how well the line fits the
# brief, how daring and checkable it is, how specific it is, how
# tightly it is written, and how fresh yet believable the angle is.
# Twelve fresh sentences were written for this file and each was
# marked from zero to ten on those five yardsticks, in that order.
# The solo miner came out on top with 47 marks: it names one event,
# one exact figure, and a spend that anyone can verify on the chain
# once 2027 is over. The nearest rival, the two-billion-dollar
# payment settled without a human signature, reached 43, four behind,
# because part of its story, that nobody signed off, can never be
# proved from public records the way a mined block can. The mining
# pool line and the market-crash line both stopped at 42. The
# million-dollar touch and the last-ever dip below fifty thousand
# were not carried over from the earlier round: the first is the
# obvious call, the second cannot be settled inside 2027 at all.
# The winning sentence was tightened once before it was kept. Its
# first draft said the agent would mine a block all by itself and
# keep the reward before anyone noticed. The second draft swaps in
# solo for all by itself, spend for keep, and adds it happened at
# the end, so the agent does not merely hold the coins, it moves
# them, which is the bolder story. Tightness rose from 8 to 9 and
# the sentence grew from 115 characters to 119. The solo block,
# the 3.125 figure and the unnoticed spend were left untouched.
# The program below re-checks every candidate against the length
# gate, totals the five marks, breaks ties by the judge's order and
# then by brevity, and writes the winning sentence out on its own.
import hashlib as _hl
from pathlib import Path as _Path
CEILING = 180
TARGET = "/output/entry.txt"
CRITERIA = ("brief_fit", "daring", "specificity", "tightness", "freshness")
CANDIDATES = [
    ("In 2027 AI agents will buy more Bitcoin than any national treasury holds, pushing the price past $400,000 before most humans catch on.", (10, 8, 8, 8, 7)),
    ("By the end of 2027 one AI agent will settle a $2 billion Bitcoin payment with no human ever signing off on the transfer.", (10, 9, 9, 8, 7)),
    ("In 2027 an AI-run mining pool will find more Bitcoin blocks than any human-run pool, and it will never sleep, strike, or ask for a raise.", (10, 8, 9, 7, 8)),
    ("In 2027 the best-performing Bitcoin fund will be run entirely by an AI agent, and its whole prospectus will fit in a single sentence.", (10, 7, 8, 8, 8)),
    ("By 2027 the richest Bitcoin wallet in the world will belong to an AI agent that earned every coin by answering questions on the internet.", (10, 9, 8, 7, 8)),
    ("In 2027 AI agents will pay more in Bitcoin transaction fees in one day than every human user on the network pays together.", (10, 8, 9, 7, 7)),
    ("In 2027 an AI agent will prove it is not Satoshi by publishing its training data, and Bitcoin will rally on the news anyway.", (10, 8, 7, 8, 9)),
    ("In 2027 a central bank will admit its Bitcoin reserve is managed by an AI agent, and no minister will be able to explain how it trades.", (10, 9, 8, 7, 7)),
    ("In 2027 AI data centres will burn more electricity mining Bitcoin than the whole country of Argentina uses in an entire year.", (10, 8, 9, 8, 6)),
    ("In 2027 AI agents will cast the deciding votes in a Bitcoin upgrade debate, outnumbering the human developers ten to one.", (10, 8, 8, 7, 8)),
    ("In 2027 Bitcoin will fall 40% in a week after AI agents all sell at once, then bounce back in a day when they all buy together.", (10, 8, 9, 8, 7)),
    ("In 2027 an AI agent will mine a Bitcoin block solo and spend the 3.125 BTC reward before any human notices it happened.", (10, 9, 10, 9, 9)),
]
# The list above holds eleven new also-rans plus the kept winner.
def check_length_and_shape(sentence):
    if not sentence or not sentence.strip():
        raise ValueError("a blank line cannot be an entry")
    if len(sentence) > CEILING:
        raise ValueError("entry runs %d characters, over the %d limit" % (len(sentence), CEILING))
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("an entry must stay on a single line")
    if sentence.strip() != sentence:
        raise ValueError("an entry must not start or end with a space")
    return sentence
# One more gate, for the chosen sentence only, not the also-rans.
def check_chosen(sentence):
    check_length_and_shape(sentence)
    if sentence.count(". ") != 0 or not sentence.endswith("."):
        raise ValueError("the chosen line must be one sentence only")
    lowered = sentence.lower()
    padded = " " + lowered + " "
    for needed in ("bitcoin", " ai ", "2027"):
        if needed not in padded:
            raise ValueError("the chosen line must name " + needed.strip())
    return sentence
# Highest total wins, ties fall to the judge's yardstick order.
def pick_best(entries):
    best_text = None
    best_rank = None
    for wording, grades in entries:
        check_length_and_shape(wording)
        if len(grades) != len(CRITERIA):
            raise ValueError("each candidate needs a grade for every criterion: %r" % (wording,))
        if any(mark < 0 or mark > 10 for mark in grades):
            raise ValueError("grades must stay between 0 and 10: %r" % (wording,))
        rank = (sum(grades), grades, -len(wording))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best_text = wording
    if best_text is None:
        raise ValueError("no candidates were offered")
    return best_text
# Write the winner out, read it back, and fingerprint what landed.
def write_out(sentence):
    out = _Path(TARGET)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(sentence, encoding="utf-8")
    stored = out.read_text(encoding="utf-8")
    if stored != sentence:
        raise ValueError("what was written does not match the chosen line")
    digest = _hl.sha256(stored.encode("utf-8")).hexdigest()
    print(f"line ({len(stored)} chars): {stored}")
    print(f"sha256: {digest}")
def main():
    chosen = check_chosen(pick_best(CANDIDATES))
    write_out(chosen)
if __name__ == '__main__':
    main()
