"""Frozen classes are immutable.

`@frozen` (and `@define(frozen=True)`) makes instances read-only. Pyrefly knows the
attributes cannot be reassigned after construction.
"""

from attrs import frozen


@frozen
class Interval:
    semitones: int
    quality: str


tritone = Interval(semitones=6, quality="augmented fourth")
print(tritone.semitones)  # OK: reading is fine

# Assigning to a frozen attribute is rejected. Uncomment to see the error:
# tritone.semitones = 7  # error: cannot set field `semitones` on a frozen class
