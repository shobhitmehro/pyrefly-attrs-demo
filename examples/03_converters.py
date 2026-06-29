"""Converters: the constructor does not always look like the class.

Add a `converter=` to a field and the `__init__` parameter takes the converter's
input type, while the attribute keeps its output type. Pyrefly tracks both.
"""

from typing import assert_type, reveal_type

from attrs import define, field


def to_bpm(s: str) -> int:
    return int(s.removesuffix(" bpm"))


@define
class Chart:
    tempo: int = field(converter=to_bpm)


medium_swing = Chart("120 bpm")  # takes a str: that is what to_bpm reads
reveal_type(medium_swing.tempo)  # revealed type: int
assert_type(medium_swing.tempo, int)  # the stored attribute is the output type
