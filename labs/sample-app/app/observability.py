"""관측 가능성 (Observability).

요청마다 구조적 로그(JSON)를 남겨 에이전트/운영자가 무슨 일이 일어났는지 추적할 수 있게 한다.
하네스 5계층 중 Observability 계층의 애플리케이션 측 구현 예시.
"""
from __future__ import annotations

import json
import logging
import sys
import time

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

from .config import settings

logger = logging.getLogger("task_tracker")


def configure_logging() -> None:
    handler = logging.StreamHandler(sys.stdout)
    if settings.json_logs:
        handler.setFormatter(logging.Formatter("%(message)s"))
    else:
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.handlers = [handler]
    logger.setLevel(logging.INFO)
    logger.propagate = False


class RequestLogMiddleware(BaseHTTPMiddleware):
    """각 요청의 method, path, status, 소요시간(ms)을 구조적으로 기록."""

    async def dispatch(self, request: Request, call_next):
        start = time.perf_counter()
        response = await call_next(request)
        duration_ms = round((time.perf_counter() - start) * 1000, 2)
        record = {
            "event": "http_request",
            "method": request.method,
            "path": request.url.path,
            "status": response.status_code,
            "duration_ms": duration_ms,
        }
        logger.info(json.dumps(record, ensure_ascii=False) if settings.json_logs else record)
        return response
