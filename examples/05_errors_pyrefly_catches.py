"""A gallery of attrs mistakes Pyrefly catches.

Unlike the other files, this one is intentionally broken: every flagged line below
is a real error Pyrefly reports. Run `pyrefly check` to see them all.
"""

from attrs import define, field, frozen


@define
class Tune:
    title: str
    key: str
    choruses: int = field(default=1)


Tune(title="Blue Bossa", key=5)  # error: `key` expects str, got int
Tune(title="Blue Bossa")  # error: missing required argument `key`
Tune("Blue Bossa", "Cm", 2, "extra")  # error: too many positional arguments


def to_bpm(s: str) -> int:
    return int(s.removesuffix(" bpm"))


@define
class Chart:
    tempo: int = field(converter=to_bpm)


Chart(120)  # error: converter input is str, got int


@frozen
class Interval:
    semitones: int


tritone = Interval(6)
tritone.semitones = 7  # error: cannot set field on a frozen class


@define
class Bad:
    # attrs raises at runtime when both default and factory are given; Pyrefly
    # reports it statically.
    x: int = field(default=1, factory=int)  # error: both `default` and `factory`
