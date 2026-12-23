"""Summarize review outcomes for a pull request."""

from collections import Counter
from typing import Iterable


def count_outcomes(outcomes: Iterable[str]) -> dict[str, int]:
    """Count nonblank labels, ignoring case and surrounding whitespace."""
    labels = (outcome.strip().casefold() for outcome in outcomes)
    return dict(Counter(label for label in labels if label))
