"""A tiny shopping cart: the code the demo's pull requests change."""


def total(prices: list[float]) -> float:
    """The cart total, rounded to cents."""

    return round(sum(prices), 2)
