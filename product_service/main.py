from fastapi import FastAPI

app = FastAPI()

products = []

@app.get("/")
def home():
    return {"message": "Product Service Running"}

@app.post("/products")
def create_product(name: str, price: int):
    product = {
        "id": len(products) + 1,
        "name": name,
        "price": price
    }
    products.append(product)
    return product

@app.get("/products")
def get_products():
    return products