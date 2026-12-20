"""A tiny shopping cart: the code the demo's pull requests change."""


def total(prices: list[float]) -> float:
    """The cart total, rounded to cents."""

    return round(sum(prices), 2)


def discounted(total_price: float) -> float:
    """10% off orders over 100."""

    return round(total_price * 0.9, 2) if total_price > 100 else total_price
