"""FastAPI 진입점 (Application entrypoint).

라우터는 얇게 유지하고, 규칙은 crud/notifications로 위임한다.
DomainError를 HTTP 응답으로 번역하는 곳도 여기다.
"""
from __future__ import annotations

from contextlib import asynccontextmanager
from typing import List, Optional

from fastapi import Depends, FastAPI, Query
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from . import crud, models, notifications, schemas
from .database import get_db, init_db
from .observability import RequestLogMiddleware, configure_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 시작 시: 로깅(Observability) 구성 + 테이블 생성.
    configure_logging()
    init_db()
    yield


app = FastAPI(title="Team Task Tracker", version="0.1.0", lifespan=lifespan)
app.add_middleware(RequestLogMiddleware)


@app.exception_handler(crud.DomainError)
async def _domain_error_handler(_request, exc: crud.DomainError):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})


# ---------- Health (Observability) ----------
@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


# ---------- Users ----------
@app.post("/users", response_model=schemas.UserOut, status_code=201)
def create_user(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, payload)


@app.get("/users", response_model=List[schemas.UserOut])
def list_users(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    return crud.list_users(db, limit=limit, offset=offset)


@app.get("/users/{user_id}", response_model=schemas.UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return crud.get_user(db, user_id)


# ---------- Tasks ----------
@app.post("/tasks", response_model=schemas.TaskOut, status_code=201)
def create_task(payload: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, payload)


@app.get("/tasks", response_model=List[schemas.TaskOut])
def list_tasks(
    status: Optional[models.TaskStatus] = Query(default=None),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    return crud.list_tasks(db, status, limit=limit, offset=offset)


@app.get("/tasks/{task_id}", response_model=schemas.TaskOut)
def get_task(task_id: int, db: Session = Depends(get_db)):
    return crud.get_task(db, task_id)


@app.patch("/tasks/{task_id}", response_model=schemas.TaskOut)
def update_task(task_id: int, payload: schemas.TaskUpdate, db: Session = Depends(get_db)):
    return crud.update_task(db, task_id, payload)


# ---------- Assignment ----------
@app.put("/tasks/{task_id}/assignee", response_model=schemas.AssignmentOut)
def assign_task(task_id: int, payload: schemas.AssigneeIn, db: Session = Depends(get_db)):
    return crud.assign_task(db, task_id, payload.user_id)


@app.delete("/tasks/{task_id}/assignee", status_code=204)
def unassign_task(task_id: int, db: Session = Depends(get_db)):
    crud.unassign_task(db, task_id)
    return JSONResponse(status_code=204, content=None)


# ---------- Notifications ----------
@app.post("/notifications/scan", response_model=List[schemas.NotificationOut])
def scan_notifications(
    within_hours: Optional[int] = Query(default=None, ge=1),
    db: Session = Depends(get_db),
):
    return notifications.scan_due_soon(db, within_hours)


@app.get("/notifications", response_model=List[schemas.NotificationOut])
def list_notifications(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    return notifications.list_notifications(db, limit=limit, offset=offset)
