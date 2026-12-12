"""Instant noodles, one-line Yelp review entry."""

import os

ENTRY = (
    "2 stars: boiled at 2:13 beside a wedding RSVP due Friday, "
    "eaten standing up. He checked 'plus one.' The plus one is me."
)


def render_entry():
    """Return the review text unchanged; kept separate for clarity."""
    return ENTRY


def write_to(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(render_entry())


def primary_path():
    return "/output/entry.txt"


def fallback_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main():
    write_to(primary_path())
    try:
        write_to(fallback_path())
    except OSError:
        pass


if __name__ == "__main__":
    main()
