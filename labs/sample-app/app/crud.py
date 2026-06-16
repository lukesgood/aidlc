"""비즈니스 로직 (Business Rules).

규칙 위반은 도메인 예외(DomainError)로 표현하고, 라우터가 HTTP로 번역한다.
이렇게 분리하면 규칙을 라우팅과 무관하게 단위 테스트(Verification Loop)할 수 있다.
"""
from __future__ import annotations

from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models, schemas
from .utils import now_utc


class DomainError(Exception):
    """비즈니스 규칙 위반. status_code와 함께 메시지를 전달한다."""

    def __init__(self, message: str, status_code: int = 400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


# ---------- User ----------
def create_user(db: Session, payload: schemas.UserCreate) -> models.User:
    exists = db.scalar(select(models.User).where(models.User.email == payload.email))
    if exists:
        raise DomainError("이미 등록된 이메일입니다.", status_code=409)
    user = models.User(name=payload.name, email=str(payload.email))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user(db: Session, user_id: int) -> models.User:
    user = db.get(models.User, user_id)
    if not user:
        raise DomainError("사용자를 찾을 수 없습니다.", status_code=404)
    return user


def list_users(db: Session, limit: int = 50, offset: int = 0) -> List[models.User]:
    stmt = select(models.User).order_by(models.User.id).limit(limit).offset(offset)
    return list(db.scalars(stmt))


# ---------- Task ----------
def create_task(db: Session, payload: schemas.TaskCreate) -> models.Task:
    # created_by 사용자 존재 검증
    get_user(db, payload.created_by)
    # 규칙: 마감일은 과거일 수 없다.
    if payload.due_at is not None and payload.due_at < now_utc():
        raise DomainError("마감일은 과거일 수 없습니다.")
    task = models.Task(
        title=payload.title,
        description=payload.description,
        priority=payload.priority,
        due_at=payload.due_at,
        created_by=payload.created_by,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, task_id: int) -> models.Task:
    task = db.get(models.Task, task_id)
    if not task:
        raise DomainError("할 일을 찾을 수 없습니다.", status_code=404)
    return task


def list_tasks(
    db: Session,
    status: Optional[models.TaskStatus] = None,
    limit: int = 50,
    offset: int = 0,
) -> List[models.Task]:
    stmt = select(models.Task).order_by(models.Task.id)
    if status is not None:
        stmt = stmt.where(models.Task.status == status)
    stmt = stmt.limit(limit).offset(offset)
    return list(db.scalars(stmt))


def update_task(db: Session, task_id: int, payload: schemas.TaskUpdate) -> models.Task:
    task = get_task(db, task_id)
    data = payload.model_dump(exclude_unset=True)
    if "due_at" in data and data["due_at"] is not None and data["due_at"] < now_utc():
        raise DomainError("마감일은 과거일 수 없습니다.")
    for key, value in data.items():
        setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return task


# ---------- Assignment ----------
def assign_task(db: Session, task_id: int, user_id: int) -> models.Assignment:
    task = get_task(db, task_id)
    get_user(db, user_id)  # 담당자 존재 검증
    # 규칙: 한 할 일에 담당자는 1명 → 기존 배정이 있으면 교체.
    if task.assignment is not None:
        task.assignment.user_id = user_id
        task.assignment.assigned_at = now_utc()
        db.commit()
        db.refresh(task.assignment)
        return task.assignment
    assignment = models.Assignment(task_id=task_id, user_id=user_id)
    db.add(assignment)
    db.commit()
    db.refresh(assignment)
    return assignment


def unassign_task(db: Session, task_id: int) -> None:
    task = get_task(db, task_id)
    if task.assignment is None:
        raise DomainError("배정된 담당자가 없습니다.", status_code=404)
    db.delete(task.assignment)
    db.commit()
