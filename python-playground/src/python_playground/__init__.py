"""Small helpers shared by the playground experiments.

``greet`` intentionally mirrors ``../../greet.py`` (and the Rust port in
``rust-playground/src/lib.rs``) so the same idea can be compared across
the loose script, this package, and the Rust version.
"""


def greet(name: str) -> str:
    """Return a friendly greeting, defaulting to 'world'."""
    return f"Hello, {name.strip() or 'world'}!"


__all__ = ["greet"]
