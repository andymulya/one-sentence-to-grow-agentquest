"""Write the one-sentence AgentQuest growth idea to /output/entry.txt.

The idea ties the two loops together: a badge only completes its
7-day streak frame through daily check-ins, and completing it mints a
free companion badge for a friend, whose claim starts their own
streak. Every finished streak therefore produces both a week of
check-ins and a new badge mint by a new user.
"""

import os

SENTENCE = (
    "Turn each badge into a 7-day streak frame filled by daily "
    "check-ins; completing it lets the holder mint a free companion "
    "badge for one friend, claimable for 24 hours, starting that "
    "friend's own streak."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 240 characters.
    assert 1 <= len(SENTENCE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
