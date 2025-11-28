from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from db.models import User
from utils.hashing import hash_password

class UserService:

    @staticmethod
    async def create_user(user_data, db: AsyncSession):
        query = select(User).where(User.email == user_data.email)
        existing_user = (await db.execute(query)).scalar_one_or_none()

        if existing_user:
            return None

        new_user = User(
            email=user_data.email,
            hashed_password=hash_password(user_data.password)
        )
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)

        return new_user
