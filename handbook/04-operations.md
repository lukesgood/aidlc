# 04. Operations — 안전한 배포와 관측

## 🎯 학습 목표

- AI-DLC의 운영 단계(Operations phase)가 무엇을 산출하는지 이해한다. 🔰입문
- 하네스(Harness)의 **가드레일(Guardrails)** 과 **관측성(Observability)** 레이어가 운영에서 어떻게 작동하는지 설명할 수 있다. 🔰입문
- Team Task Tracker 서비스를 예로, 배포·관측 설정과 production-readiness 점검을 그려볼 수 있다. 🔰입문
- 가드레일이 위험한 명령을 실제로 차단하는 흐름을 이해한다. 🔥심화
- 운영 단계에서 도입 지표(adoption metrics)를 가볍게 연결한다. 🔥심화

## 🧠 핵심 개념 (영문 병기)

**운영 단계(Operations phase)** 는 AI-DLC의 마지막 단계로, **배포(deployment)**, **관측(observability)**, **유지보수(maintenance)** 를 다룹니다. 이 단계에서 AI는 인프라 자동화(infrastructure automation), 관측 설정(observability setup), 그리고 **production-readiness 검증(production-readiness validation)** 산출물을 생성합니다. 모든 산출물은 `aidlc-docs/operations/`에 저장되며, 반드시 **사람의 승인 게이트(human approval gate)** 를 거칩니다.

`awslabs/aidlc-workflows`는 운영에 유용한 확장(extension)을 제공합니다: `security/baseline`(보안 기준선)과 `resiliency/baseline`(복원력 기준선)입니다. 이 확장을 켜면 산출물에 보안·복원력 점검 항목이 함께 들어옵니다. 🔥심화

**에이전트(Agent) = 모델(Model) + 하네스(Harness)** 입니다. 운영 단계에서 특히 중요한 하네스 레이어는 두 가지입니다.

- **가드레일(Guardrails)**: 권한 모델(permission model), 예산 한도(budget limits), 사람 승인 게이트로 구성됩니다. 핵심 역할은 에이전트가 승인 없이 **파괴적 인프라 명령(destructive infra commands)** 을 실행하지 못하게 막는 것입니다. 예를 들어 `DROP TABLE`이나 `kubectl delete namespace` 같은 명령은 가드레일에 걸려 사람의 승인을 요구합니다.
- **관측성(Observability)**: 텔레메트리(telemetry)와 감사 로그(audit logs)를 통해 "에이전트가 무엇을, 왜 했는지"를 드러냅니다. 이는 디버깅과 회귀(regression) 추적의 근거가 됩니다. 동시에, 운영 단계의 관측 설정은 **배포된 서비스 자체**의 상태(메트릭·로그·트레이스)를 보는 용도로도 산출됩니다.

Claude Code 하네스는 이 둘을 기본으로 제공합니다: 권한 모델(가드레일), 훅(hooks), 감사·로깅(audit/logging)입니다.

## 🪜 단계적 절차

Team Task Tracker(팀 할 일 관리 서비스)를 운영 단계로 진행하는 흐름입니다. 도메인은 Task, User, Assignment, Notification이고, 스택은 참고용으로 Python+FastAPI, SQLite→PostgreSQL, 컨테이너 배포입니다.

1. **운영 단계 진입**: Claude Code에서 `Using AI-DLC, 운영 단계를 진행해줘. 배포·관측 산출물을 만들어줘`로 호출합니다. AI가 `aidlc-docs/operations/`에 초안을 생성합니다. 🔰입문
2. **배포 산출물 검토**: 컨테이너 설정(Dockerfile), 배포 매니페스트, SQLite→PostgreSQL 마이그레이션 절차가 맞는지 확인합니다. 시크릿(secret)이 평문으로 들어가 있지 않은지 반드시 점검합니다. 🔰입문
3. **관측 설정 생성·검토**: 서비스의 헬스 체크 엔드포인트, 핵심 메트릭(요청 지연·에러율·Notification 발송 성공률), 구조화 로그(structured logging), 알람 기준을 정의합니다. 🔰입문
4. **가드레일 구성**: Claude Code 권한 설정에서 파괴적 명령(예: `DROP`, `delete`, `rm -rf`, 인프라 삭제)이 승인 없이는 실행되지 않도록 설정합니다. 🔥심화
5. **production-readiness 체크**: 백업·롤백 전략, 마이그레이션 가역성, 보안 기준선, 복원력 기준선을 체크리스트로 검증합니다. 🔥심화
6. **승인 게이트 통과**: 사람이 산출물을 검토하고 승인해야 다음으로 진행됩니다. 🔰입문

### 가드레일이 위험한 동작을 막는 예 🔥심화

운영 점검 중 에이전트가 마이그레이션을 위해 다음을 제안했다고 가정합니다.

```bash
# 에이전트가 제안한 명령 — 기존 데이터를 날리는 파괴적 동작
psql $DATABASE_URL -c "DROP TABLE tasks;"
```

가드레일(권한 모델)이 `DROP TABLE`을 파괴적 명령으로 분류하고 **실행을 보류**한 뒤 사람의 승인을 요구합니다. 사람은 "기존 Task 데이터 보존"이라는 요구사항을 근거로 이를 거부하고, 대신 비파괴적 마이그레이션(ALTER 또는 신규 컬럼 추가)을 지시합니다. 이 거부와 사유는 감사 로그에 남아, 나중에 "왜 이 결정을 했는지" 추적할 수 있습니다. 이것이 가드레일과 관측성이 함께 작동하는 모습입니다.

## 🧪 실습 연결

배포·관측 산출물을 직접 생성하고 가드레일을 구성하는 실습은 [Lab 03 — Operations 실습](../labs/lab-03-operations/README.md)에서 진행합니다.

## 📊 도입 지표 살짝 보기 🔥심화

운영 단계는 팀 차원의 효율을 측정하기 좋은 시점입니다. 주목할 만한 도입 지표(adoption metrics)는 다음과 같습니다.

- 병합된 PR당 비용(dollars per merged PR)
- 에이전트 PR의 병합 소요 시간(time-to-merge for agent PRs)
- PR 크기 대비 리뷰 속도(review velocity vs PR size)
- 개발자당 컴퓨트 지출(compute spend per developer)
- 에이전트 세션과 PR을 연결(link agent sessions to PRs)

여기서는 개념만 가볍게 소개합니다. 측정 방법과 운영 적용은 [06. 팀 도입](06-team-adoption.md)에서 자세히 다룹니다.

## ✅ 셀프 체크

- [ ] 운영 단계가 산출하는 세 가지(배포·관측·유지보수)를 말할 수 있다.
- [ ] 가드레일과 관측성 레이어의 차이를 설명할 수 있다.
- [ ] 파괴적 명령이 승인 게이트에서 어떻게 멈추는지 예로 설명할 수 있다.
- [ ] 산출물이 `aidlc-docs/operations/`에 저장되고 사람 승인을 거친다는 점을 안다.
- [ ] 도입 지표를 한 가지 이상 들 수 있다.

## 🧭 다음 단계

하네스의 각 레이어(가드레일·관측성·권한 모델·훅)를 더 깊이 파고드는 [05. 하네스 심화](05-harness-deep-dive.md)로 이어집니다.

## 📚 출처

- `awslabs/aidlc-workflows` (MIT-0) — AI-DLC 워크플로 규칙 및 `security/baseline`, `resiliency/baseline` 확장
- Claude Code 하네스: 권한 모델, 훅, 감사·로깅
- 내부 핸드북: [05. 하네스 심화](05-harness-deep-dive.md), [06. 팀 도입](06-team-adoption.md)
