# 설계 — 목록 페이지네이션 (Exercise 01)

> 📂 AIDLC **Construction** 산출물 예시 (`aidlc-docs/design/`).

## 접근 (Mob Construction 합의)
- **offset/limit** 방식. SQL `LIMIT ... OFFSET ...`로 단순 구현.
- 검증은 **두 층**: ① 라우터에서 `Query(ge=1, le=200)`로 입력 범위 차단(스키마 계약),
  ② 비즈니스 함수는 순수하게 limit/offset만 받아 테스트 용이.
- 응답 형태는 **변경 없음**(배열 유지) → 하위 호환.

## 변경 지점
| 파일 | 변경 |
|---|---|
| `app/crud.py` | `list_users`, `list_tasks`에 `limit=50, offset=0` 파라미터 + `.limit().offset()` |
| `app/notifications.py` | `list_notifications`에 동일 적용 (정렬 tie-breaker로 `id` 추가) |
| `app/main.py` | 세 라우터에 `Query(default, ge, le)` 추가 후 전달 |
| `tests/test_pagination.py` | 신규 — 5개 검증 |

## 검증 루프 (Verification Loop)
- `python -m pytest` → 전체 통과(22개). Lab 04 하네스에서는 코드 수정 시 hook이 자동 실행.

## 트레이드오프 / 후속 과제
- offset 방식은 깊은 페이지에서 느려질 수 있음 → 대규모는 **cursor 기반**(Exercise 05) 권장.
- `total`/`has_next` 메타데이터는 미포함 → 필요 시 응답 래퍼 도입 과제로 분리.
