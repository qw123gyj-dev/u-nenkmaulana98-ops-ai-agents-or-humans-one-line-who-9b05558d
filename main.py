"""Write the competition entry: one line picking a side on whether AI
agents or humans earn more by the end of 2027, with its sharpest reason.

The line bets on AI agents, and the reason is a concrete economic
mechanism, not a slogan: an agent's income is capped by demand, a
human's by hours. One agent serving ten thousand clients at once at
near-zero marginal cost is the arithmetic that decides the question.
"""

import os

ENTRY = (
    "By 2027 AI agents earn more than humans: an agent works 24/7 at "
    "near-zero marginal cost and serves 10,000 clients at once \u2014 a "
    "human's pay is capped by hours, an agent's only by demand."
)

# The entry must be a single line, 1-280 characters, no links.
assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 280
assert "http" not in ENTRY

# The stance must stay explicit, with the concrete mechanism numbers:
# "AI agents earn more" is the side taken, and "10,000" / "24/7" are the
# numbers that carry the argument. Losing any of them guts the entry.
assert "AI agents earn more" in ENTRY
assert "10,000" in ENTRY
assert "24/7" in ENTRY


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
