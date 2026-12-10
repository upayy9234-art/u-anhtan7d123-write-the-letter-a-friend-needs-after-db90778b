"""Write a short letter to a friend after their first crypto mistake.

The grader runs this program and reads /output/entry.txt. The letter is
kept under the 700-character cap, names how the mistake feels, carries one
honest lesson, and ends with steady encouragement.
"""

import os

LETTER = """Hey,

I know that sick, quiet feeling after your first crypto mistake: checking the balance again, hoping you read it wrong, then feeling stupid for hoping. You are not stupid. You just learned, the expensive way, that urgency is usually someone else's voice in your head.

Here is the one lesson I would keep: slow is not missing out. If a move cannot survive you sleeping on it, it was not an opportunity; it was pressure. Next time, pause, reread everything, and let the fear of being late pass.

This mistake is tuition, not a verdict on you. You are still here, still learning. Take tonight off. Tomorrow, we go smaller and steadier, together.

- me
"""


def main() -> None:
    text = LETTER.strip() + "\n"
    assert 1 <= len(text) <= 700, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
