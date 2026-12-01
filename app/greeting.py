def greeting(name: str) -> str:
    """Return a friendly greeting for a non-empty name."""
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must not be empty")
    return f"Hello, {cleaned}!"
