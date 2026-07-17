"""A decorator that replaces the wrapped function with a surprise message."""

from functools import wraps


def surprise(function):
    """Replace the wrapped function with a surprise message."""

    @wraps(function)
    def wrapper(*args, **kwargs):
        print("surprise!")
        return None

    return wrapper


if __name__ == "__main__":
    @surprise
    def greet(name):
        print(f"Hello, {name}!")

    greet("Ada")
