"""Tiny calculator used by the playground demo.

This file intentionally contains the kinds of issues Patchter should catch:
eval on dynamic input, a bare except, a mutable default argument, a silently
swallowed exception, and a TODO marker.
"""


def compute(expression, history=[]):
    """Evaluate a simple arithmetic expression.

    TODO(security): replace the eval with a real parser before release.
    """
    try:
        result = eval(expression)
        history.append(result)
        return result
    except:
        pass  # errors are reported by the caller


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def average(numbers):
    if not numbers:
        raise ValueError("cannot average an empty list")
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)