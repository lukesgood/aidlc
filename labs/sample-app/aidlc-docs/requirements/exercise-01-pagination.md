# 요구사항 — 목록 페이지네이션 (Exercise 01)

> 📂 이 파일은 AIDLC **Inception** 산출물의 예시입니다. `Using AI-DLC, ...` 로 진행하면
> AI가 이런 형태의 요구사항 문서를 `aidlc-docs/requirements/`에 남깁니다.
> ("대화가 아니라 산출물로 일한다" — 핸드북 [01. 기초](../../../../handbook/01-foundations.md) 참고)

## 비즈니스 의도 (Intent)
"할 일과 사용자가 많아지면 목록 응답이 너무 커진다. 한 번에 일부만 받아오고 다음 페이지를 이어 받고 싶다."

## Mob Elaboration — AI가 던진 질문과 합의된 답

| AI의 질문 | 합의 |
|---|---|
| 페이지네이션 방식? (offset 기반 vs cursor 기반) | **offset 기반** (실습 단순화. 대규모는 cursor 권장 — 별도 과제) |
| 기본/최대 페이지 크기? | 기본 `limit=50`, 최대 `200` |
| 기존 API 호환은? | **하위 호환 필수** — 파라미터 없으면 기존처럼 동작 |
| 총 개수(total)도 반환? | 이번 범위에서는 **미포함** (응답은 그대로 배열). 필요 시 후속 과제 |

## 수용 기준 (Acceptance Criteria)
- [x] `GET /tasks`, `/users`, `/notifications`에 `limit`, `offset` 쿼리 지원
- [x] `limit` 미지정 시 기본 50, 최대 200 초과 시 `422`
- [x] `offset` 음수면 `422`
- [x] 파라미터 없이 호출하면 기존 동작과 동일(하위 호환)
- [x] 각 기준에 대응하는 테스트 존재(`tests/test_pagination.py`)

## 작업 단위 (Units of Work)
1. `crud.list_users/list_tasks` + `notifications.list_notifications`에 `limit/offset` 추가
2. 라우터에 `Query(ge/le)` 검증 추가
3. 테스트 작성 → `pytest` 통과
