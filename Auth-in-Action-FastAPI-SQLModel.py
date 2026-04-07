from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel

app = FastAPI()

class User(SQLModel):
    username: str
    password: str

# "Base de datos" en código
db_user = [
    User(username="admin", password="admin"),
    User(username="user", password="user"),
    User(username="guest", password="guest")
]

@app.post("/login")
def login(user: User):
    for db_user_item in db_user:
        if db_user_item.username == user.username and db_user_item.password == user.password:
            return {"status": "success", "message": f"Bienvenido, {user.username}!"}

    raise HTTPException(status_code=401, detail="Usuario o contraseña incorrecto")
