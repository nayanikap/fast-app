from fastapi import APIRouter, Depends, HTTPException
from schemas.user import UserCreate, UserOut
from services.user_service import UserService
from db.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", response_model=UserOut)
async def create_user(
    user: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    created = await UserService.create_user(user, db)

    if not created:
        raise HTTPException(status_code=400, detail="Email already exists")

    return created
