from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="User Management API")

class User(BaseModel):
    name: str
    email: str
    age: Optional[int] = None

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None

fake_db = {}
counter = 0

@app.post("/users/", status_code=201)
def create_user(user: User):
    global counter
    for existing_user in fake_db.values():
        if existing_user["email"] == user.email:
            raise HTTPException(status_code=400, detail="Email already registered")
    counter += 1
    user_id = counter
    user_data = user.dict()
    fake_db[user_id] = user_data
    return {"id": user_id, **user_data}

@app.get("/users/")
def get_users():
    return [{"id": uid, **u} for uid, u in fake_db.items()]

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in fake_db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **fake_db[user_id]}

@app.put("/users/{user_id}")
def update_user(user_id: int, user_update: UserUpdate):
    if user_id not in fake_db:
        raise HTTPException(status_code=404, detail="User not found")
    stored_user = fake_db[user_id]
    update_data = user_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        stored_user[key] = value
    fake_db[user_id] = stored_user
    return {"id": user_id, **stored_user}

@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if user_id not in fake_db:
        raise HTTPException(status_code=404, detail="User not found")
    del fake_db[user_id]
    return None
