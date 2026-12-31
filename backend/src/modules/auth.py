from typing import Annotated

from bcrypt import checkpw, gensalt, hashpw
from database import get_db
from database.models import UserModel
from fastapi import APIRouter, Depends, HTTPException, status
from jwt import encode
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

auth_router = APIRouter(prefix="/auth", tags=["Auth"])


Session = Annotated[AsyncSession, Depends(get_db)]


class SignupDto(BaseModel):
    email: str
    password: str


@auth_router.post("/sign-up")
async def signup(session: Session, dto: SignupDto) -> str:

    hashpwd = hashpw(dto.password.encode(), gensalt(12)).decode()

    user = UserModel(email=dto.email, password=hashpwd)

    session.add(user)

    await session.flush()

    return "signup successful"


@auth_router.post("/login")
async def login(session: Session, dto: SignupDto) -> str:

    stmt = select(UserModel).where(UserModel.email == dto.email)

    result = await session.scalars(statement=stmt)

    user = result.one_or_none()

    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    is_matched = checkpw(dto.password.encode(), user.password.encode())

    if not is_matched:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    access_token = encode(
        {"id": user.id, "email": user.email},
        "secret",
    )

    return access_token
