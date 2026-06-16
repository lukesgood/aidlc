# 05. Harness 심화 — 5계층 아키텍처

> **Agent = Model + Harness.** 능력 있는 모델 하나로는 신뢰할 수 있는 에이전트가 되지 않습니다. 이 모듈은 모델을 "실무에서 믿고 맡길 수 있는" 시스템으로 만드는 **하니스 엔지니어링(harness engineering)** 의 5계층을 깊게 다룹니다. 이 핸드북에서 가장 기술적으로 밀도 높은 모듈입니다.

---

## 🎯 학습 목표

- 🔰입문 — **Agent = Model + Harness** 공식과, 프롬프트 → 컨텍스트 → 하니스로 이어지는 **성숙도 사다리(maturity ladder)** 를 설명할 수 있다.
- 🔥심화 — 프로덕션 하니스의 **5계층(Tool Orchestration / Verification Loops / Context & Memory / Guardrails / Observability)** 각각이 무엇을 하고, 왜 필요하며, Claude Code의 어떤 기능으로 구현되는지 말할 수 있다.
- 🔥심화 — 모델의 3가지 실패 모드를 어떤 계층이 막는지 매핑할 수 있다.
- 🔥심화 — Claude Code 위에 **조직 고유의 커스텀 하니스 레이어**(hooks · CLAUDE.md · permission · subagents · MCP)를 얹는 방법을 안다.

---

## 🧠 핵심 개념 (영문 병기)

- **Model(모델)**: 상태가 없는(stateless) 토큰 예측기. 순수한 추론 능력 그 자체이며, 기억도 도구도 안전장치도 없다.
- **Harness(하니스)**: 모델을 둘러싼 **런타임 소프트웨어 인프라**. 도구 호출 분배(tool dispatch), 컨텍스트 관리, 안전 강제를 조율한다. 같은 모델이라도 하니스가 다르면 전혀 다른 에이전트가 된다.
- **성숙도 사다리(maturity ladder)**: ① **프롬프트 엔지니어링(prompt engineering)** — 한 번의 지시문을 잘 쓰기 → ② **컨텍스트 엔지니어링(context engineering)** — 모델에 들어가는 정보 전체를 설계 → ③ **하니스 엔지니어링(harness engineering)** — 모델을 감싼 실행 시스템을 설계. 우리는 지금 3단계에 있다.

> 📌 "harness engineering"이라는 용어는 **Mitchell Hashimoto(2026년 2월)** 가 대중화했고, 수 주 안에 OpenAI와 Anthropic이 각자의 확장 글을 냈다. 즉 이건 특정 벤더의 마케팅이 아니라 업계가 수렴하고 있는 공통 어휘다.

---

## 🪜 단계적 절차 — 프로덕션 5계층

각 계층을 **무엇을 / 왜 / Claude Code 기능 / Team Task Tracker 예시** 로 본다. 예제 도메인은 **Team Task Tracker(팀 할 일 관리 서비스)** — Task / User / Assignment / Notification 이다.

### 1) Tool Orchestration (도구 오케스트레이션)

- **무엇을**: 어떤 도구를(파일 편집·테스트 실행·검색·셸) 어떤 순서로 고르고 엮을지 결정하고, 도구가 에러를 뱉으면 **동적으로 복구(dynamic error recovery)** 한다.
- **왜**: 모델은 "무엇을 하고 싶은지"는 알지만, 실제 도구 호출·재시도·실패 처리는 하니스가 떠맡아야 일관성이 생긴다.
- **Claude Code 기능**: 내장 도구 디스패치(Edit/Write/Bash/Grep), 도구별 결과를 다음 단계 입력으로 되먹임, 셸 에러 시 자동 재시도.
- **Team Task Tracker 예시**: "Task에 due_at 필드 추가" 요청 시 → `models.py` 편집 → `pytest` 실행 → 마이그레이션 누락으로 실패 → 하니스가 실패 로그를 받아 마이그레이션 스크립트를 추가하고 다시 테스트. 사람이 일일이 다음 도구를 지시하지 않는다.

### 2) Verification Loops (검증 루프)

- **무엇을**: 작업이 끝난 뒤가 아니라 **실행 도중(during execution)** 자동 검사를 돌린다 — 유닛 테스트, 자기 비평(self-critique), 린트.
- **왜**: 모델은 "다 됐다"고 믿는 경향이 있다(아래 실패 모드 참고). 증거 기반 정지(stop-on-evidence)를 강제해야 한다.
- **Claude Code 기능**: `PostToolUse` hook으로 편집 직후 테스트 자동 실행, 서브에이전트를 이용한 self-review.
- **Team Task Tracker 예시**: `AssignmentService.assign()` 을 구현하면 hook이 즉시 `pytest -q tests/test_task_assign.py` 를 돌려 "한 Task에 같은 User 중복 배정 금지" 불변식을 검증. 통과 전엔 다음 유닛으로 못 넘어간다.

### 3) Context & Memory (컨텍스트 & 메모리)

- **무엇을**: 코드베이스를 인덱싱하고, 세션을 넘어 히스토리와 결정을 **영속화(persist across sessions)** 한다.
- **왜**: 모델은 상태가 없으므로, 어제의 결정과 도메인 규칙을 매번 다시 떠먹여야 한다. 이게 안 되면 컨텍스트 드리프트(context drift)가 생긴다.
- **Claude Code 기능**: `CLAUDE.md` 프로젝트 메모리, `aidlc-docs/` 설계·결정 산출물, **MCP(Model Context Protocol)** 리소스로 외부 지식 연결.
- **Team Task Tracker 예시**: `CLAUDE.md`에 "Assignment는 Task↔User 다대다 엔티티이며 Task에 user_id를 직접 두지 않는다"를 적어두면, 새 세션에서도 모델이 이 결정을 깨지 않는다. 회의 노트·티켓은 MCP 리소스로 끌어온다.

### 4) Guardrails (가드레일)

- **무엇을**: 권한 모델, 예산 한도(budget limit), 사람 승인 게이트(human-approval gate)로 **파괴적 행위를 사전 차단**한다.
- **왜**: 자율성이 높을수록 사고의 폭도 커진다. `rm -rf`, 프로덕션 DB 변경, force push는 사람 승인 뒤에만 일어나야 한다.
- **Claude Code 기능**: `settings.json`의 `permissions`(`allow`/`ask`/`deny` 배열), `Bash(...)`·`Write(...)` 매처, `PreToolUse` hook으로 커스텀 차단.
- **Team Task Tracker 예시**: `Bash(pytest:*)`는 자동 허용, `Bash(rm:*)`·`Bash(git push:*)`·프로덕션 마이그레이션은 `ask`로 승인 요구, `.env`·`secrets/`는 `deny`로 읽기 금지.

### 5) Observability (관측 가능성)

- **무엇을**: 텔레메트리와 감사 로그(audit log)로 **AI의 의사결정을 외부에 노출**해 디버깅·회귀 추적을 가능하게 한다.
- **왜**: 무엇을, 왜 했는지 보이지 않으면 실패를 재현하거나 회귀를 잡을 수 없다. "왜 이 파일을 지웠지?"에 답할 수 있어야 한다.
- **Claude Code 기능**: OpenTelemetry 연동(`CLAUDE_CODE_ENABLE_TELEMETRY=1`, `OTEL_EXPORTER_OTLP_ENDPOINT`), 모든 도구 호출을 로그 파일에 append하는 `PostToolUse` 로깅 hook.
- **Team Task Tracker 예시**: 모든 도구 호출을 `~/.claude/action.log`에 남겨, "Notification 발송 로직이 언제부터 깨졌나"를 시간순으로 추적.

---

## 🧯 막아야 할 모델 실패 모드 → 계층 매핑

Anthropic이 정리한 모델의 구조적 약점은, 각각 특정 하니스 계층으로 상쇄된다.

| 실패 모드(failure mode) | 증상 | 막는 계층 |
|---|---|---|
| **Victory declaration bias(성급한 완료 선언)** | 검증 없이 "다 됐습니다" 선언 | ② Verification Loops — 테스트 증거 전엔 완료 아님 |
| **Context anxiety(컨텍스트 불안)** | 정보가 부족하면 추측으로 메우거나 엉뚱한 가정을 한다 | ③ Context & Memory — 결정·규칙을 영속화해 추측 제거 |
| **One-shotting overreach(원샷 과욕)** | 전부를 한 번의 거대한 단계로 처리 → 엉킨 코드 | ① Tool Orchestration(작은 단계로 분해) + ④ Guardrails(승인 게이트로 제동) |

> 관측 가능성(⑤)은 이 세 가지를 **사후에 잡아내는** 안전망이다. 어떤 실패가 새어나가도 로그로 재구성할 수 있다.

---

## 📉 왜 하니스가 핵심인가 — ~65% 통계

엔터프라이즈 AI 도입 실패의 **약 65%는 모델이 아니라 하니스 결함(harness defect)** 에서 나온다. 더 똑똑한 모델을 끼운다고 해결되지 않는다는 뜻이다. 세 가지 대표 결함:

- **컨텍스트 드리프트(context drift)**: 세션이 길어지며 원래 목표·제약이 흐려진다 → ③ Context & Memory로 대응.
- **스키마 정렬 실패(schema misalignment)**: 도구의 입출력 스키마와 모델의 기대가 어긋나 호출이 깨진다 → ① Tool Orchestration으로 대응.
- **상태 퇴화(state degradation)**: 누적된 부분 상태가 모순을 일으킨다 → ② Verification Loops + ⑤ Observability로 조기 발견.

**결론: 가드레일(④)과 검증(②)은 프로덕션 전 타협 불가(non-negotiable) 요소다.**

---

## 🛠️ Claude Code 위에 커스텀 하니스 레이어 얹기

실무 권장 패턴은 **잘 만들어진 기성 하니스(Claude Code) 위에 조직 고유 레이어를 한 겹 더 얹는** 것이다. 처음부터 하니스를 만들지 마라.

| 우리가 얹는 것 | Claude Code 메커니즘 | 담당 계층 |
|---|---|---|
| 도메인 규칙·결정 메모리 | `CLAUDE.md`, `aidlc-docs/`, MCP 리소스 | ③ Context & Memory |
| 편집 후 자동 테스트 | `PostToolUse` hook | ② Verification |
| 파괴적 명령 승인 게이트 | `settings.json` permissions(`ask`/`deny`) | ④ Guardrails |
| 도구 호출 감사 로그 | 로깅 hook + OTEL | ⑤ Observability |
| 코드 리뷰 전담 검수자 | `.claude/agents/reviewer.md` 서브에이전트 | ② + ④ |

> 더 깊이 커스터마이즈하려면 **Claude Agent SDK** 로 하니스 자체를 빌드·확장할 수 있다. 다만 대부분의 팀에는 "기성 하니스 + 얇은 커스텀 레이어"가 정답이다.

---

## 🔗 AIDLC 단계와의 매핑

5계층은 AI-DLC의 세 국면에 자연스럽게 대응된다.

| AIDLC 국면 | 주로 작동하는 계층 | 관련 모듈 |
|---|---|---|
| **Inception(인셉션)** | ③ Context & Memory — 요구사항·결정을 적재 | [02-inception.md](02-inception.md) |
| **Construction(컨스트럭션)** | ① Tool Orchestration + ② Verification | [03-construction.md](03-construction.md) |
| **Operations(오퍼레이션)** | ④ Guardrails + ⑤ Observability | [04. Operations](04-operations.md) |

---

## 🧪 실습 연결

직접 Team Task Tracker 리포에 **작은 커스텀 하니스**(메모리 룰 · 검증 hook · 가드레일 · 로깅 · 리뷰 서브에이전트)를 얹어 봅니다 → [../labs/lab-04-harness/README.md](../labs/lab-04-harness/README.md)

프로덕션 전 점검: [../checklists/harness-readiness.md](../checklists/harness-readiness.md)

---

## ✅ 셀프 체크

- [ ] Agent = Model + Harness를 설명하고, 모델과 하니스의 역할을 구분할 수 있다.
- [ ] 성숙도 사다리(프롬프트 → 컨텍스트 → 하니스)에서 우리가 3단계에 있음을 안다.
- [ ] 5계층 각각을 무엇을/왜/Claude Code 기능으로 한 문장씩 설명할 수 있다.
- [ ] 3가지 실패 모드를 막는 계층을 매핑할 수 있다.
- [ ] AI 실패의 ~65%가 하니스 결함이며, 드리프트·스키마 정렬·상태 퇴화가 대표 유형임을 안다.
- [ ] 가드레일과 검증이 프로덕션 전 타협 불가임을 안다.
- [ ] Claude Code 위에 커스텀 레이어를 얹는 5가지 메커니즘을 댈 수 있다.

---

## 🧭 다음 단계

- 다음 → [06. 팀 도입 가이드](06-team-adoption.md) — 이 하니스 관점을 팀 차원에서 정착시키기
- 실습 → [Lab 04 — 커스텀 하네스 만들기](../labs/lab-04-harness/README.md)
- 용어 정리 → [99-glossary.md](99-glossary.md)

---

## 📚 출처

- **Harness Engineering** — Mitchell Hashimoto(2026-02)가 대중화한 용어; OpenAI·Anthropic의 후속 확장 글. Agent = Model + Harness, 성숙도 사다리, 5계층(Tool Orchestration / Verification / Context & Memory / Guardrails / Observability).
- **Anthropic** — 모델 실패 모드(victory declaration bias, context anxiety, one-shotting overreach).
- 엔터프라이즈 AI 실패의 ~65%가 하니스 결함(context drift, schema misalignment, state degradation)이라는 산업 분석.
- **Claude Code 문서** — permissions, hooks(PreToolUse/PostToolUse), CLAUDE.md 메모리, 서브에이전트, MCP, OpenTelemetry. **Claude Agent SDK** — 하니스 빌드·확장.
- **awslabs/aidlc-workflows (MIT-0)** — Inception / Construction / Operations 국면 정의.
