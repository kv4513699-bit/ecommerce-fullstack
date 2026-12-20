import threading
import time
import json
import os
from shop.ai_bot import ShopAIBot

# 1. Order save karne wala kaam
def save_order():
    print("Thread-1: Order save kar raha hu...")
    time.sleep(2)
    order = {"items": [{"name": "Headphones", "price": 1499, "qty": 1}], "total": 1499}
    with open("order.json", "w") as f:
        json.dump(order, f, indent=2)
    print("Thread-1: Order save ho gaya!")

# 2. AI Bot se baat karne wala kaam
def ask_bot():
    print("Thread-2: AI Bot se pooch raha hu...")
    bot = ShopAIBot()
    jawab = bot.ask("Headphones 1500 ke andar best hai kya? 2 line me batao")
    print("Thread-2: Bot bola ->", jawab)

# Dono thread ek saath chalao
t1 = threading.Thread(target=save_order)
t2 = threading.Thread(target=ask_bot)

t1.start()
t2.start()

t1.join()
t2.join()
print("Dono kaam ho gaye, dukaan band!")
