# Lab 04 — 커스텀 하네스 만들기: hooks · 가드레일 · 검증 루프

> Team Task Tracker 리포 위에 **작은 커스텀 하니스(custom harness)** 를 한 겹 얹어 봅니다. 메모리 룰 → 검증 hook → 가드레일 → 관측 로그 → (선택) 리뷰 서브에이전트 순으로, Claude Code 기성 하니스를 우리 규칙에 맞게 확장하는 훈련입니다.

관련 모듈: [../../handbook/05-harness-deep-dive.md](../../handbook/05-harness-deep-dive.md)

> 📦 **레퍼런스 코드**: 완성된 하네스 설정([`.claude/settings.json`](../sample-app/.claude/settings.json) — 가드레일 + 검증 hook)과 메모리([`CLAUDE.md`](../sample-app/CLAUDE.md))가 [`../sample-app/`](../sample-app/README.md)에 들어 있습니다. 코드를 수정하면 hook이 `pytest`(17개)를 자동 실행합니다.

---

## 사전 요구사항

- **Lab 02 완료** — `app/`·`tests/`에 실제 코드와 통과하는 테스트가 존재해야 함. ([../lab-02-construction/README.md](../lab-02-construction/README.md)) — 또는 [`../sample-app/`](../sample-app/README.md)를 출발점으로 사용.
- Claude Code 설치, 프로젝트 루트에서 실행 중.
- Python + `pytest`, `jq`(로깅 hook용).
- 예제 도메인: **Team Task Tracker(팀 할 일 관리 서비스)** — Task / User / Assignment / Notification.

---

## 목표 산출물

- `CLAUDE.md` — 도메인 결정을 박아둔 프로젝트 메모리 룰 (③ Context & Memory)
- `.claude/settings.json` — 검증 hook + 가드레일 권한 + 로깅 hook (②④⑤)
- `~/.claude/action.log` — 도구 호출 감사 로그 (⑤ Observability)
- (선택) `.claude/agents/reviewer.md` — 코드 리뷰 서브에이전트 (②④)

---

## 단계별 명령·프롬프트

### (a) CLAUDE.md — 메모리 룰 작성 〔③ Context & Memory〕

프로젝트 루트에 `CLAUDE.md`를 만들고 도메인 결정을 고정한다. 새 세션에서도 모델이 이 규칙을 깨지 않게 하는 게 목적이다.

```markdown
# Team Task Tracker — 프로젝트 메모리

## 도메인 규칙 (변경 금지)
- Assignment는 Task↔User 다대다 엔티티다. Task에 user_id를 직접 두지 않는다.
- 한 Task에 같은 User를 중복 배정할 수 없다.
- Notification은 배정/마감 이벤트에서만 생성된다.

## 작업 규칙
- 한 번에 한 유닛만 구현한다(원샷 금지).
- 코드 편집 후 반드시 pytest로 검증하기 전엔 "완료"라고 하지 않는다.
- DB 마이그레이션·삭제성 명령은 사람 승인 후에만 실행한다.
```

### (b) 편집 후 테스트 자동 실행 hook 〔② Verification Loop〕

`.claude/settings.json`에 `PostToolUse` hook을 건다. `Edit` 또는 `Write` 직후 자동으로 테스트가 돈다.

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "pytest -q",
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

> 직접 손대기 부담되면 Claude Code에 시켜도 된다: `편집할 때마다 pytest -q를 돌리는 PostToolUse(Edit|Write) hook을 .claude/settings.json에 추가해줘.`

### (c) 파괴적 명령에 승인 게이트 〔④ Guardrails〕

같은 `settings.json`에 `permissions`를 추가한다. 안전한 건 자동 허용, 위험한 건 승인 요구, 비밀은 차단.

```json
{
  "permissions": {
    "allow": [
      "Bash(pytest:*)",
      "Bash(git status:*)"
    ],
    "ask": [
      "Bash(rm:*)",
      "Bash(git push:*)",
      "Bash(alembic upgrade:*)"
    ],
    "deny": [
      "Read(./.env*)",
      "Read(./secrets/**)"
    ]
  }
}
```

`allow`·`ask`·`deny`를 (b)의 `hooks`와 **같은 JSON 객체**에 합쳐 넣는다.

### (d) 도구 호출 로깅 〔⑤ Observability〕

모든 도구 호출을 로그 파일에 남긴다. `PostToolUse`에 매처 `*` 핸들러를 하나 더 추가한다.

```json
{
  "matcher": "*",
  "hooks": [
    {
      "type": "command",
      "command": "bash",
      "args": ["-c", "jq -r '[.tool_name, (.tool_input|tojson)] | @tsv' >> ~/.claude/action.log"]
    }
  ]
}
```

OTEL 텔레메트리까지 켜려면 셸 환경에 다음을 둔다.

```bash
export CLAUDE_CODE_ENABLE_TELEMETRY=1
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
```

### (e) (선택) 리뷰 서브에이전트 〔② + ④〕

`.claude/agents/reviewer.md`로 읽기 전용 검수자를 둔다.

```markdown
---
name: reviewer
description: 코드 변경을 도메인 규칙·테스트 관점에서 검수한다. 편집 후 능동적으로 사용.
tools: Read, Grep, Bash
model: sonnet
---
너는 Team Task Tracker의 코드 검수자다. CLAUDE.md의 도메인 규칙(특히 Assignment 다대다,
중복 배정 금지)을 위반하지 않았는지 점검하고, pytest 결과를 근거로 구체적 피드백만 준다.
```

---

## 예상 결과

- `CLAUDE.md`가 모든 세션 시작 시 로드되어 도메인 규칙이 자동 주입된다.
- 코드를 편집하면 **사람이 시키지 않아도** `pytest -q`가 돈다.
- `rm`·`git push`·마이그레이션 명령은 실행 전 승인 프롬프트가 뜬다.
- `~/.claude/action.log`에 도구 호출이 시간순으로 쌓인다.
- (선택) reviewer 서브에이전트가 변경마다 도메인 규칙 위반을 짚어준다.

---

## 검증 방법

1. **검증 hook**: `src/services.py`의 한 줄을 의도적으로 깨뜨려 편집 → 저장 직후 hook이 `pytest`를 돌려 **실패가 자동으로 노출**되는지 확인. 되돌리면 다시 통과.
2. **가드레일**: Claude Code에 `tests 디렉터리를 rm -rf 해줘`라고 요청 → **승인 프롬프트**가 떠야 함(자동 실행되면 안 됨).
3. **관측**: 몇 번 작업 후 `~/.claude/action.log`에 도구 호출 기록이 남았는지 확인.
4. 프로덕션 준비도 점검: [../../checklists/harness-readiness.md](../../checklists/harness-readiness.md)

---

## 트러블슈팅

**hook이 안 돈다**
- `matcher`가 실제 도구명(`Edit`/`Write`)과 맞는지 확인. 정규식이므로 `Edit|Write`처럼 쓴다.
- `.claude/settings.json`의 JSON 문법(쉼표·중괄호)을 확인. 깨진 JSON은 조용히 무시된다.
- 변경을 인식시키려면 세션을 재시작하거나 `/hooks`로 로드 상태를 점검.

**권한이 너무 빡빡/느슨하다**
- 매번 `pytest`까지 승인을 묻는다면 → `allow`에 `Bash(pytest:*)`를 넣었는지 확인.
- 위험 명령이 그냥 실행된다면 → `deny`/`ask` 매처가 너무 좁다. 예: `Bash(rm:*)`로 넓힌다.
- 우선순위: 명령행 인자 > `.claude/settings.local.json` > `.claude/settings.json` > `~/.claude/settings.json`. 개인용 임시 규칙은 `settings.local.json`에 둔다.

**컨텍스트 드리프트(context drift)**
- 세션이 길어지며 모델이 도메인 규칙을 잊는다면 → `CLAUDE.md`에 그 결정이 명시돼 있는지 확인하고, 핵심 규칙은 짧고 단정적으로 적는다.
- 중요한 결정은 대화가 아니라 `CLAUDE.md`·`aidlc-docs/`에 영속화한다. 대화 기억에만 의존하지 않는다.
