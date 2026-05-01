from fastapi import FastAPI
import requests

app = FastAPI()

orders = []

USER_SERVICE = "http://localhost:8001"
PRODUCT_SERVICE = "http://localhost:8002"

@app.get("/")
def home():
    return {"message": "Order Service Running"}

@app.post("/orders")
def create_order(user_id: int, product_id: int):

    # Get users from User Service
    users = requests.get(f"{USER_SERVICE}/users").json()
    user = next((u for u in users if u["id"] == user_id), None)

    if not user:
        return {"error": "User not found"}

    # Get products from Product Service
    products = requests.get(f"{PRODUCT_SERVICE}/products").json()
    product = next((p for p in products if p["id"] == product_id), None)

    if not product:
        return {"error": "Product not found"}

    # Create order
    order = {
        "id": len(orders) + 1,
        "user": user,
        "product": product
    }

    orders.append(order)
    return order

@app.get("/orders")
def get_orders():
    return orders