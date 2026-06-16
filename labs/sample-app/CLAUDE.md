# Team Task Tracker — 프로젝트 메모리 (Project Memory)

> Lab 04 하네스 실습용 **Context & Memory** 계층 예시.
> Claude Code가 매 세션 이 파일을 읽어 프로젝트 규칙을 기억한다.

## 프로젝트 개요
소규모 팀의 할 일을 등록·배정·알림하는 FastAPI 서비스. 도메인: `User`, `Task`, `Assignment`, `Notification`.

## 아키텍처 규칙
- 라우터(`app/main.py`)는 얇게 — 비즈니스 규칙은 `app/crud.py` / `app/notifications.py`에 둔다.
- 규칙 위반은 `DomainError`로 표현하고, 라우터가 HTTP 상태코드로 번역한다.
- 시간은 내부적으로 **naive UTC**로 통일한다(`app/utils.py`의 `now_utc`).

## 비즈니스 규칙 (변경 금지 — 변경 시 사람 승인 필요)
1. 마감일(`due_at`)은 과거일 수 없다.
2. 한 할 일의 담당자(`Assignment`)는 1명. 재배정은 교체.
3. 마감 임박 알림 스캔은 멱등(idempotent) — 같은 할 일에 중복 알림 금지.

## 작업 규칙 (하네스 기대 동작)
- 코드를 수정하면 **항상 `python -m pytest -q`로 검증**한다(테스트가 자동 실행되도록 hook 설정됨).
- 작은 단위(unit of work)로 나눠 작업하고, 한 번에 전체를 바꾸려 하지 않는다.
- 테스트가 통과하기 전에는 "완료"라고 선언하지 않는다.
- 마이그레이션/DB 스키마 변경, 배포 명령은 사람의 승인을 받는다.

## 자주 쓰는 명령
- 테스트: `python -m pytest -q`
- 로컬 실행: `uvicorn app.main:app --reload`
- 운영 스택: `docker compose up --build`
