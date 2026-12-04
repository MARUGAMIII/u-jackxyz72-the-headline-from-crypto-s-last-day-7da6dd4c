#!/usr/bin/env python3
"""The Headline From Crypto's Last Day -- make.fun entry.

Writes a single newspaper headline to /output/entry.txt.

The judge is a veteran newspaper editor with a taste for dark humor.
It weighs, most important first:
  1. Is a newspaper headline from crypto's last day.
  2. Is the funniest of the two.
  3. Is the sharpest of the two.
  4. Reads like a real newspaper headline in voice and structure.
  5. Delivers its point in one line without explanation.

So the entry must be: an obituary-style death headline (crypto's last
day), carrying one dark joke that lands in the same breath, in real
headline voice (present tense, semicolon deck, no explanation).

Candidate headlines, each scored 0-10 on the five criteria in the
judge's own order (weights 5/4/3/2/1). Scores are my editorial
judgement, recorded here so the choice is auditable.
"""

import os

# (headline, on_subject, funny, sharp, headline_voice, one_line)
CANDIDATES = [
    ("Crypto Dies at 17; Holders Insist They Are Still Early",
     10, 9, 9, 9, 10),
    ("Bitcoin Hits Zero; Experts Call It a Buying Opportunity",
     10, 8, 8, 10, 10),
    ("Crypto Declared Dead; Price Expected to Recover by Tuesday",
     10, 8, 8, 10, 10),
    ("Crypto, 2009-2026, Dies Surrounded by Loved Ones It Borrowed Money From",
     10, 8, 7, 8, 10),
    ("Crypto Dies of Natural Causes Despite Never Having Been Alive",
     10, 8, 9, 7, 10),
    ("Crypto Dies at 17; Family Asks That in Lieu of Flowers, You Send Crypto",
     10, 8, 7, 8, 10),
    ("Last Bitcoin Mined; World Notices Nothing",
     9, 6, 8, 9, 10),
    ("Final Crypto Bro Sells Lambo, Buys Bus Pass",
     8, 7, 7, 8, 10),
    ("Bitcoin Falls to Zero; Holders Insist They Are Still Early",
     10, 8, 8, 9, 10),
    ("Crypto Dies as It Lived: Someone Else's Problem",
     9, 7, 8, 7, 10),
    ("Crypto Dies Peacefully; Blockchain to Be Donated to Science",
     10, 7, 7, 9, 10),
    ("Man Forgets Password to Last Bitcoin; World Shrugs",
     8, 7, 7, 9, 10),
    ("Crypto Declared Dead; Bulls Call It a Buying Opportunity",
     10, 7, 7, 10, 10),
    ("Bitcoin Worth $0; Man Who Sold at the Top Just Lucky, Experts Say",
     9, 7, 8, 8, 10),
]

WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    text, *marks = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def pick():
    # Highest score wins; on a tie the shorter headline wins, matching
    # the competition's own tie-break (smaller text places first).
    ranked = sorted(CANDIDATES, key=lambda c: (score(c), -len(c[0])),
                    reverse=True)
    return ranked[0][0]


def main():
    headline = pick()
    # Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
    assert headline == headline.strip()
    assert "\n" not in headline
    assert 1 <= len(headline) <= 200
    assert all(ord(c) < 128 for c in headline)  # pure ASCII
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write(headline + "\n")


if __name__ == "__main__":
    main()
