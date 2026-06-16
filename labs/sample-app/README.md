# 샘플 앱 — Team Task Tracker (팀 할 일 관리 서비스)

> 핸드북의 **러닝 예제**를 실제로 동작하는 코드로 구현한 **공유 레퍼런스**입니다.
> Lab 02(구축) → Lab 03(운영) → Lab 04(하네스)가 모두 **이 하나의 코드베이스**를 다룹니다.

이 디렉터리는 AIDLC로 "만들어 가는 과정"의 **정답지(reference solution)** 이자,
하네스 실습의 **실제 대상**입니다. Lab을 따라 직접 만들어 본 뒤 여기와 비교하거나,
Lab 03·04를 바로 실습하고 싶을 때 출발점으로 사용하세요.

---

## 빠른 시작 (Quick Start)

```bash
cd labs/sample-app

# 1) 가상환경 + 의존성
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2) 테스트 (Verification Loop) — 17개 통과해야 정상
python -m pytest

# 3) 로컬 실행
uvicorn app.main:app --reload
#  → http://localhost:8000/docs (대화형 API 문서)
#  → http://localhost:8000/health
```

운영(PostgreSQL) 스택:

```bash
docker compose up --build      # api + postgres
```

---

## 구조

```
sample-app/
├── app/
│   ├── main.py            # FastAPI 라우터 (얇게 유지)
│   ├── crud.py            # 비즈니스 규칙 (DomainError)
│   ├── notifications.py   # 마감 임박 알림 (멱등 스캔)
│   ├── models.py          # 도메인 모델: User/Task/Assignment/Notification
│   ├── schemas.py         # Pydantic 계약(스키마 불일치 방지)
│   ├── database.py        # SQLAlchemy (SQLite→PostgreSQL)
│   ├── observability.py   # 구조적 요청 로그 (Observability)
│   ├── config.py          # 환경 설정
│   └── utils.py           # naive UTC 시간 처리
├── tests/                 # pytest — 규칙별 검증 17개
├── Dockerfile             # Lab 03: 컨테이너 배포
├── docker-compose.yml     # Lab 03: api + PostgreSQL
├── .claude/settings.json  # Lab 04: 가드레일(permissions) + 검증 hook
└── CLAUDE.md              # Lab 04: 프로젝트 메모리(Context & Memory)
```

## 구현된 비즈니스 규칙 (Inception 산출물 → 코드)

| 규칙 | 구현 위치 | 검증 테스트 |
|---|---|---|
| 마감일은 과거일 수 없다 | `crud.create_task` / `update_task` | `tests/test_tasks.py` |
| 한 할 일에 담당자는 1명 (재배정=교체) | `crud.assign_task` | `tests/test_assignments.py` |
| 마감 N시간 전 알림 + 스캔 멱등성 | `notifications.scan_due_soon` | `tests/test_notifications.py` |
| 이메일 중복 불가 | `crud.create_user` | `tests/test_users.py` |

## 주요 엔드포인트

| 메서드 | 경로 | 설명 |
|---|---|---|
| GET | `/health` | 헬스체크 |
| POST/GET | `/users`, `/users/{id}` | 사용자 |
| POST/GET/PATCH | `/tasks`, `/tasks/{id}` | 할 일 (status 필터 지원) |
| PUT/DELETE | `/tasks/{id}/assignee` | 담당자 배정/해제 |
| POST | `/notifications/scan?within_hours=24` | 마감 임박 스캔 |
| GET | `/notifications` | 알림 목록 |

---

## 각 Lab과의 연결

- **[Lab 02 — Construction](../lab-02-construction/README.md)**: `app/`·`tests/`를 AIDLC로 만들어 가는 과정. 이 코드가 그 결과물.
- **[Lab 03 — Operations](../lab-03-operations/README.md)**: `Dockerfile`·`docker-compose.yml`·`observability.py`·`/health`가 운영 산출물.
- **[Lab 04 — Harness](../lab-04-harness/README.md)**: `.claude/settings.json`(가드레일+검증 hook)와 `CLAUDE.md`(메모리)가 커스텀 하네스.

> ⚠️ 이 앱은 **방법론·하네스 학습용**입니다. 인증/권한, 실제 알림 발송 등은 의도적으로
> 비워 뒀습니다 — **[확장 과제(EXERCISES.md)](EXERCISES.md)** 로 직접 AIDLC를 돌려 추가해 보세요.
> (페이지네이션은 *worked example* 로 이미 구현되어 흐름을 보여줍니다.)

← [labs 개요는 핸드북 README 참고](../../README.md)
