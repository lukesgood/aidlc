"""API 스키마 (Pydantic v2).

스키마는 하네스의 'schema misalignment'(스키마 불일치) 실패를 막는 계약(contract)이다.
"""
from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, field_validator

from .models import Priority, TaskStatus
from .utils import to_naive_utc


# ---------- User ----------
class UserCreate(BaseModel):
    name: str
    email: EmailStr


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    created_at: datetime


# ---------- Task ----------
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Priority = Priority.medium
    due_at: Optional[datetime] = None
    created_by: int

    @field_validator("due_at")
    @classmethod
    def _normalize_due_at(cls, v: Optional[datetime]) -> Optional[datetime]:
        return to_naive_utc(v)


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[Priority] = None
    due_at: Optional[datetime] = None

    @field_validator("due_at")
    @classmethod
    def _normalize_due_at(cls, v: Optional[datetime]) -> Optional[datetime]:
        return to_naive_utc(v)


class TaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str]
    status: TaskStatus
    priority: Priority
    due_at: Optional[datetime]
    created_by: int
    created_at: datetime


# ---------- Assignment ----------
class AssigneeIn(BaseModel):
    user_id: int


class AssignmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    task_id: int
    user_id: int
    assigned_at: datetime


# ---------- Notification ----------
class NotificationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    task_id: int
    message: str
    created_at: datetime
