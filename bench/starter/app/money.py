"""Prices and totals. Net prices in forints per unit; VAT is 27%."""

NET_PRICES = {
    "bread": 650,
    "roll": 150,
    "cake": 890,
    "coffee": 450,
}

VAT = 1.27


def net_total(items: list) -> int:
    return sum(NET_PRICES[product] * quantity for product, quantity in items)
