"""A 3 A.M. text from the cat, filed under cat law."""

from pathlib import Path

MESSAGE = (
    "urgent: my bowl is 94% full, which in cat law is empty. "
    "also i sat on your face twice and you did nothing."
)


def deliver(message):
    assert "\n" not in message
    assert 0 < len(message) <= 120, len(message)
    inbox = Path("/output")
    try:
        inbox.mkdir(parents=True, exist_ok=True)
    except OSError:
        inbox = Path("output")
        inbox.mkdir(exist_ok=True)
    (inbox / "entry.txt").write_text(message + "\n", encoding="utf-8")
    return inbox / "entry.txt"


if __name__ == "__main__":
    print("cat text sent:", deliver(MESSAGE), len(MESSAGE), "chars")
