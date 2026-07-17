"""Decorators for type checking, surprise output, and double execution."""

from functools import wraps


class TypeCheckError(TypeError):
    """Raised when a decorated function receives the wrong argument type."""


def type_check(expected_type):
    """Return a decorator that validates the single argument type."""

    def decorator(function):
        @wraps(function)
        def wrapper(argument):
            if not isinstance(argument, expected_type):
                raise TypeCheckError(
                    f"Expected {expected_type.__name__}, got {type(argument).__name__}."
                )
            return function(argument)

        return wrapper

    return decorator


if __name__ == "__main__":
    @type_check(int)
    def double_value(number):
        return number * 2

    print(double_value(4))

    try:
        double_value("four")
    except TypeCheckError as error:
        print(error)
