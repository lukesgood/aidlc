"""도메인 모델 (Domain Models).

Inception에서 도출한 객체: User, Task, Assignment, Notification.
"""
from __future__ import annotations

import enum

from sqlalchemy import (
    Column,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from .database import Base
from .utils import now_utc


class TaskStatus(str, enum.Enum):
    todo = "todo"
    doing = "doing"
    done = "done"


class Priority(str, enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    created_at = Column(DateTime, default=now_utc, nullable=False)


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(Enum(TaskStatus), default=TaskStatus.todo, nullable=False)
    priority = Column(Enum(Priority), default=Priority.medium, nullable=False)
    due_at = Column(DateTime, nullable=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=now_utc, nullable=False)

    # 비즈니스 규칙: 한 할 일에 담당자는 1명 → assignment는 1:1 (unique task_id).
    assignment = relationship(
        "Assignment", uselist=False, back_populates="task", cascade="all, delete-orphan"
    )


class Assignment(Base):
    __tablename__ = "assignments"
    __table_args__ = (UniqueConstraint("task_id", name="uq_assignment_task"),)

    id = Column(Integer, primary_key=True)
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_at = Column(DateTime, default=now_utc, nullable=False)

    task = relationship("Task", back_populates="assignment")
    user = relationship("User")


class Notification(Base):
    """마감 임박 알림. 같은 할 일에 중복 알림을 막기 위해 task_id를 unique로 둔다(스캔 멱등성)."""

    __tablename__ = "notifications"
    __table_args__ = (UniqueConstraint("task_id", name="uq_notification_task"),)

    id = Column(Integer, primary_key=True)
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=False)
    message = Column(String(300), nullable=False)
    created_at = Column(DateTime, default=now_utc, nullable=False)
