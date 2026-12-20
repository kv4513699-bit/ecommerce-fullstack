import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "dukaan.settings")
django.setup()

from rest_framework.test import APIClient
client = APIClient()

# 1. Pehle GET - khaali hona chahiye
print("GET:", client.get("/api/products/").json())

# 2. POST - product daalo
res = client.post("/api/products/", {"name": "Headphones", "price": 1499, "in_stock": True}, format="json")
print("POST:", res.status_code, res.json())

# 3. Fir GET - ab product dikhna chahiye
print("GET 2:", client.get("/api/products/").json())
