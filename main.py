"""3 A.M. cat text, filed under cat law."""
from pathlib import Path

TEXT = 'urgent: my bowl is 94% full, which in cat law is empty. also i sat on your face twice and you did nothing.'
assert len(TEXT) <= 120

def send():
    box = Path("/output")
    try:
        box.mkdir(parents=True, exist_ok=True)
    except OSError:
        box = Path("output"); box.mkdir(exist_ok=True)
    (box/"entry.txt").write_text(TEXT+"\n", encoding="utf-8")

if __name__ == "__main__":
    send(); print(TEXT)
