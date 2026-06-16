# Lab 02 — Construction 실습: Mob Construction으로 설계·코드·테스트

> 승인된 요구사항을 받아, **설계 → 도메인 모델 → 코드 → 통과하는 테스트** 까지 만들어 봅니다. 핵심 훈련: AI가 한 번에 다 짓지 못하게 하고, **유닛마다 검증 루프(verification loop)** 를 강제하는 것.

관련 모듈: [../../handbook/03-construction.md](../../handbook/03-construction.md)

> 📦 **레퍼런스 코드**: 이 Lab의 결과물은 실제 동작하는 코드로 [`../sample-app/`](../sample-app/README.md)에 있습니다(테스트 17개 통과). 직접 만든 뒤 비교하거나, 막힐 때 정답지로 참고하세요.

---

## 사전 요구사항

- **Lab 01 완료** — 요구사항 산출물이 `aidlc-docs/requirements/` 에 존재해야 함.
- Claude Code 설치, 프로젝트 `CLAUDE.md` 에 AIDLC 룰 설치됨(`awslabs/aidlc-workflows`, MIT-0).
- Python + FastAPI 환경, `pytest` 설치.
- 예제 도메인: **Team Task Tracker (팀 할 일 관리 서비스)** — Task / User / Assignment / Notification.

---

## 목표 산출물

- `aidlc-docs/design/` — 논리 아키텍처 + 도메인 모델
- `aidlc-docs/implementation/` — 유닛별 구현 노트(결정 근거 포함)
- 실제 코드 (`src/`)
- **통과하는 테스트** (`tests/`)

---

## 단계별 명령·프롬프트 예시

### 1단계 — 설계 진행
```
Using AI-DLC, 승인된 요구사항으로 설계를 진행해줘.
논리 아키텍처와 도메인 모델을 aidlc-docs/design/ 에 작성해줘.
```
AI가 `logical-architecture.md`, `domain-model.md` 를 제안한다.

### 2단계 — 아키텍처/도메인 모델 리뷰 (Mob Construction)
팀이 함께 제안을 검토한다. 확인 포인트:
- 레이어 분리(API / Service / Repository)가 명확한가?
- 도메인 관계가 맞나? 특히 **Assignment** — 한 Task에 여러 User 배정이 필요하므로 Task↔User 다대다 엔티티로 분리되어야 한다.
- Notification이 어떤 이벤트(배정/마감)에서 발생하는지 명시됐나?

기술 결정(예: SQLite로 시작 → PostgreSQL 이행)을 합의하고, **근거를 design 문서에 남겨달라**고 요청한다.

### 3단계 — 승인 게이트
설계가 합의되면 명시적으로 승인한다.
```
설계 승인. 이제 코드로 넘어가되, 한 번에 전부 구현하지 말고 유닛 단위로 진행해줘.
```

### 4단계 — 유닛 단위 구현 + 테스트
하나의 유닛 = 하나의 검증 루프. 예: "Task 생성".
```
Using AI-DLC, "Task 생성" 유닛만 TDD로 구현해줘.
먼저 실패하는 테스트를 쓰고, 통과시키고, pytest를 돌려서 결과를 보여줘.
```
통과를 확인한 뒤 다음 유닛(예: "User에게 Task 배정")으로 넘어간다.

### 5단계 — 검증 루프 자동화 (간단 hook)
편집 직후 테스트가 자동으로 돌게 만든다.
```
편집할 때마다 pytest -q 를 자동 실행하는 PostToolUse(Edit) hook을 설정해줘.
```
이러면 매번 "테스트 돌려줘"라고 말하지 않아도 성급한 완료 선언이 차단된다.

---

## 예상 결과

```
aidlc-docs/
  design/
    logical-architecture.md
    domain-model.md          # User/Task/Assignment/Notification
  implementation/
    task-create.md
    task-assign.md
src/
  models.py
  services.py
  repositories.py
tests/
  test_task_create.py
  test_task_assign.py
```

---

## 검증 방법

1. 테스트가 통과하는지 확인:
   ```
   pytest -q
   ```
   모든 테스트 `passed` 여야 함.
2. design / implementation 산출물이 실제로 생성됐는지 확인.
3. 단계 게이트 체크리스트로 마무리: [../../checklists/phase-gate-checklists.md](../../checklists/phase-gate-checklists.md)

---

## 트러블슈팅

**AI가 전부를 한 번에 구현하려 한다 (one-shotting overreach)**
- 중단하고 명시적으로 쪼갠다: `한 번에 한 유닛만. 지금은 "Task 생성"만 구현하고 멈춰.`
- 거대한 변경이 이미 생겼다면 되돌리고, 유닛 목록을 먼저 만들게 한 뒤 하나씩 진행.

**테스트 없이 "다 됐습니다"라고 선언한다 (victory declaration bias)**
- 증거를 요구한다: `pytest 출력을 그대로 붙여줘. 통과를 못 보면 완료가 아니야.`
- 5단계 hook을 걸어 편집 직후 테스트가 강제로 돌게 한다.

**테스트가 실패한다**
- 한 번에 고치지 말고 실패 메시지를 그대로 보여주게 한 뒤, 가장 작은 단위로 수정·재실행하는 검증 루프를 반복.
- 도메인 모델 가정이 틀렸는지 의심되면 2단계로 돌아가 design 문서를 다시 합의한다.
