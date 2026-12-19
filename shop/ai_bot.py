import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except:
    pass

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

class ShopAIBot:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if OpenAI and self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None
            print("API key nahi mili, demo mode me chal raha hai")

    def ask(self, question: str):
        if not self.client:
            return f"Demo jawab: Tumne poocha - {question}"
        response = self.client.responses.create(
            model="gpt-4o-mini",
            input=question
        )
        return response.output_text

    def ask_about_product(self, product_name: str):
        q = f"Is product ke baare me 2 line me batao: {product_name}"
        return self.ask(q)
