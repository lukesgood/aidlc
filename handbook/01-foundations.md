# 01. 기초 — 멘탈모델 · 용어 · 러닝 예제

> 🎯 **학습 목표**
> - AIDLC와 하네스를 이해하는 데 필요한 4개의 멘탈모델을 안다.
> - 핸드북 전체에서 쓰는 러닝 예제(running example)를 숙지한다.
> - 이후 모든 Lab에서 반복 사용할 환경·표기 규칙을 이해한다.
>
> 난이도: 🔰 입문 (일부 🔥 심화 노트 포함)

---

## 1. 4개의 멘탈모델 (Mental Models)

### MM1. 모델은 "엔진", 하네스는 "차체"
모델(예: Claude)은 강력한 엔진이지만, 핸들·브레이크·계기판·안전벨트가 없으면
도로를 달릴 수 없습니다. **하네스(Harness)** 가 그 차체입니다. 같은 엔진이라도
차체가 부실하면 사고가 납니다 — 모델을 바꾸기 전에 차체를 점검하세요.

### MM2. AI는 "주도", 인간은 "검증"
AIDLC에서 사람은 한 줄 한 줄 코딩하지 않습니다. **의도(intent)** 를 주고, AI가 만든
산출물을 **검증·승인(approval gate)** 합니다. 핵심 역량이 "타이핑"에서 "검토와 판단"으로 이동합니다.

### MM3. 대화가 아니라 "산출물(Artifact)"로 일한다
채팅은 휘발됩니다. AIDLC는 모든 결과를 `aidlc-docs/`에 **파일**로 남기고, 하네스의
**컨텍스트·기억(Context & Memory)** 계층은 이 파일을 다시 읽어 들입니다. "말로 합의"가
아니라 "문서로 합의"합니다.

### MM4. 작게, 자주, 검증하며 (Bolt + Verification Loop)
긴 스프린트 한 번보다, 수 시간짜리 **볼트(Bolt)** 를 여러 번 돌리며 매번 검증합니다.
하네스의 **검증 루프(Verification Loop)** 는 "다 끝나고 테스트"가 아니라 "진행 중 계속
테스트"를 강제해, 모델의 *victory declaration bias*(다 했다고 착각)를 막습니다.

---

## 2. 핵심 용어 빠른 정리

| 용어 | 한 줄 정의 |
|---|---|
| **AI-DLC** | AWS의 AI-네이티브 개발 생명주기 방법론 (Inception/Construction/Operations) |
| **Inception** | "무엇을·왜" — 의도를 요구사항·유저스토리·작업 단위로 정제 |
| **Construction** | "어떻게" — 아키텍처·도메인 모델·코드·테스트 생성 |
| **Operations** | 배포·관측·유지보수 |
| **Mob Elaboration / Construction** | 팀이 함께 AI 제안을 검증하며 정제/구축하는 방식 |
| **Bolt** | 스프린트를 대체하는 수 시간~수 일 단위 집중 작업 사이클 |
| **Units of work** | Inception에서 도출되는 실행 가능한 최소 작업 단위 |
| **Harness** | 모델을 신뢰 가능한 에이전트로 만드는 주변 인프라 전체 |
| **Tool Orchestration** | 도구 선택·연결·에러 복구 계층 |
| **Verification Loop** | 진행 중 자동 품질 검증 계층 |
| **Guardrails** | 권한·예산·승인 등 안전 경계 |
| **Observability** | AI 의사결정을 드러내는 관측·감사 |

> 전체 한↔영 용어집은 [99-glossary.md](99-glossary.md)를 참고하세요.

---

## 3. 러닝 예제 — 팀 할 일 관리 서비스 {#러닝-예제}

이 핸드북의 **모든 모듈과 Lab은 동일한 한 프로젝트**를 다룹니다. 매번 새 예제를
배우는 부담 없이, 한 서비스가 Inception→Construction→Operations로 성장하는 과정을
끝까지 따라갑니다.

### 프로젝트: **Team Task Tracker** (팀 할 일 관리 서비스)

> **비즈니스 의도(business intent)**:
> "소규모 팀이 할 일을 등록하고, 담당자와 마감일을 정하고, 마감이 임박하면 알림을
> 받게 하고 싶다. 누가 무엇을 언제까지 하는지 한눈에 보고 싶다."

이 한 문장이 **Inception의 입력**입니다. 일부러 모호하게 두었습니다 — AIDLC의 첫
일은 이 모호함을 AI와 함께 구조화된 요구사항으로 푸는 것입니다.

### 예상 핵심 개념 (Inception에서 AI가 끌어낼 것들)

- **도메인 객체**: `Task`(할 일), `User`(사용자), `Assignment`(담당 배정), `Notification`(알림)
- **핵심 규칙 후보**: 마감일은 과거일 수 없다 / 한 할 일에 담당자는 1명 / 마감 N시간 전 알림
- **모호점(AI가 질문해야 할 것)**: "소규모 팀"의 인원 상한? 알림 채널(이메일/푸시)? 우선순위 체계?

### 기술 스택 (참고용 — 핸드북은 *방법론*에 집중)

| 영역 | 선택(예시) | 비고 |
|---|---|---|
| 언어/프레임워크 | Python + FastAPI | 단순·빠른 실습용. 다른 스택도 무방 |
| 저장소 | SQLite(로컬) → PostgreSQL(운영) | Operations에서 전환 다룸 |
| 배포 | 컨테이너 | Operations Lab에서 산출물만 생성 |

> 🔥 **심화 노트**: 스택은 바꿔도 됩니다. 중요한 것은 *코드*가 아니라 *AIDLC를 굴리는
> 방식*과 *하네스 설계*입니다. 핸드북의 Lab은 실제로 동작하는 거대한 앱을 만드는 것이
> 목표가 아니라, **각 단계의 산출물과 하네스 동작을 직접 보는 것**이 목표입니다.

---

## 4. 공통 환경 · 표기 규칙

이후 모든 Lab이 공유하는 약속입니다.

- **에이전트**: Claude Code 단일. 모든 명령·프롬프트 예시는 Claude Code 기준.
- **AIDLC 규칙 설치 위치**: `awslabs/aidlc-workflows`의 규칙을 프로젝트의 `CLAUDE.md`
  (또는 `.claude/`)에 배치 → 설치 절차는 [Lab 00](../labs/lab-00-setup/README.md).
- **AIDLC 호출**: 프롬프트를 **`Using AI-DLC, ...`** 로 시작.
- **산출물 위치**: `aidlc-docs/{requirements,design,implementation,operations}/`.
- **모듈 공통 포맷**: 🎯학습목표 · 🧠핵심개념(영문 병기) · 🪜단계적 절차 · 🧪실습 연결 · ✅체크리스트 · 📚출처.
- **Lab 공통 포맷**: 사전 요구사항 · 목표 산출물 · 단계별 명령/프롬프트 · 예상 결과 · 검증 방법 · 트러블슈팅.
- **난이도 태그**: 🔰입문 / 🔥심화.

---

## ✅ 셀프 체크

- [ ] MM1~MM4 멘탈모델을 각각 한 문장으로 설명할 수 있다.
- [ ] 러닝 예제(Team Task Tracker)의 비즈니스 의도를 기억한다.
- [ ] AIDLC를 `Using AI-DLC, ...`로 호출하고 산출물이 `aidlc-docs/`에 남는다는 것을 안다.

## 🧭 다음 단계

→ [02. Inception — 의도를 요구사항으로](02-inception.md) (실습: [Lab 01](../labs/lab-01-inception/README.md))
먼저 환경이 없다면 → [Lab 00 — 환경 설정](../labs/lab-00-setup/README.md)

## 📚 출처
- `awslabs/aidlc-workflows` (GitHub, MIT-0)
- AWS DevOps Blog — *Building with AI-DLC using Amazon Q Developer*
- 전체 링크: [resources/references.md](../resources/references.md)
