# Lab 00 — 환경 설정: Claude Code + AI-DLC 규칙 설치

> 🔰입문 · 이 실습은 이후 모든 랩의 출발점입니다. 여기서 만든 프로젝트 폴더와 규칙(rules)을 계속 재사용합니다.

이 랩에서는 **클로드 코드(Claude Code)** 에이전트에 **AI-DLC**(AI-Driven Development Life Cycle) 규칙을 설치하고, `Using AI-DLC` 명령으로 워크플로를 호출할 수 있는 상태를 만듭니다. 러닝 예제는 **팀 할 일 관리 서비스(Team Task Tracker)** 입니다.

---

## 사전 요구사항

- **Claude Code 설치**: Anthropic의 AI 코딩 에이전트(CLI/데스크톱/IDE 확장)입니다. 웹에서는 [claude.ai/code](https://claude.ai/code)에서 사용할 수 있고, 로컬 사용 시 공식 안내에 따라 CLI 또는 IDE 확장을 설치합니다. 설치 후 터미널에서 `claude --version`이 동작하면 준비 완료입니다.
- **Git**: `git --version`으로 설치 확인.
- **프로젝트 폴더**: 아래 단계에서 직접 생성합니다.
- **인터넷 접속**: GitHub Releases에서 규칙 묶음을 내려받습니다.

## 목표 산출물

- `CLAUDE.md`에 AI-DLC 규칙이 병합된 **`team-task-tracker/` 프로젝트 폴더**
- 프로젝트에서 클로드 코드를 열고 `Using AI-DLC ...`를 실행할 수 있는 상태

---

## 단계별 명령·프롬프트

### 1) 프로젝트 폴더 생성 및 Git 초기화

```bash
mkdir -p ~/aidlc/team-task-tracker
cd ~/aidlc/team-task-tracker
git init
```

### 2) 최신 AI-DLC 규칙 릴리스 내려받기 및 압축 해제

[awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows)(라이선스 MIT-0)의 **Releases** 페이지에서 최신 `ai-dlc-rules-v*.zip`을 받습니다. 브라우저로 받아도 되고, `gh` CLI가 있다면 아래처럼 받을 수 있습니다.

```bash
# gh CLI 사용 시 (없으면 Releases 페이지에서 수동 다운로드)
cd ~/aidlc/team-task-tracker
gh release download --repo awslabs/aidlc-workflows --pattern 'ai-dlc-rules-v*.zip'

# 압축 해제
unzip ai-dlc-rules-v*.zip -d aidlc-rules
ls aidlc-rules
```

압축을 풀면 핵심 규칙 파일 `core-workflow.md`, 단계별(rule-details) 규칙, 보안·테스트·복원력(resiliency) 확장, 그리고 스크립트(`aidlc-evaluator`, `aidlc-designreview`)가 보입니다.

### 3) 규칙을 `CLAUDE.md`로 병합 (Claude Code용)

클로드 코드는 프로젝트의 **`CLAUDE.md`**(또는 `.claude/CLAUDE.md`)를 프로젝트 메모리로 읽습니다. AI-DLC 규칙을 이 파일에 넣어야 에이전트가 워크플로를 따릅니다.

```bash
cd ~/aidlc/team-task-tracker

# 핵심 워크플로 규칙을 CLAUDE.md로 복사
cp aidlc-rules/core-workflow.md CLAUDE.md

# (선택) 단계별/확장 규칙을 한 파일로 합치고 싶다면 이어붙이기
# cat aidlc-rules/rule-details/*.md >> CLAUDE.md
```

> 이미 `CLAUDE.md`가 있다면 덮어쓰지 말고 **내용을 병합**하세요. 기존 메모리는 그대로 두고 AI-DLC 규칙 블록을 아래에 이어붙이면 됩니다.

### 4) 스모크 테스트로 검증

프로젝트 폴더에서 클로드 코드를 엽니다.

```bash
cd ~/aidlc/team-task-tracker
claude
```

다음 프롬프트를 실행합니다.

```text
Using AI-DLC, 이 프로젝트로 무엇을 할 수 있는지 알려줘
```

에이전트가 AI-DLC 워크플로(요구사항→설계→구현→운영 단계, 객관식 질문, 실행 계획 승인)를 **인지하고 설명**하면 설치가 정상입니다.

---

## 예상 결과

- 프로젝트 루트에 AI-DLC 규칙이 담긴 **`CLAUDE.md`** 존재
- 스모크 테스트에서 에이전트가 AI-DLC 워크플로를 언급
- `aidlc-docs/` 폴더는 아직 없음 — 다음 랩에서 **첫 실제 실행** 시 `aidlc-docs/{requirements,design,implementation,operations}/`가 생성됩니다.

## 검증 방법 (체크리스트)

- [ ] `git status`가 `team-task-tracker`에서 정상 동작
- [ ] `CLAUDE.md`가 존재하고 AI-DLC 규칙 내용을 포함
- [ ] 프로젝트에서 `claude` 실행 시 폴더가 정상 인식됨
- [ ] `Using AI-DLC ...` 프롬프트에 AI-DLC 워크플로로 응답

---

## 트러블슈팅

- **에이전트가 AI-DLC를 무시함**: 규칙이 `CLAUDE.md`에 들어있지 않거나 경로가 틀린 경우입니다. 파일 위치가 프로젝트 루트(`./CLAUDE.md`) 또는 `./.claude/CLAUDE.md`인지, 내용에 `core-workflow.md` 규칙이 포함됐는지 확인하세요. 다른 폴더에서 클로드 코드를 열면 메모리가 로드되지 않습니다.
- **릴리스를 찾을 수 없음**: [Releases 페이지](https://github.com/awslabs/aidlc-workflows/releases)에서 자산 이름이 `ai-dlc-rules-v*.zip` 형식인지 확인하고, `gh` 미설치 시 브라우저로 직접 받으세요.
- **클로드 코드가 프로젝트를 못 열음**: 반드시 프로젝트 폴더 안(`cd ~/aidlc/team-task-tracker`)에서 `claude`를 실행하세요. 상위 폴더에서 열면 `CLAUDE.md`가 적용되지 않습니다.

---

🧭 **다음 단계** → [../lab-01-inception/README.md](../lab-01-inception/README.md)
