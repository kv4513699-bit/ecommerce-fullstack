import json
def save_order(order_id: str, customer: str, items: list, total: int):
    order = {
        "order_id": order_id,
        "customer": customer,
        "items": items,
        "total": total
    }
    with open(f"{order_id}.json", "w") as f:
        json.dump(order, f, indent=2)
    print(f"Order save ho gaya: {order_id}.json")
