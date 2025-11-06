from typing import List, Optional
from fastapi import HTTPException
from schemas.user_schemas import UserCreate, UserUpdate, UserPatch


class UserService:
    def __init__(self):
        self.users_db: List[dict] = []
        self.counter = 1

    def create(self, user: UserCreate):
        new_user = {
            "id": self.counter,
            "username": user.username,
            "email": user.email,
            "bio": user.bio,
            "password": user.password,
        }
        self.users_db.append(new_user)
        self.counter += 1
        return new_user

    def list(self, username: Optional[str], email: Optional[str]):
        data = self.users_db
        if username:
            data = [u for u in data if u["username"] == username]
        if email:
            data = [u for u in data if u["email"] == email]
        return data

    def get(self, user_id: int):
        user = next((u for u in self.users_db if u["id"] == user_id), None)
        if not user:
            raise HTTPException(404, "User not found")
        return user

    def update(self, user_id: int, data: UserUpdate):
        user = self.get(user_id)
        user.update(data.dict())
        return user

    def patch(self, user_id: int, data: UserPatch):
        user = self.get(user_id)
        for key, value in data.dict(exclude_unset=True).items():
            user[key] = value
        return user

    def delete(self, user_id: int):
        self.users_db = [u for u in self.users_db if u["id"] != user_id]


user_service = UserService()
