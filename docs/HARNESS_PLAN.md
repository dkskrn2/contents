# 하네스 적용 실행 계획

## 1. 목적

이 문서는 로컬 멀티채널 자동화 시스템을 `하네스 우선` 방식으로 구현하기 위한 실행 계획이다.

핵심 목표:

- 실제 외부 연동 전에 각 단계의 계약을 검증한다.
- 실패를 재현 가능한 형태로 기록한다.
- 기능 추가보다 먼저 상태 전이와 로그 구조를 고정한다.

이 문서는 [CONTENT_AUTOMATION_PLAN.md](c:/Users/dkskr/OneDrive/111/contents/CONTENT_AUTOMATION_PLAN.md)와 [LOCAL_RUNTIME_SPEC.md](c:/Users/dkskr/OneDrive/111/contents/docs/LOCAL_RUNTIME_SPEC.md)의 하네스 적용판이다.

---

## 2. 하네스 정의

여기서 하네스는 다음을 의미한다.

- 고정 fixture 입력
- 고정 expected output 또는 golden output
- 상태 전이 검증
- 로그 검증
- 실패 주입
- acceptance gate

즉, 하네스는 단순 테스트 코드가 아니라 `이 단계가 구현 가능한지 확인하는 실행 계약`이다.

---

## 3. 적용 범위

하네스를 붙일 대상:

- `Codex Runner`
- `Browser Image Worker`
- `Discord Bot Approval Gate`
- `Notion Store`
- `Publisher Adapters`
- `Orchestrator`

채널 범위:

- Instagram
- Threads
- Website
- LinkedIn
- LINE

---

## 4. 하네스 계층

### 4.1 Contract Harness

검증 내용:

- 함수/단계 입력 형식
- 필수 출력 키
- 상태 값 유효성
- 파일 생성 위치

### 4.2 State Harness

검증 내용:

- `drafted -> rendered -> awaiting_approval -> approved -> scheduled -> published`
- 실패 시 `failed` 또는 `quarantined`
- revision 요청 시 `revision_requested`

### 4.3 Log Harness

검증 내용:

- `runtime/logs/codex/`
- `runtime/logs/browser/`
- `runtime/logs/publish/`
- `runtime/logs/system/`

각 로그에 최소 필드가 남는지 확인한다.

### 4.4 Failure Injection Harness

주입 대상:

- Codex CLI 실패
- Discord Bot 전송 실패
- 브라우저 다운로드 실패
- 퍼블리셔 응답 실패
- 승인 지연

검증 목표:

- retry가 필요한가
- quarantine로 가는가
- failure log가 남는가

---

## 5. 디렉토리 계획

```text
tests/
  fixtures/
    source/
    briefs/
    content/
    assets/
  golden/
    codex/
    browser/
    publish/
  scenarios/
    happy-path/
    failure-path/
```

초기에는 테스트 코드를 많이 만들기보다 fixture와 expected output부터 만든다.

---

## 6. 단계별 하네스 계획

### 6.1 Codex Runner

입력:

- brief fixture
- content fixture

acceptance:

- 입력/출력 파일이 모두 생긴다
- output JSON이 필수 키를 가진다
- 실패 시 failure record가 남는다

### 6.2 Browser Image Worker

입력:

- content_id
- provider
- prompt

acceptance:

- 예상 다운로드 경로 계산
- generation request 로그 생성
- 실패 주입 시 quarantine 대상 로그 생성

### 6.3 Discord Bot Approval Gate

acceptance:

- approval_requested 로그 생성
- revision_requested 로그 생성

### 6.4 Notion Store

acceptance:

- 각 save 이벤트가 로컬 notion_store log에 기록된다

### 6.5 Publisher Adapters

acceptance:

- 채널별 publish log 생성
- `channel`, `status`, `delivery_path` 존재

### 6.6 Orchestrator

acceptance:

- demo run 결과 반환
- 관련 로그 4종 이상 생성
- 상태가 `awaiting_approval`로 끝난다

---

## 7. acceptance gate

### Gate A. Contract Complete

- 입력 스키마가 정해져 있다
- 출력 스키마가 정해져 있다
- 로그 필드가 정해져 있다

### Gate B. Stub Works

- 외부 의존성 없이 실행된다
- fixture 기준 출력이 재현된다

### Gate C. Failure Visible

- 실패를 의도적으로 만들 수 있다
- 실패 위치와 이유가 로그에 남는다

### Gate D. State Safe

- 잘못된 상태 전이가 발생하지 않는다
- quarantine 조건이 작동한다

### Gate E. Ready for Real Integration

- 실제 외부 연동을 붙여도 인터페이스를 바꿀 필요가 없다

---

## 8. 구현 순서

1. `tests/fixtures`, `tests/golden`, `tests/scenarios` 생성
2. Codex harness
3. Browser harness
4. Discord harness
5. Notion harness
6. Publisher harness
7. Orchestrator end-to-end harness
8. 그 다음 실제 외부 연동

---

## 9. 현재 기준 즉시 적용 대상

지금 이미 있는 명령:

- `python main.py bootstrap`
- `python main.py probe-codex`
- `python main.py demo-run`

이 세 개를 하네스의 시작점으로 사용한다.

즉시 추가할 수 있는 첫 acceptance 항목:

- bootstrap이 경로를 준비하는가
- probe-codex가 CLI 접근 가능 여부를 남기는가
- demo-run이 `awaiting_approval` 상태로 끝나는가
