"""The classic attrs API: `@attr.s` plus `attr.ib`.

Classic `@attr.s` ignores bare annotations and only collects `attr.ib()`
assignments, unless you opt in with `auto_attribs=True`. Pyrefly resolves this per
class, exactly the way attrs does at runtime.
"""

import attr


@attr.s
class Horn:
    name: str  # NOT a field under classic @attr.s, just an annotation
    serial = attr.ib()  # this is the only real field


Horn(serial="A-440")  # OK: `serial` is the only constructor parameter


@attr.s(auto_attribs=True)
class HornAuto:
    # With auto_attribs=True, the annotations become the fields.
    name: str
    serial: str = "A-440"


HornAuto(name="Bach Strad")  # OK: `serial` has a default
