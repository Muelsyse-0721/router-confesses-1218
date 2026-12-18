"""The router finally confesses why it dies every night."""

from pathlib import Path

CONFESSION = (
    "Confession: I drop every night at 11:47 because that is when "
    "you start 'one quick episode', and I refuse to watch you lie "
    "to yourself in 4K."
)


def blink_out() -> None:
    assert len(CONFESSION) <= 280, "deadpan and under the cap"
    sink = Path("/output/entry.txt")
    sink.parent.mkdir(parents=True, exist_ok=True)
    sink.write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    blink_out()
