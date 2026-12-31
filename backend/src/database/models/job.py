from datetime import datetime

from sqlalchemy import Boolean, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from ..session import BaseModel


class JobModel(BaseModel):
    __tablename__ = "jobs"
    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    job_url: Mapped[str] = mapped_column(String)
    is_applied: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
