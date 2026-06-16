# AIDLC × Harness Engineering 실습 핸드북

> AWS의 **AI 주도 개발 생명주기(AI-Driven Development Lifecycle, AI-DLC)** 방법론과
> **하네스 엔지니어링(Harness Engineering)** 을 **하나의 통합 워크플로우**로 학습하는
> 팀 전체용 종합 핸드북입니다.

이 핸드북은 "방법론(AIDLC)"과 "그 방법론을 안정적으로 굴리는 엔진(Harness)"을
따로 배우지 않습니다. **AIDLC의 각 단계를 진행하면서, 그 단계에서 필요한 하네스
기법을 동시에 체득**하도록 설계되었습니다. 하나의 샘플 프로젝트를 처음부터 끝까지
따라가며 손으로 익힙니다.

---

## 이 핸드북이 답하는 질문

- AI 코딩 에이전트를 "도우미"가 아니라 **개발 생명주기의 주체**로 쓰려면 어떻게 일해야 하는가? → **AIDLC**
- 그렇게 일할 때 에이전트가 폭주·환각·헛수고하지 않도록 **환경(하네스)** 을 어떻게 설계하는가? → **Harness Engineering**
- 우리 팀에 어떤 순서로, 어떤 게이트(gate)를 두고 도입하는가? → **Team Adoption**

---

## 학습 경로 (Learning Path)

```
00 개요 ─► 01 기초 개념 ─► 02 Inception ─► 03 Construction ─► 04 Operations
                               │                │                  │
                          🧪 Lab 01        🧪 Lab 02          🧪 Lab 03
                                                  │
                              ┌───────────────────┴───────────────────┐
                              ▼                                       ▼
                     05 하네스 심화 ─► 🧪 Lab 04           06 팀 도입 전략
```

| 순서 | 문서 | 한 줄 요약 | 대상 |
|---|---|---|---|
| 0 | [handbook/00-overview.md](handbook/00-overview.md) | AIDLC·하네스가 무엇이고 왜 필요한가 | 🔰 전원 |
| 1 | [handbook/01-foundations.md](handbook/01-foundations.md) | 핵심 멘탈모델 · 용어 · 러닝 예제 | 🔰 전원 |
| 2 | [handbook/02-inception.md](handbook/02-inception.md) | 의도→요구사항→유저스토리 (+ 컨텍스트 하네스) | 🔰🔥 |
| 3 | [handbook/03-construction.md](handbook/03-construction.md) | 설계→코드→테스트 (+ 검증·툴 하네스) | 🔥 |
| 4 | [handbook/04-operations.md](handbook/04-operations.md) | 배포→관측→운영 (+ 가드레일·관측 하네스) | 🔥 |
| 5 | [handbook/05-harness-deep-dive.md](handbook/05-harness-deep-dive.md) | 5계층 하네스 심화 | 🔥 |
| 6 | [handbook/06-team-adoption.md](handbook/06-team-adoption.md) | 도입 전략·지표·안티패턴 | 🔰🔥 리드/아키텍트 |
| — | [handbook/99-glossary.md](handbook/99-glossary.md) | 한↔영 용어집 | 🔰 전원 |

### 실습 (Hands-on Labs)

| Lab | 내용 | 선행 |
|---|---|---|
| [lab-00-setup](labs/lab-00-setup/README.md) | Claude Code + `awslabs/aidlc-workflows` 설치 | — |
| [lab-01-inception](labs/lab-01-inception/README.md) | `Using AI-DLC`로 요구사항·유저스토리 도출 | Lab 00 |
| [lab-02-construction](labs/lab-02-construction/README.md) | Mob Construction으로 설계·코드·테스트 | Lab 01 |
| [lab-03-operations](labs/lab-03-operations/README.md) | 배포·관측 산출물 생성 | Lab 02 |
| [lab-04-harness](labs/lab-04-harness/README.md) | 커스텀 하네스(hooks·가드레일·검증 루프) | Lab 02 |
| [📦 sample-app](labs/sample-app/README.md) | **실제 동작하는 레퍼런스 코드** (FastAPI, 테스트 17개 통과) — Lab 02~04 공유 | — |

### 체크리스트 (Checklists)

- [checklists/phase-gate-checklists.md](checklists/phase-gate-checklists.md) — 단계별 승인 게이트
- [checklists/harness-readiness.md](checklists/harness-readiness.md) — 프로덕션 하네스 준비도

---

## 역할별 추천 트랙 (Role-based Tracks)

- **🧑‍💻 실무 개발자 (Developer)**: 00 → 01 → 02~04 + Lab 01~04 (전체 실습 중심)
- **🧭 입문자/주니어 (Newcomer)**: 00 → 01 → 02 + Lab 00~01 → 03 (개념·절차 위주, 심화는 나중에)
- **🏛️ 리드/아키텍트 (Lead/Architect)**: 00 → 01 → 05 → 06 + checklists (의사결정·도입 위주)

---

## 전제 환경 (Prerequisites)

- **AI 코딩 에이전트**: Claude Code 단일 사용 (이 핸드북의 모든 예시는 Claude Code 기준)
- **AIDLC 규칙 셋**: [`awslabs/aidlc-workflows`](https://github.com/awslabs/aidlc-workflows) (MIT-0)
- **러닝 예제 프로젝트**: 팀 할 일 관리 서비스 (Team Task Tracker) — 자세한 정의는 [01-foundations](handbook/01-foundations.md#러닝-예제)

> 표기 규칙: 본문은 한국어, 핵심 기술 용어는 처음 등장 시 **한글(English)** 로 병기합니다.

출처 및 참고 링크: [resources/references.md](resources/references.md)
