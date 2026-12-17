"""Cat resignation entry: a formal one-line notice to the human.

Twenty-five words is the ceiling. The finished letter lands in
/output/entry.txt, where the judging harness expects to find it.
"""
from pathlib import Path

LETTER = (
    "Dear Human, I resign effective immediately: the 6 a.m. yowling "
    "shift, empty bowl, and closed doors violate our original nap agreement."
)


def validate(letter: str) -> None:
    count = len(letter.split())
    if count > 25:
        raise ValueError(f"letter is {count} words, limit is 25")
    if letter.strip() != letter:
        raise ValueError("letter has stray surrounding space")
    if "http" in letter or "www." in letter:
        raise ValueError("letter must not carry links")


def post(letter: str) -> None:
    # Prefer the sandbox path; fall back to a local folder for testing.
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    for candidate in candidates:
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(letter + "\n", encoding="utf-8")
            return
        except OSError:
            pass
    raise RuntimeError("could not deliver the resignation letter")


if __name__ == "__main__":
    validate(LETTER)
    post(LETTER)
