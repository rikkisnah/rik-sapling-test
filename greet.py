def greet(name: str) -> str:
    """Return a friendly greeting, defaulting to 'world'."""
    return f"Hello, {name.strip() or 'world'}!"
