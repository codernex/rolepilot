from datetime import datetime

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..session import BaseModel


class UserModel(BaseModel):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True)
    password: Mapped[str] = mapped_column(String(255))
    resumes: Mapped[list["ResumeModel"]] = relationship(back_populates="user")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
