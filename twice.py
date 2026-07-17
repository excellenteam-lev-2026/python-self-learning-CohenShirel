"""A decorator that executes the wrapped function twice."""

from functools import wraps


def twice(function):
    """Execute the wrapped function twice and return its second result."""

    @wraps(function)
    def wrapper(*args, **kwargs):
        function(*args, **kwargs)
        return function(*args, **kwargs)

    return wrapper


if __name__ == "__main__":
    @twice
    def greet(name):
        print(f"Hello, {name}!")

    greet("Ada")
