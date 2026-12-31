from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..session import BaseModel


class ResumeModel(BaseModel):
    __tablename__ = "resumes"
    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    url: Mapped[str] = mapped_column(String)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
    )
    user: Mapped["UserModel"] = relationship(back_populates="resumes")
    resume_id: Mapped[int] = mapped_column(ForeignKey("resumes.id", ondelete="CASCADE"))
