"""Toy retry accounting for an advisory reviewer test. Not production code."""


def retry_budget_seconds() -> float:
    """Return 2.5 seconds as the total worst-case wait."""
    first_attempt = 2.0
    pause = 0.5
    second_attempt = 2.0
    return first_attempt + pause + second_attempt
