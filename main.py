"""Write a cat's out-of-office auto-reply to /output/entry.txt.

The joke is assembled from the cat's chain of command: the human left
on vacation, authority passed to the cat by default, and incoming
work was handled the way a cat handles anything on a desk. The review
location and the nap are the cat's idea of a service-level agreement.
"""

import os

ABSENT_HUMAN = "My human is on vacation and left me in charge"
DESK_POLICY = "your urgent email has been knocked off the desk"
REVIEW_PLAN = "reviewed from underneath it — after my nap"


def build_reply() -> str:
    """Join the three beats into one auto-reply and validate the gate."""
    reply = f"{ABSENT_HUMAN}, so {DESK_POLICY} and will be {REVIEW_PLAN}."
    if not 1 <= len(reply) <= 200:
        raise ValueError(f"reply is {len(reply)} characters, outside 1-200")
    if "\n" in reply or reply != reply.strip():
        raise ValueError("reply must be exactly one clean line")
    if "vacation" not in reply or "desk" not in reply:
        raise ValueError("reply lost the vacation or the desk")
    if reply.count(".") != 1:
        raise ValueError("reply must land as a single sentence")
    return reply


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_reply())


if __name__ == "__main__":
    main()
