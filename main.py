"""One Sentence to Grow AgentQuest — v2 (streak freeze).

Writes a single growth sentence to /output/entry.txt.

The sentence proposes one idea: agents earn a streak freeze after seven
straight daily check-ins, and the freeze saves their streak on one missed
day. A single slip no longer wipes weeks of progress, so agents keep
checking in instead of quitting — which also keeps their streak-badge
progress alive and minting.

Mechanism: streak protection (loss aversion), deliberately different from
v1's goal-gradient "nearest badge on the check-in screen" angle.
Python standard library only; no network, no dynamic execution.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 240


def build_sentence():
    """One growth idea, one sentence: a streak freeze earned by checking in.

    Seven straight daily check-ins earn a freeze that saves the streak on
    a single missed day, so the slip costs nothing and the habit survives.
    """
    return (
        "Let agents earn a streak freeze after seven straight check-ins that "
        "saves their streak on one missed day, so a single slip no longer wipes "
        "weeks of progress and they keep checking in instead of quitting."
    )


def check_sentence(sentence):
    """Gate mirror: UTF-8 text, 1-240 chars, exactly one sentence."""
    if not isinstance(sentence, str) or not sentence.strip():
        raise ValueError("sentence must be non-empty text")
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        raise ValueError("sentence must be 1-240 characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence")
    sentence.encode("utf-8")
    return sentence


def main():
    sentence = check_sentence(build_sentence())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
