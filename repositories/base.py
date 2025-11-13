from typing import Any, Dict, Generic, Optional, Sequence, Type, TypeVar
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeMeta

# !TODO: improve by defining a base model which inherit by all other db models

ModelType = TypeVar("ModelType", bound=DeclarativeMeta)


class BaseRepository(Generic[ModelType]):
    def __init__(self, model: Type[ModelType]):
        self.model = model

    async def get(self, db: AsyncSession, id: Any) -> Optional[ModelType]:
        result = await db.execute(select(self.model).where(self.model.id == id))
        return result.scalars().first()

    async def list(
        self, db: AsyncSession, limit: int = 5, offset: int = 0
    ) -> Sequence[ModelType]:
        result = await db.execute(select(self.model).limit(limit).offset(offset))
        return result.scalars().all()

    async def create(self, db: AsyncSession, data: Dict[str, Any]) -> ModelType:
        filtered_data = {k: v for k, v in data.items() if v is not None}
        obj: ModelType = self.model(**filtered_data)
        db.add(obj)
        await db.commit()
        await db.refresh(obj)
        return obj

    async def update(
        self, db: AsyncSession, obj: ModelType, data: Dict[str, Any]
    ) -> ModelType:
        filtered_data = {k: v for k, v in data.items() if v is not None}
        for key, value in filtered_data.items():
            setattr(obj, key, value)
        db.add(obj)
        await db.commit()
        await db.refresh(obj)
        return obj

    async def delete(self, db: AsyncSession, id: Any) -> None:
        await db.execute(delete(self.model).where(self.model.id == id))
        await db.commit()
