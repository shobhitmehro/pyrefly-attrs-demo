# pyrefly-attrs-demo

A tiny demo showing [Pyrefly](https://pyrefly.org)'s built-in support for
[attrs](https://www.attrs.org/). No plugin, no configuration: Pyrefly recognizes
both the classic (`@attr.s`/`attr.ib`) and modern (`@define`/`field`) APIs out of
the box.

## Setup

attrs support is available in Pyrefly as of `1.2.0.dev1` and ships in the `1.2.0`
stable release. Until `1.2.0` is out, install the pre-release:

```bash
python -m venv .venv && source .venv/bin/activate
pip install attrs
pip install pyrefly==1.2.0.dev1   # the pre-release with attrs support
```

## Run the type checker

```bash
pyrefly check
```

Examples 01-04 are clean and should report no errors. Example 05 is intentionally
broken to show the mistakes Pyrefly catches, so a run over the whole project will
report those (expected) errors.

## What each example shows

| File | Shows |
|------|-------|
| `examples/01_modern.py` | The modern API: `@define` and `field(default=...)`. |
| `examples/02_classic.py` | The classic API: `@attr.s`/`attr.ib`, and how `auto_attribs` changes which lines are fields. |
| `examples/03_converters.py` | A `converter=` makes the `__init__` parameter take the converter's input type while the attribute keeps its output type. |
| `examples/04_frozen.py` | `@frozen` classes: assigning to a field is rejected. |
| `examples/05_errors_pyrefly_catches.py` | A gallery of mistakes Pyrefly flags (each line is annotated with the error it produces). |

## Learn more

- [Pyrefly attrs docs](https://pyrefly.org/en/docs/attrs/)
- [Pyrefly attrs blog post](https://pyrefly.org/blog/pyrefly-attrs/)
