# Lab 03 — Operations 실습: 배포·관측 산출물 생성

Team Task Tracker(팀 할 일 관리 서비스)를 대상으로 운영 단계(Operations phase) 산출물을 생성하고, 가드레일(Guardrails)을 구성합니다. 관련 개념은 [04. Operations](../../handbook/04-operations.md)를 참고하세요.

> 📦 **레퍼런스 코드**: 배포 대상 앱과 운영 산출물(`Dockerfile`, `docker-compose.yml`, 구조적 로그, `/health`)은 [`../sample-app/`](../sample-app/README.md)에 이미 구현되어 있습니다. 바로 `docker compose up --build`로 운영 스택을 띄워 볼 수 있습니다.

## 사전 요구사항

- [Lab 02](../lab-02-construction/README.md) 완료: 구현 코드와 테스트가 존재해야 합니다(Python+FastAPI, SQLite→PostgreSQL, 컨테이너 배포 가정).
- Claude Code 설치 및 `CLAUDE.md`에 `awslabs/aidlc-workflows` AI-DLC 규칙 적용.
- `aidlc-docs/` 디렉터리 존재(requirements, design, implementation까지 채워진 상태).

## 목표 산출물

`aidlc-docs/operations/`에 다음이 생성·검토됩니다.

- 배포 매니페스트 / 컨테이너 설정(Dockerfile, 배포 구성, DB 마이그레이션 절차)
- 관측 설정(observability config): 헬스 체크, 메트릭, 구조화 로그, 알람
- production-readiness 체크: 백업·롤백, 마이그레이션 가역성, 보안·복원력 기준선

## 단계별 명령·프롬프트

### 1. 운영 단계 진입

Claude Code에서 다음 프롬프트를 입력합니다.

```
Using AI-DLC, 운영 단계를 진행해줘. 배포·관측 산출물을 만들어줘
```

AI가 `aidlc-docs/operations/`에 초안을 생성합니다. 사람 승인 게이트(human approval gate)가 있으므로, 검토 전에는 적용하지 않습니다.

### 2. 인프라 자동화(배포 산출물) 검토

생성된 컨테이너 설정과 배포 매니페스트를 검토합니다. 확인 포인트:

- Dockerfile이 비루트 사용자로 실행되는가
- SQLite→PostgreSQL 마이그레이션 절차가 가역적(롤백 가능)인가
- `DATABASE_URL` 등 시크릿이 평문으로 박혀 있지 않고 환경변수/시크릿 매니저로 주입되는가

필요하면 후속 프롬프트로 수정을 요청합니다.

```
배포 설정에서 시크릿을 평문 대신 환경변수로 주입하도록 고쳐줘
```

### 3. 가드레일 구성 (Claude Code 권한 설정)

파괴적 명령이 승인 없이 실행되지 않도록 `.claude/settings.json`의 권한 모델을 설정합니다. 예시:

```json
{
  "permissions": {
    "ask": [
      "Bash(psql:*DROP*)",
      "Bash(*rm -rf*)",
      "Bash(kubectl delete:*)",
      "Bash(docker rm:*)"
    ]
  }
}
```

이렇게 하면 에이전트가 `DROP TABLE`이나 리소스 삭제를 시도할 때 사람의 승인을 먼저 요구합니다(가드레일이 파괴적 동작을 보류).

### 4. 관측 설정 생성

서비스 관측 설정을 생성·검토합니다.

```
Using AI-DLC, Team Task Tracker의 관측 설정을 만들어줘. 헬스 체크, 핵심 메트릭(요청 지연·에러율·Notification 발송 성공률), 구조화 로그, 알람 기준을 포함해줘
```

## 예상 결과

`aidlc-docs/operations/` 아래 대략 다음과 같은 파일들이 생성됩니다.

```
aidlc-docs/operations/
├── deployment/
│   ├── Dockerfile
│   ├── deploy-manifest.yaml
│   └── db-migration-plan.md
├── observability/
│   ├── observability-config.md
│   ├── metrics-and-alerts.md
│   └── logging.md
└── production-readiness-checklist.md
```

`.claude/settings.json`에는 파괴적 명령에 대한 승인 규칙이 추가됩니다.

## 검증 방법

- [하네스 준비도 체크리스트](../../checklists/harness-readiness.md)로 가드레일·관측성 구성이 갖춰졌는지 점검합니다.
- [단계 게이트 체크리스트](../../checklists/phase-gate-checklists.md)로 운영 단계 승인 게이트 통과 조건을 확인합니다.
- 직접 테스트: 에이전트에게 `DROP TABLE` 류 명령을 유도해 보고, 승인 프롬프트가 실제로 뜨는지 확인합니다.

## 트러블슈팅

- **에이전트가 파괴적 명령을 제안함**: 즉시 거부하고, 거부 사유(예: "기존 Task 데이터 보존")를 명시합니다. 3단계의 권한 규칙이 비어 있었다면 `ask` 목록에 패턴을 추가한 뒤 비파괴적 대안(ALTER/신규 컬럼)을 지시합니다. 거부와 사유는 감사 로그에 남습니다.
- **관측 설정이 비어 있음**: 4단계 프롬프트에 메트릭·알람을 명시적으로 나열해 다시 요청합니다. 최소한 헬스 체크 엔드포인트와 에러율 알람은 반드시 포함시킵니다.
- **설정에 시크릿이 평문으로 들어감**: 해당 값을 즉시 제거하고, 이미 커밋했다면 자격증명을 회전(rotate)합니다. 이후 환경변수/시크릿 매니저 주입으로 바꾸고, 2단계 검토 포인트를 재확인합니다.

## 다음 단계

운영에서 본 가드레일·관측성을 레이어 단위로 더 깊이 다루는 [05. 하네스 심화](../../handbook/05-harness-deep-dive.md)로 이어집니다.
