from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db
from schemas.user import UserCreate, UserRead, UserUpdate
from services.user_service import UserService
from repositories.user import UserRepository

router = APIRouter(prefix="/users", tags=["Users"])

user_service = UserService(UserRepository())


@router.get("", response_model=list[UserRead])
async def list_users(
    limit: int = 50, offset: int = 0, db: AsyncSession = Depends(get_db)
):
    return await user_service.list_users(db, limit, offset)


@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    return await user_service.get_user(db, user_id)


@router.get("/{user_id}/detailed", response_model=UserRead)
async def get_with_profile_and_orders(user_id: int, db: AsyncSession = Depends(get_db)):
    return await user_service.get_with_profile_and_orders(db, user_id)


@router.get("/email/{user_id}", response_model=UserRead)
async def get_user_by_email(user_email: str, db: AsyncSession = Depends(get_db)):
    return await user_service.get_user_by_email(db, user_email)


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(data: UserCreate, db: AsyncSession = Depends(get_db)):
    return await user_service.create_user(db, data)


@router.put("/{user_id}", response_model=UserRead)
async def update_user(
    user_id: int, data: UserUpdate, db: AsyncSession = Depends(get_db)
):
    return await user_service.update_user(
        db, user_id, data.model_dump(exclude_unset=True)
    )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
    await user_service.delete_user(db, user_id)
