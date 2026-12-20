import os
import json
import urllib.request
import urllib.error

if os.path.exists(".env"):
    with open(".env") as f:
        for line in f:
            if "=" in line:
                k, v = line.strip().split("=", 1)
                os.environ[k.strip()] = v.strip()

class ShopAIBot:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            print("API key nahi mili, demo mode me chal raha hai")
            self.has_key = False
        else:
            print("Gemini key mil gayi, asli AI chalega")
            self.has_key = True

    def ask(self, question: str):
        if not self.has_key:
            return f"Demo jawab: Tumne poocha - {question}"
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={self.api_key}"
        data = json.dumps({"contents": [{"parts": [{"text": question}]}]}).encode()
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req) as res:
                result = json.loads(res.read())
                return result["candidates"][0]["content"]["parts"][0]["text"]
        except urllib.error.HTTPError as e:
            print("Google bola:", e.read().decode()[:500])
            return "Bot se error aaya, key/model check karo"

    def ask_about_product(self, product_name: str):
        return self.ask(f"Is product ke baare me 2 line me batao: {product_name}")
