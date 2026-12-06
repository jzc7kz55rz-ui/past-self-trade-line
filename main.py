"""A warning addressed backwards in time, to the moment before a bad trade.

The joke treats a leveraged long as a confident whisper from the chart,
then reassigns that whisper to the liquidation engine clearing its throat.
It is meant to sound like the message a trader wishes had arrived earlier,
specific enough to interrupt the click rather than lecture after the loss.
Running this module simply emits that single sentence for the judges.
"""

from pathlib import Path

SENTENCE = "That 'can't lose' leveraged long you're about to open? The chart isn't whispering your name — that's the liquidation engine clearing its throat."
LIMIT = 280


def checked_sentence():
    cleaned = SENTENCE.strip()
    assert "\n" not in cleaned, "the warning must stay on one line"
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("sentence outside the allowed length")
    return cleaned


def emit():
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        destination = Path("entry.txt")
    destination.write_text(checked_sentence(), encoding="utf-8")


if __name__ == "__main__":
    emit()
