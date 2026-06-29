"""The modern attrs API: `@define` plus `field()`.

Pyrefly reads your annotations to decide which lines are fields and builds a typed
`__init__` from them, so construction is checked against each field's type.
"""

from attrs import define, field


@define
class Tune:
    title: str
    key: str
    choruses: int = field(default=1)


bluebossa = Tune(title="Blue Bossa", key="Cm")
print(bluebossa)

# `choruses` has a default, so it may be omitted.
so_what = Tune(title="So What", key="Dm")
print(so_what)
