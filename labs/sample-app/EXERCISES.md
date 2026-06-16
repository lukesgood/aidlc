# 확장 과제 (Extension Exercises)

> 샘플 앱(Team Task Tracker)을 출발점으로, **AIDLC 한 사이클(Bolt)** 을 직접 돌려 보는 과제 모음입니다.
> 각 과제는 "기능 추가"가 아니라 **방법론·하네스 훈련**이 목적입니다.

## 과제 진행 방법 (권장 루프)

각 과제를 다음 **AIDLC 미니 사이클**로 진행하세요. Claude Code에서:

1. **Inception** — `Using AI-DLC, <과제 의도>. 먼저 요구사항을 정리해줘.`
   → AI의 질문에 답하고 수용 기준을 합의 → `aidlc-docs/requirements/`에 저장.
2. **Construction** — `Using AI-DLC, 승인된 요구사항으로 설계하고, 작은 단위로 구현·테스트해줘.`
   → 유닛마다 `pytest`로 검증(Verification Loop). 한 번에 다 짓지 못하게 막기.
3. **검증 게이트** — [phase-gate 체크리스트](../../checklists/phase-gate-checklists.md)로 자기 점검.

> 💡 Lab 04의 하네스를 켜두면(`.claude/settings.json`) 코드 수정 시 테스트가 자동 실행되어
> "victory declaration"(검증 없이 완료 선언)을 막아 줍니다.

---

## ✅ Exercise 01 — 목록 페이지네이션 (worked example, 구현 완료)

이 과제는 **정답 흐름을 끝까지 보여주는 예시**입니다. 산출물과 코드가 모두 들어 있습니다.

- **의도**: 목록이 커져도 `limit`/`offset`으로 잘라 받기.
- **산출물(예시)**: [requirements](aidlc-docs/requirements/exercise-01-pagination.md) · [design](aidlc-docs/design/exercise-01-pagination.md)
- **구현**: `app/crud.py`, `app/notifications.py`, `app/main.py`
- **검증**: `tests/test_pagination.py` (5개) — `python -m pytest`로 22개 전체 통과
- **직접 해보기**: 위 산출물을 지우고 `Using AI-DLC, ...`로 처음부터 재현해 보세요. 결과를 코드와 비교.

```bash
# 동작 확인
uvicorn app.main:app --reload &
curl "http://localhost:8000/tasks?limit=2&offset=0"
```

---

## 🧩 Exercise 02 — 인증·인가 (Authentication & Authorization) 🔥

- **의도**: 사용자가 로그인하고, 본인이 만든 할 일만 수정/삭제할 수 있어야 한다.
- **수용 기준(예시, 직접 정제)**:
  - [ ] 토큰 기반 인증(예: 간단한 API 키 또는 JWT) 도입
  - [ ] `created_by != 현재 사용자`면 `403`
  - [ ] 인증 없는 보호 엔드포인트는 `401`
- **연습 포인트**: **Guardrails** — 권한 경계를 코드와 하네스 양쪽에서 어떻게 표현하나.
- **주의**: 시크릿(키)은 코드/리포에 넣지 말고 환경변수로. (`.env`는 `.gitignore` 처리됨)

## 🧩 Exercise 03 — 실제 알림 발송 (Notification Delivery) 🔥

- **의도**: `scan_due_soon`이 만든 알림을 실제 채널(이메일/웹훅 등)로 보낸다.
- **수용 기준(예시)**:
  - [ ] 발송 어댑터 인터페이스 분리(테스트에서는 가짜(fake) 어댑터 주입)
  - [ ] 발송 성공/실패가 로그(Observability)에 구조적으로 남는다
  - [ ] 외부 호출은 재시도/타임아웃을 가진다
- **연습 포인트**: **Tool Orchestration + Observability** — 외부 의존성을 어떻게 격리·관측하나.

## 🧩 Exercise 04 — 할 일 코멘트/활동 로그 (Comments & Activity) 🔰🔥

- **의도**: 할 일에 코멘트를 달고, 상태 변경 이력을 남긴다.
- **수용 기준(예시)**:
  - [ ] `Comment` 모델 + 엔드포인트
  - [ ] 상태 변경 시 활동 로그 자동 기록
  - [ ] 페이지네이션(Exercise 01) 재사용
- **연습 포인트**: **Context & Memory** — 새 도메인 객체를 기존 모델/규칙과 일관되게 확장하기.

## 🧩 Exercise 05 — 커서 기반 페이지네이션 (Cursor Pagination) 🔥

- **의도**: offset의 깊은-페이지 성능 문제를 커서 방식으로 개선.
- **수용 기준(예시)**:
  - [ ] `created_at,id` 기준 커서 토큰 발급/해석
  - [ ] 응답에 `next_cursor` 포함
  - [ ] 기존 offset API와 공존 또는 마이그레이션 전략 문서화
- **연습 포인트**: **검증 게이트** — 하위 호환과 마이그레이션을 어떻게 승인 가능한 단위로 쪼개나.

---

## 제출/회고 체크 (각 과제 후)

- [ ] `aidlc-docs/`에 요구사항·설계 산출물이 남았는가? (대화가 아니라 산출물)
- [ ] 각 수용 기준에 대응하는 테스트가 있고 `pytest`가 통과하는가?
- [ ] [harness-readiness 체크리스트](../../checklists/harness-readiness.md)의 해당 계층을 점검했는가?
- [ ] AI가 한 번에 다 짓지 않고 작은 유닛으로 진행했는가? (one-shotting 방지)

← [샘플 앱 README](README.md) · [핸드북 README](../../README.md)
