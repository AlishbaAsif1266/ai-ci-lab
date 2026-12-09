def parse_orders(lines):
    orders = []
    for line in lines:
        parts = line.split(",")
        if len(parts) != 4:
            raise ValueError(f"Bad order line: {line}")
        order_id, item, qty, price = parts
        orders.append(
            {
                "id": int(order_id),
                "item": item,
                "qty": int(qty),
                "price": float(price),
            }
        )
    return orders


def order_total(order):
    return round(order["qty"] * order["price"], 2)
