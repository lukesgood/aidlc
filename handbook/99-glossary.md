# 99. 용어집 (Glossary) — 한 ↔ 영

> 핸드북 전체에서 사용하는 핵심 용어의 한↔영 대응표입니다. 각 모듈은 처음 등장 시
> **한글(English)** 로 병기하며, 자세한 정의는 이 표를 참조합니다.

## AIDLC 방법론

| 한국어 | English | 정의 |
|---|---|---|
| AI 주도 개발 생명주기 | AI-Driven Development Lifecycle (AI-DLC) | AWS의 AI-네이티브 개발 방법론. 3단계(Inception/Construction/Operations) |
| 인셉션(착수) 단계 | Inception Phase | "무엇을·왜" — 의도를 요구사항·유저스토리·작업 단위로 정제 |
| 컨스트럭션(구축) 단계 | Construction Phase | "어떻게" — 아키텍처·도메인 모델·코드·테스트 생성 |
| 오퍼레이션(운영) 단계 | Operations Phase | 배포·관측·유지보수 |
| 몹 정제 | Mob Elaboration | 팀이 함께 AI의 요구사항 제안을 검증·정제 |
| 몹 구축 | Mob Construction | 팀이 함께 AI의 설계·코드 제안을 검증·구축 |
| 볼트 | Bolt | 스프린트를 대체하는 수 시간~수 일 단위 집중 사이클 |
| 작업 단위 | Units of Work | 실행 가능한 최소 작업 단위 |
| 의도 | Intent | 사람이 제공하는 비즈니스 목표/요구 |
| 승인 게이트 | Approval Gate | 다음 단계로 넘어가기 전 인간의 검증·승인 지점 |
| 스티어링 규칙 | Steering Rules | AI 에이전트의 행동을 단계별로 유도하는 규칙 파일 |

## Harness Engineering

| 한국어 | English | 정의 |
|---|---|---|
| 하네스 | Harness | 모델을 신뢰 가능한 에이전트로 만드는 주변 인프라 전체 |
| 하네스 엔지니어링 | Harness Engineering | 모델 주변 환경을 설계하는 실천. 프롬프트→컨텍스트→하네스 성숙도의 3단계 |
| 에이전트 | Agent | 모델 + 하네스. "Agent = Model + Harness" |
| 도구 오케스트레이션 | Tool Orchestration | 도구 선택·연결·에러 복구 계층 |
| 검증 루프 | Verification Loop | 진행 중 자동 품질 검증 계층 |
| 컨텍스트·기억 | Context & Memory | 코드베이스 인덱싱·세션 간 기억 계층 |
| 가드레일 | Guardrails | 권한·예산·승인 등 안전 경계 |
| 관측 가능성 | Observability | AI 의사결정을 드러내는 관측·감사 |
| 권한 모델 | Permission Model | 에이전트가 무엇을 할 수 있는지 통제하는 가드레일 메커니즘 |
| 훅 | Hooks | 에이전트 동작 전후에 끼어드는 사용자 정의 처리 |
| 서브에이전트 | Subagent | 메인 에이전트가 위임하는 분리된 컨텍스트의 보조 에이전트 |

## 모델 실패 모드 (Anthropic)

| 한국어 | English | 정의 |
|---|---|---|
| 승리 선언 편향 | Victory Declaration Bias | 검증 없이 작업을 완료로 표시 |
| 컨텍스트 불안 | Context Anxiety | 컨텍스트가 차오르면 조급하게 대충 마무리 |
| 원샷 과욕 | One-shotting Overreach | 전체 문제를 한 번에 풀려다 정리 안 된 결과 생성 |
| 컨텍스트 드리프트 | Context Drift | 진행 중 컨텍스트가 원 의도에서 벗어남 |
| 스키마 불일치 | Schema Misalignment | 툴 입출력 구조가 기대와 어긋남 |
| 상태 저하 | State Degradation | 세션·작업 상태가 누적되며 품질 저하 |

## 측정 지표 (Adoption Metrics)

| 한국어 | English | 정의 |
|---|---|---|
| 병합 PR당 비용 | Dollars per Merged PR | 에이전트가 병합까지 만든 PR 1건당 비용 |
| 에이전트 PR 병합 시간 | Time-to-merge for Agent PRs | 에이전트 PR이 병합되기까지 걸린 시간 |
| 리뷰 속도 | Review Velocity | PR 크기 대비 리뷰 처리 속도 |
| 개발자당 컴퓨트 비용 | Compute Spend per Developer | 개발자 1인당 에이전트 컴퓨트 지출 |

## 도구 (Tooling)

| 한국어 | English | 정의 |
|---|---|---|
| 클로드 코드 | Claude Code | 이 핸드북이 사용하는 AI 코딩 에이전트(하네스 내장) |
| 프로젝트 메모리 | Project Memory (`CLAUDE.md`) | 프로젝트 컨텍스트를 담는 파일. AIDLC 규칙 설치 위치 |
| AIDLC 워크플로우 | `awslabs/aidlc-workflows` | AIDLC 스티어링 규칙 오픈소스(MIT-0) |
| MCP | Model Context Protocol | 외부 도구/리소스를 에이전트에 연결하는 프로토콜 |

→ 돌아가기: [01. 기초](01-foundations.md) · [README](../README.md)
