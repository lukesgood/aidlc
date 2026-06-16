"""마감 임박 알림 (Due-soon Notification).

규칙: 마감이 N시간 이내로 임박하고 아직 done이 아닌 할 일에 알림을 생성한다.
스캔은 멱등(idempotent)하다 — 같은 할 일에 중복 알림을 만들지 않는다.
"""
from __future__ import annotations

from datetime import timedelta
from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models
from .config import settings
from .utils import now_utc


def scan_due_soon(db: Session, within_hours: int = None) -> List[models.Notification]:
    """마감 임박 할 일을 찾아 알림을 생성하고, 이번 스캔에서 새로 만든 알림 목록을 반환한다."""
    hours = settings.due_soon_hours if within_hours is None else within_hours
    now = now_utc()
    deadline = now + timedelta(hours=hours)

    # 마감일이 있고, now ~ deadline 사이이며, 아직 완료되지 않은 할 일.
    stmt = select(models.Task).where(
        models.Task.due_at.is_not(None),
        models.Task.due_at >= now,
        models.Task.due_at <= deadline,
        models.Task.status != models.TaskStatus.done,
    )
    candidates = list(db.scalars(stmt))

    created: List[models.Notification] = []
    for task in candidates:
        already = db.scalar(
            select(models.Notification).where(models.Notification.task_id == task.id)
        )
        if already:
            continue  # 멱등성: 이미 알림이 있으면 건너뛴다.
        note = models.Notification(
            task_id=task.id,
            message=f"'{task.title}' 할 일의 마감이 {hours}시간 이내로 임박했습니다.",
        )
        db.add(note)
        created.append(note)

    if created:
        db.commit()
        for note in created:
            db.refresh(note)
    return created


def list_notifications(db: Session, limit: int = 50, offset: int = 0) -> List[models.Notification]:
    stmt = (
        select(models.Notification)
        .order_by(models.Notification.created_at.desc(), models.Notification.id.desc())
        .limit(limit)
        .offset(offset)
    )
    return list(db.scalars(stmt))
