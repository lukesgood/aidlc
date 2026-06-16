# 03. Construction — 설계에서 검증된 코드까지

> Inception에서 다듬은 요구사항을 받아, **검증된 코드(verified code)** 까지 끌고 내려오는 단계입니다. 핵심은 "AI가 한 번에 다 만들게 두지 않는다"입니다.

---

## 🎯 학습 목표

- 🔰입문 — Construction의 흐름(논리 아키텍처 → 도메인 모델 → 코드 → 테스트)을 설명할 수 있다.
- 🔰입문 — **Mob Construction(몹 컨스트럭션)** 에서 팀이 무엇을 명확히 하는지 안다.
- 🔥심화 — **Tool Orchestration(도구 오케스트레이션)** 과 **Verification Loops(검증 루프)** 하니스 레이어가 이 단계에서 어떻게 작동하는지, 그리고 어떤 모델 실패 모드를 막는지 설명할 수 있다.

---

## 🧠 핵심 개념 (영문 병기)

- **Construction(컨스트럭션)**: AI가 **논리 아키텍처(logical architecture) → 도메인 모델(domain model) → 코드 솔루션(code solution) → 테스트(tests)** 순으로 제안하고, 사람이 승인하는 단계. 산출물은 `aidlc-docs/design/` 와 `aidlc-docs/implementation/` 에 쌓인다.
- **Mob Construction(몹 컨스트럭션)** 🔰입문: 혼자 받아쓰는 게 아니라, **팀이 함께 기술 결정을 명확히 하는** 협업 방식. AI가 제안을 던지면 팀이 "왜 PostgreSQL인지", "Assignment를 별도 엔티티로 둘지" 같은 결정을 합의한다.
- **Bolt(볼트)**: 시간~며칠 단위의 작은 작업 묶음. 큰 기능을 한 번에 짓지 않고 Bolt로 쪼갠다.
- **Agent = Model + Harness** 🔥심화: 능력 있는 모델만으로는 부족하다. Claude Code 하니스(권한 모델, hooks, 서브에이전트, CLAUDE.md 메모리)가 모델을 **검증 가능한 방식**으로 일하게 만든다.
- **Tool Orchestration(도구 오케스트레이션)** 🔥심화: 에이전트가 어떤 도구를(편집·테스트 실행·검색) 어떤 순서로 고르고 엮으며, 에러에서 어떻게 복구하는지를 다루는 레이어.
- **Verification Loops(검증 루프)** 🔥심화: 끝에서 한 번이 아니라 **실행 도중** 유닛 테스트를 돌리고 스스로 비평(self-critique)하는 루프.

### 막으려는 두 가지 모델 실패 모드

| 실패 모드 | 증상 | 하니스로 막는 법 |
|---|---|---|
| **Victory declaration bias(성급한 완료 선언)** | 검증 없이 "다 됐습니다" 선언 | Verification Loops — 테스트를 돌려 증거를 확인하기 전엔 완료 아님 |
| **One-shotting overreach(원샷 과욕)** | 전부를 한 번의 거대한 단계로 처리 → 문서화 안 된 엉킨 코드 | 작은 작업 단위(Bolt) + TDD식 검증 루프로 분해 |

---

## 🪜 단계적 절차

### 1) 논리 아키텍처 제안받기
Claude Code에 다음과 같이 지시한다.
```
Using AI-DLC, 승인된 요구사항으로 논리 아키텍처를 설계해줘.
```
AI가 `aidlc-docs/design/logical-architecture.md` 초안을 제안한다. **Team Task Tracker** 예시:

```
API Layer (FastAPI) → Service Layer → Repository Layer → DB (SQLite→PostgreSQL)
- TaskService: Task 생성/상태 변경
- AssignmentService: User에게 Task 배정
- NotificationService: 배정/마감 알림 발행
```

### 2) 도메인 모델 합의 — Mob Construction
팀이 모여 AI 제안을 다듬는다. 예시 도메인 모델(`aidlc-docs/design/domain-model.md`):

```text
User      : id, name, email
Task      : id, title, status(todo|doing|done), due_at, created_by
Assignment: id, task_id → Task, user_id → User, assigned_at   # Task↔User 다대다
Notification: id, user_id → User, task_id → Task, type, sent_at
```

> 🔥심화 Mob에서 합의할 질문 예: "Assignment를 별도 엔티티로 둘까, Task에 user_id를 둘까?" → 한 Task에 여러 명 배정이 필요하므로 **Assignment 엔티티 분리**로 결정. 이 결정 근거를 design 문서에 남긴다.

### 3) 작은 작업 단위로 코드 + 테스트
원샷을 금지한다. **하나의 유닛 = 하나의 검증 루프.** 예: "Task 생성" 유닛.

```
Using AI-DLC, Task 생성 기능 하나만 TDD로 구현해줘.
먼저 실패하는 테스트를 쓰고, 통과시키고, 매 유닛마다 pytest를 돌려줘.
```

검증 루프(verify-as-you-go) 흐름:
```
테스트 작성(red) → 구현(green) → pytest 실행 → 통과 확인 → 다음 유닛
                         ↑__________ 실패 시 자기수정 ________|
```

### 4) Hooks로 검증 자동화 🔥심화
편집 후 자동으로 테스트가 돌도록 hook을 건다. 사람이 "테스트 돌려줘"라고 매번 말하지 않아도 검증 루프가 강제된다.
```
PostToolUse(Edit) → pytest -q   # 편집 직후 자동 실행
```
이렇게 하면 성급한 완료 선언이 구조적으로 차단된다.

---

## 🧪 실습 연결

직접 Mob Construction으로 설계·코드·테스트를 산출해 봅니다 → [../labs/lab-02-construction/README.md](../labs/lab-02-construction/README.md)

산출 예시 트리:
```
aidlc-docs/
  design/
    logical-architecture.md
    domain-model.md
  implementation/
    task-create.md        # 유닛별 구현 노트 + 결정 근거
src/
  models.py  services.py  repositories.py
tests/
  test_task_create.py     # 통과하는 테스트
```

---

## ✅ 셀프 체크

- [ ] 논리 아키텍처 → 도메인 모델 → 코드 → 테스트 순서를 말할 수 있다.
- [ ] Mob Construction에서 팀이 명확히 하는 게 "기술 결정"임을 안다.
- [ ] Task/User/Assignment/Notification 관계(특히 Assignment가 왜 분리됐는지)를 설명할 수 있다.
- [ ] 작업을 작은 유닛으로 쪼개고 매 유닛 테스트를 돌리는 이유(원샷·성급한 완료 방지)를 안다.
- [ ] 코드 실행/커밋 전에 **사람 승인 게이트**가 있음을 안다.

---

## 🧭 다음 단계

- 다음 → [04. Operations — 운영으로 넘기기](04-operations.md)
- 곁가지(심화) → [05. Harness Deep Dive — Tool Orchestration & Verification Loops](05-harness-deep-dive.md)

---

## 📚 출처

- awslabs/aidlc-workflows (MIT-0) — Construction 단계, Mob Construction, Bolts, design/implementation 산출물 규약. 테스트 확장(예: 속성 기반 테스트)도 이 단계에 얹힌다.
- Harness Engineering 내부 자료 — Tool Orchestration, Verification Loops, victory declaration bias, one-shotting overreach, Agent = Model + Harness.
- Claude Code 문서 — 권한 모델, hooks, 서브에이전트, CLAUDE.md 메모리.
