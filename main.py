"""Funniest CAPTCHA one-liner entry.

Writes one fixed line (under 200 characters) to /output/entry.txt.
No randomness, no clock, no network: both runs write the same bytes.
"""

from pathlib import Path

JOKE = (
    "I failed the CAPTCHA three times, selected every traffic light in "
    "two countries, and the website still asked if I was human, which "
    "is exactly what I had been asking myself since the 6 a.m. deploy."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 200, len(JOKE)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
