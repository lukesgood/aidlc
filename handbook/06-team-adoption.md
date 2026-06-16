# 06. 팀 도입 전략 — 지표·게이트·안티패턴

> 실행 예시: **Team Task Tracker (팀 할 일 관리 서비스)**

## 🎯 학습 목표
- 🔰 한 팀·한 프로젝트로 시작하는 단계적 도입 로드맵(adoption roadmap)을 세운다.
- 🔰 Mob 세션을 어떻게 운영하는지, 무엇을 측정하는지 이해한다.
- 🔥 승인 게이트(approval gate)와 가드레일(guardrails)로 거버넌스를 설계한다.
- 🔥 도입 성숙도(maturity)를 진단하고, 흔한 안티패턴(anti-pattern)을 피한다.

## 🧠 핵심 개념(영문 병기)
AI-DLC는 **Inception → Construction → Operations** 3단계(phase)로 구성되며, 각 단계 끝에는 사람이 통과 여부를 판단하는 **승인 게이트(approval gate)** 가 있습니다. 작업은 짧은 **볼트(Bolt, 수 시간~수일)** 단위로 진행되고, 팀이 함께 정교화·구현하는 **Mob Elaboration / Mob Construction** 방식으로 합의를 만듭니다. AI-DLC는 **적응형(adaptive)** 이라 가치를 더하는 단계만 실제로 실행합니다.

도구는 **Claude Code** 단일 체계입니다. AIDLC 규칙은 `awslabs/aidlc-workflows`(MIT-0)에서 `CLAUDE.md`로 설치하며, `Using AI-DLC, ...` 로 호출합니다. 산출물(artifact)은 항상 `aidlc-docs/{requirements,design,implementation,operations}/`에 남깁니다. **"말로 합의"가 아니라 아티팩트로 합의** 하는 것이 핵심입니다.

역량 성숙은 사다리(maturity ladder)를 따릅니다: **prompt engineering → context engineering → harness engineering**. 도입의 최종 목표는 모델 교체가 아니라, 검증·기억·가드레일을 갖춘 **하네스(harness)** 를 팀이 운영할 수 있게 되는 것입니다.

## 🪜 단계적 절차

### 1단계 — 파일럿(Pilot): 한 팀, 한 프로젝트 🔰
- 위험이 낮고 가치는 분명한 프로젝트 하나를 고릅니다. 예: **Team Task Tracker**의 "할 일 CRUD" 슬라이스.
- `awslabs/aidlc-workflows`를 `CLAUDE.md`에 설치하고, `aidlc-docs/` 구조를 만듭니다.
- **모든 승인 게이트를 빠짐없이** 통과시키며 한 사이클(Inception→Construction→Operations)을 완주합니다. 파일럿에서는 속도보다 "게이트가 실제로 작동하는가"를 검증합니다.
- 에이전트 세션을 PR에 연결(link agent sessions to PRs)합니다. 이 연결이 있어야 지표 측정이 가능해집니다.

### 2단계 — 확장(Expand) 🔰
- 파일럿 팀이 안티패턴을 한 번 겪고 교정한 뒤, 2~3개 팀으로 넓힙니다.
- 게이트 체크리스트와 하네스 준비도 체크리스트를 팀 표준으로 채택합니다.
- 프로덕션 진입 전, 가드레일과 검증 루프(verification loop)를 **비협상 항목** 으로 강제합니다.

### 3단계 — 정착(Embed) 🔥
- 지표를 주간 단위로 리뷰하고, 성숙도 레벨을 팀별로 추적합니다.
- 역량 초점을 prompt → context → harness로 끌어올립니다.

### Mob 세션 운영법 🔰
- 한 명이 운전자(driver), 나머지가 내비게이터(navigator)로 Claude Code 출력을 함께 검토합니다.
- **Mob Elaboration**: 요구사항·도메인 모델을 함께 정교화하고 모호점을 질문으로 해소합니다.
- **Mob Construction**: unit 단위 구현과 통과하는 테스트를 함께 확인합니다.
- 각 Bolt 끝에서 게이트 체크리스트를 소리 내어 점검하고, 통과 시에만 다음 단계로 승인합니다.

## 📊 무엇을 측정하는가 (Stage 1 지표) 🔥

| 지표(metric) | 측정 내용 | 왜 중요한가 |
|---|---|---|
| **병합 PR당 비용(dollars per merged PR)** | 머지된 PR 1건을 만드는 데 든 모델/컴퓨팅 비용 | 투자 대비 실효 산출을 직접 보여줌. 비용이 가치로 전환되는지 판단 |
| **에이전트 PR 머지 시간(time-to-merge for agent PRs)** | 에이전트가 연 PR이 머지되기까지 걸린 시간 | 흐름(flow) 건강도. 게이트가 병목인지 리뷰가 병목인지 식별 |
| **PR 크기 대비 리뷰 속도(review velocity relative to PR size)** | PR 규모 대비 리뷰 처리 속도 | "한 방 프롬프트"로 거대한 PR을 만드는 안티패턴을 조기 감지 |
| **개발자당 컴퓨팅 지출(compute spend per developer)** | 1인당 모델/컴퓨팅 비용 | 비용 폭주를 통제하고 확장 시 예산을 예측 |

> 측정의 전제: **에이전트 세션을 PR에 연결** 해야 위 지표를 잠금 해제할 수 있습니다.

## 🛡️ 거버넌스 — 승인 게이트 + 가드레일 🔥
- **승인 게이트**: 각 단계 종료 시 사람이 통과 여부를 결정합니다. 게이트를 건너뛰면 산출물이 합의 없이 흘러가 통제 불능이 됩니다.
- **가드레일**: 파괴적 명령 승인 요구, 시크릿 노출 차단, 권한 모델 제한 등 프로덕션 안전장치입니다.
- 엔터프라이즈 AI 실패의 **약 65%는 하네스 결함**(컨텍스트 드리프트, 스키마 불일치, 상태 저하)에서 비롯됩니다. 따라서 **가드레일과 검증은 프로덕션 전 비협상 항목** 입니다.

## 🧭 도입 성숙도(maturity) 뷰

| 레벨 | 이름 | 상태 |
|---|---|---|
| **Lv0** | 수동(Manual) | AI 미사용. 전 과정 수작업 |
| **Lv1** | 보조(Assisted) | AI를 자동완성처럼만 사용. 방법론 없음 |
| **Lv2** | 방법론(Methodical) | AI-DLC 단계·게이트·아티팩트를 따름 |
| **Lv3** | 하네스(Harnessed) | 검증 루프·기억·가드레일이 상시 작동 |
| **Lv4** | 자율(Autonomous) | 게이트 내에서 에이전트가 안전하게 자율 실행, 지표로 운영 |

## ⚠️ 안티패턴 표

| 안티패턴 | 왜 해로운가 | 교정(fix) |
|---|---|---|
| AI를 자동완성으로만 사용(방법론 없음) | 단계·아티팩트가 없어 결과가 추적·재현 불가 | AI-DLC 단계와 게이트 적용 |
| 승인 게이트 건너뛰기 | 합의 없는 산출물이 통제 불능으로 확산 | 모든 게이트를 Mob에서 명시 통과 |
| 검증 루프 없음 | "다 됐다" 선언 위험(victory-declaration) | 통과하는 테스트·검증 루프 의무화 |
| 한 방 프롬프트(one-shotting) | 거대 PR로 리뷰·디버깅 불가 | unit으로 작게 쪼개고 Bolt 단위 진행 |
| 프로덕션에 가드레일 없음 | 파괴적 명령·시크릿 노출 위험 | 권한 모델·승인·감사 로깅 설정 |
| "말로 합의" | 결정이 휘발되어 재현·온보딩 불가 | `aidlc-docs/`에 아티팩트로 기록 |
| 모델 업그레이드만 쫓기 | 진짜 원인인 하네스 결함을 방치 | 하네스(검증·기억·가드레일)를 먼저 수리 |

## ✅ 셀프 체크
- [ ] 파일럿 팀·프로젝트를 하나로 좁혔는가?
- [ ] 한 사이클에서 3개 게이트를 모두 통과시켰는가?
- [ ] 에이전트 세션이 PR에 연결되어 지표가 측정되는가?
- [ ] 4개 지표를 주기적으로 보고 있는가?
- [ ] 프로덕션 전 가드레일·검증을 비협상 항목으로 강제하는가?
- [ ] 우리 팀의 성숙도 레벨(Lv0~Lv4)을 말할 수 있는가?

## 🧭 다음 단계
- 게이트 운영 → [단계별 승인 게이트 체크리스트](../checklists/phase-gate-checklists.md)
- 프로덕션 진입 전 → [프로덕션 하네스 준비도 체크리스트](../checklists/harness-readiness.md)
- 처음으로 → [README](../README.md)

## 📚 출처
- `awslabs/aidlc-workflows` (MIT-0) — AI-DLC 단계·게이트·Mob·Bolt
- AI-DLC 채택 지표(Stage 1): dollars per merged PR, time-to-merge, review velocity relative to PR size, compute spend per developer
- Harness Engineering — 5계층, 엔터프라이즈 실패 ~65% 하네스 결함
