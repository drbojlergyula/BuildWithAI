"""How things are shown to people."""
from app.money import gross, net_total


def masked(email: str) -> str:
    name, _, domain = email.partition("@")
    return f"{name[:1]}***@{domain}"


def order_line(order) -> dict:
    """One row of the customer's order list."""
    return {
        "id": order.id,
        "date": order.placed_on.isoformat(),
        "items": ", ".join(f"{quantity} x {product}" for product, quantity in order.items),
        "total": round(net_total(order.items) * 1.27),
        "status": order.status,
        "note": order.note,
    }


def invoice_text(order, account) -> str:
    """The invoice a customer can print."""
    total = gross(net_total(order.items))
    lines = [f"Invoice for order {order.id}", f"Customer: {account.name}"]
    lines += [f"  {quantity} x {product}" for product, quantity in order.items]
    lines.append(f"Total with VAT: {total} Ft")
    lines.append(f"Sent to: {masked(account.email)}")
    return "\n".join(lines)
