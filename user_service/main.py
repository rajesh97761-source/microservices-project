from fastapi import FastAPI

app = FastAPI()

# Temporary database
users = []

@app.get("/")
def home():
    return {"message": "User Service Running"}

@app.post("/users")
def create_user(name: str):
    user = {
        "id": len(users) + 1,
        "name": name
    }
    users.append(user)
    return user

@app.get("/users")
def get_users():
    return users