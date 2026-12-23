from datetime import datetime
from sqlalchemy import ForeignKey, String, Text, text, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.enums import TaskPriority

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.list import List

class Task(Base):
    __tablename__ = "tasks"
    
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True
    )
    list_id: Mapped[int] = mapped_column(
        ForeignKey("lists.id", ondelete="CASCADE"),
        index=True
    )
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )
    is_completed: Mapped[bool] = mapped_column(
        default=False,
        server_default=text("false")
    )
    priority: Mapped[TaskPriority] = mapped_column(
        default=TaskPriority.LOW,
        server_default=TaskPriority.LOW.value
    )
    due_date: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    completed_at: Mapped[datetime | None] = mapped_column(
      DateTime(timezone=True), nullable=True
    )
    
    owner: Mapped["User"] = relationship(back_populates="tasks")
    list: Mapped["List"] = relationship(back_populates="tasks")