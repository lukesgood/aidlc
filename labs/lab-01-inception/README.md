# Lab 01 — Inception 실습: 요구사항·유저스토리 도출

> 🔰입문 (몹 엘라보레이션 응용 부분은 🔥심화)
> 관련 모듈: [02. Inception](../../handbook/02-inception.md)

Claude Code(single agent)로 **모호한 비즈니스 의도**를 요구사항·유저스토리·작업 단위로 변환한다.

## 사전 요구사항

- [Lab 00 — 환경 셋업](../lab-00-setup/README.md) 완료.
- 프로젝트 `CLAUDE.md`에 AIDLC 규칙이 설치되어 있을 것(awslabs/aidlc-workflows, MIT-0).
- 빈 `aidlc-docs/` 디렉터리 존재(없으면 워크플로가 생성).
- 참고 스택: Python + FastAPI, SQLite→PostgreSQL (방법론에 집중, 스택은 부차적).

## 목표 산출물

`aidlc-docs/requirements/` 안에 생성되는:

- 요구사항 문서(requirements)
- 유저스토리(user stories)
- 작업 단위(units of work)

## 단계별 명령·프롬프트 예시

### 1단계 — 의도 제시

AIDLC를 호출하려면 프롬프트를 `Using AI-DLC, ` 로 시작한다.

```
Using AI-DLC, 팀 할 일 관리 서비스를 만들고 싶어.
소규모 팀이 할 일을 등록하고, 담당자와 마감일을 정하고,
마감이 임박하면 알림을 받게 하고 싶어.
```

### 2단계 — 구조화된 질문 파일에 응답

AI는 **채팅이 아니라 파일**로 객관식 질문을 던진다. 예:

```
aidlc-docs/requirements/clarifying-questions.md  (생성됨)
```

파일을 열면 객관식 항목이 보인다. 보기 옆에 선택을 표시(또는 직접 보완)한다.

```markdown
## Q1. 팀 인원 상한은?
- [ ] (a) 제한 없음
- [x] (b) ≤10명          # 선택
- [ ] (c) ≤50명

## Q2. 알림 채널은?
- [x] (a) 이메일          # 선택 (1차 범위)
- [ ] (b) 슬랙
- [ ] (c) 인앱 푸시

## Q3. "마감 임박" 기준은?
- [x] (a) 24시간 전       # 선택
- [ ] (b) 사용자 설정
```

> 🔥심화 — 몹 엘라보레이션(Mob Elaboration): 이 파일을 혼자 채우지 말고 팀이 함께 검토·수정한다. AI의 제안을 **팀 합의**로 확정하는 것이 핵심이다.

저장 후 AI에게 알린다.

```
질문 파일에 답변했어. 검토하고 다음으로 진행해줘.
```

### 3단계 — 실행 계획 승인(approval gate)

AI가 다음 작업 계획을 제시한다. 내용을 검토하고 명시적으로 승인한다.

```
계획 검토했어. 요구사항과 유저스토리 도출까지 진행하는 것 승인할게.
```

승인 전까지 AI는 다음 단계로 넘어가지 않는다.

## 예상 결과

`aidlc-docs/requirements/`에 다음 파일들이 생성된다(이름은 워크플로 버전에 따라 다를 수 있음):

| 파일(예) | 내용 |
|----------|------|
| `clarifying-questions.md` | 답변 완료된 객관식 질문 |
| `requirements.md` | 정제된 기능/비기능 요구사항 |
| `user-stories.md` | US-1~US-N (Task·User·Assignment·Notification) |
| `units-of-work.md` | UoW-1~UoW-N (구현 단위로 분해) |
| `execution-plan.md` | 승인된 실행 계획 |

유저스토리 예:

- `US-3` 담당자(Assignment 대상)로서, 마감 24시간 전 이메일 알림(Notification)을 받아 마감을 놓치지 않고 싶다.

## 검증 방법

좋은 요구사항인지 아래로 점검한다. 상세 체크리스트: [Phase Gate 체크리스트](../../checklists/phase-gate-checklists.md)

- [ ] 모든 도메인 객체(Task, User, Assignment, Notification)가 요구사항에 등장하는가?
- [ ] 각 유저스토리가 "역할 + 행동 + 목적" 형태인가?
- [ ] 작업 단위가 한 볼트(Bolt, 수 시간~수일)에 끝날 크기로 쪼개졌는가?
- [ ] 모호하던 의도가 **검증 가능한 기준**(예: 마감 24시간 전)으로 구체화됐는가?
- [ ] 결과가 채팅이 아닌 `aidlc-docs/requirements/` 파일로 남았는가?

## 트러블슈팅

| 증상 | 원인 | 복구 |
|------|------|------|
| AI가 질문 없이 바로 진행 | 의도가 너무 구체적이라 명확화 불필요로 판단(적응형 워크플로) | "진행 전에 모호한 부분을 객관식 질문 파일로 먼저 정리해줘"라고 요청 |
| AI가 코드를 너무 일찍 생성 | 인셉션을 건너뛰고 구현으로 점프 | "아직 Inception 단계야. 코드 말고 requirements/user-stories/units of work만 만들어줘"라고 명시 |
| 원래 의도를 잃음(context drift) | 대화가 길어지며 합의가 휘발 | `aidlc-docs/requirements/`의 확정 파일과 `CLAUDE.md`를 근거로 다시 정렬: "requirements.md의 합의를 기준으로 다시 맞춰줘" |
| 질문 파일이 안 보임 | AIDLC 규칙 미설치 또는 호출 누락 | `CLAUDE.md`에 규칙이 있는지 확인하고 프롬프트를 `Using AI-DLC, `로 시작했는지 점검(→ [Lab 00](../lab-00-setup/README.md)) |

## 🧭다음 단계

요구사항·작업 단위가 확정되면 Construction 실습으로 → [02. Inception 모듈](../../handbook/02-inception.md)의 "다음 단계" 참고.
