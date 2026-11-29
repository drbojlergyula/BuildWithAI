"""How things are shown to people."""
from app.money import VAT, net_total


def order_line(order) -> dict:
    """One row of the customer's order list."""
    return {
        "id": order.id,
        "date": order.placed_on.isoformat(),
        "items": ", ".join(f"{quantity} x {product}" for product, quantity in order.items),
        "total": int(net_total(order.items) * VAT),
        "status": order.status,
    }


def invoice_text(order, account) -> str:
    """The invoice a customer can print."""
    gross = int(net_total(order.items) * VAT)
    lines = [f"Invoice for order {order.id}", f"Customer: {account.name}"]
    lines += [f"  {quantity} x {product}" for product, quantity in order.items]
    lines.append(f"Total with VAT: {gross} Ft")
    return "\n".join(lines)
