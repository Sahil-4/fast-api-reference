import os
import asyncio
from fastapi import FastAPI, Depends, UploadFile, File, HTTPException, status
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import List, Optional

UPLOAD_DIR = "uploads"

# Ensure folder exists
os.makedirs(UPLOAD_DIR, exist_ok=True)


app = FastAPI(title="FastAPI Reference Template")

# ------------------------------
# Pydantic Models (Schemas)
# ------------------------------


class UserBase(BaseModel):
    username: str = Field(..., description="Unique username", examples=["john_doe"])
    email: str = Field(..., description="User email", examples=["john@example.com"])
    bio: Optional[str] = Field(
        None, description="Short user bio", examples=["Software Engineer"]
    )


class UserCreate(UserBase):
    password: str = Field(..., description="Raw password", examples=["strong-password"])


class UserUpdate(UserBase):
    password: str = Field(..., description="New password", examples=["newpassword123"])


class UserPatch(BaseModel):
    username: Optional[str] = Field(None, examples=["new_username"])
    email: Optional[str] = Field(None, examples=["newemail@example.com"])
    bio: Optional[str] = Field(None, examples=["New bio"])
    password: Optional[str] = Field(None, examples=["new-pass"])


class UserResponse(UserBase):
    id: int


# ------------------------------
# In-memory Database Simulation
# (Replace later with SQLAlchemy or MongoDB)
# ------------------------------
users_db: List[dict] = []
user_id_counter = 1


# ------------------------------
# Root Route
# ------------------------------
@app.get("/")
def root():
    return {"message": "FastAPI Reference Ready ✅"}


# ------------------------------
# Async Route Example
# ------------------------------
@app.get("/wait")
async def wait():
    await asyncio.sleep(2)
    return {"status": "done"}


# ------------------------------
# Dependency Example (token)
# ------------------------------
def get_token():
    return "secure_token"


@app.get("/secure", summary="Example of Depends Injection")
def secure_route(token=Depends(get_token)):
    return {"token_used": token}


# ------------------------------
# CRUD Routes
# ------------------------------


@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    global user_id_counter

    new_user = {
        "id": user_id_counter,
        "username": user.username,
        "email": user.email,
        "bio": user.bio,
        "password": user.password,  # Normally hashed!
    }

    users_db.append(new_user)
    user_id_counter += 1
    return new_user


@app.get("/users", response_model=List[UserResponse])
def list_users(username: Optional[str] = None, email: Optional[str] = None):
    """
    Basic filtering using query params.
    GET /users?username=john
    """
    results = users_db

    if username:
        results = [u for u in results if u["username"] == username]

    if email:
        results = [u for u in results if u["email"] == email]

    return results


@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(404, "User not found")
    return user


@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_data: UserUpdate):
    """
    PUT replaces the full object.
    """
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(404, "User not found")

    user.update(user_data.dict())
    return user


@app.patch("/users/{user_id}", response_model=UserResponse)
def patch_user(user_id: int, updates: UserPatch):
    """
    PATCH updates only provided fields.
    """
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(404, "User not found")

    for key, value in updates.dict(exclude_unset=True).items():
        user[key] = value

    return user


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    global users_db
    users_db = [u for u in users_db if u["id"] != user_id]
    return


# ------------------------------
# File Upload
# ------------------------------
@app.post("/upload-file")
async def upload_file(file: UploadFile = File(...)):
    filepath = f"{UPLOAD_DIR}/{file.filename}"

    # Save file in chunks (efficient for large files)
    with open(filepath, "wb") as buffer:
        while True:
            chunk = await file.read(1024 * 1024)  # 1MB chunk
            if not chunk:
                break
            buffer.write(chunk)

    return {
        "filename": file.filename,
        "filepath": filepath,
        "content_type": file.content_type,
    }


# ------------------------------
# Serve Uploaded Files
# ------------------------------
@app.get("/uploads/{filename}")
def get_file(filename: str):
    path = f"{UPLOAD_DIR}/{filename}"
    print(path)
    if not os.path.exists(path):
        raise HTTPException(404, "File not found")
    return FileResponse(path)
