products = [
    {"id": 1, "name": "Headphones", "price": 1499, "stock": 10},
    {"id": 2, "name": "Mouse", "price": 599, "stock": 0},
    {"id": 3, "name": "Keyboard", "price": 999, "stock": 5},
]

for p in products:
    if p["stock"] > 0:
        print(p["id"], p["name"], "Rs.", p["price"], "- Available")
    else:
        print(p["id"], p["name"], "Rs.", p["price"], "- Out of Stock")
