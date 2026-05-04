# 프로젝트 개요

이 프로젝트는 로컬 우선 방식의 멀티채널 콘텐츠 자동화 런타임이다.

핵심 목표는 외부 콘텐츠나 내부 아이디어를 그대로 복사해 발행하는 것이 아니라, 여러 소스에서 신호를 수집하고 패턴을 추출한 뒤 한국어 콘텐츠 브리프와 초안을 만들고, 사람의 승인 절차를 거쳐 여러 채널에 발행할 수 있는 운영 시스템을 만드는 것이다.

현재 구현은 완전한 상용 자동 발행 시스템이라기보다, 다음 흐름을 검증하는 하네스 중심의 초기 런타임에 가깝다.

```text
소스 수집
  -> 패턴 추출
  -> 콘텐츠 브리프 생성
  -> 채널별 초안/렌더 생성
  -> Discord 승인
  -> 발행 큐 등록
  -> 채널별 발행
  -> Notion/로컬 로그에 상태 기록
```

## 만들려는 것

이 프로젝트가 만들려는 것은 콘텐츠 제작 도구 하나가 아니라, 콘텐츠 운영 파이프라인이다.

주요 방향은 다음과 같다.

- 미리 설정한 Website 에서 특정 주기마다 참고할 만한 콘텐츠 소스를 수집한다.
- 수집한 소스에서 주제, 각도, 훅, 형식, 근거, CTA, 채널 적합도를 추출한다.
- 추출한 패턴을 바탕으로 한국어 콘텐츠 브리프를 만든다.
- 브리프를 Website, LinkedIn, Threads, Instagram, LINE에 콘텐츠를 생성한다
- 자동 발행 전에 Discord에서 승인, 수정 요청, 거절을 처리한다.
- 승인된 콘텐츠만 발행 큐에 넣고 채널별 발행 어댑터를 통해 발행한다.
- 모든 상태, 실패, 산출물을 Notion과 로컬 `runtime` 디렉터리에 기록한다.

즉, 이 프로젝트의 중심은 “AI가 글을 쓰는 것”이 아니라 “콘텐츠 발굴, 생성, 승인, 발행, 실패 추적을 안정적인 운영 흐름으로 묶는 것”이다.


## 주요 모듈

### 1. CLI 진입점

관련 파일:

- `main.py`
- `src/content_automation/cli.py`

`main.py`는 UTF-8 표준 입출력을 설정하고 `content_automation.cli.main()`을 실행한다.

`cli.py`는 전체 런타임의 명령어 진입점이다. 주요 명령은 다음과 같다.

- `bootstrap`: 런타임 디렉터리 생성
- `probe-codex`: Codex CLI 실행 가능 여부 확인
- `probe-notion`: Notion 연결 확인
- `bootstrap-notion`: Notion 데이터베이스 스키마 생성
- `probe-discord`: Discord 승인 게이트 설정 확인
- `run-discord-interactions-server`: Discord 버튼 승인 서버 실행
- `discover-sources`: 소스 파일에서 SourceItem 생성
- `extract-patterns`: 소스에서 패턴 신호 추출
- `generate-briefs`: 패턴 신호에서 콘텐츠 브리프 생성
- `compose-drafts`: 브리프에서 콘텐츠 초안과 채널 렌더 생성
- `run-source-pipeline`: 수집 리포트 하나를 전체 생성 파이프라인에 태움
- `run-publish-queue`: 승인된 콘텐츠 발행 큐 처리
- `run-revisions`: 수정 요청된 콘텐츠 재작성
- `demo-run`: 전체 승인 흐름을 스텁 기반으로 시연

### 2. 설정과 런타임 경로

관련 파일:

- `src/content_automation/settings.py`
- `src/content_automation/paths.py`
- `config/.env`
- `runtime/`

`settings.py`는 `config/.env`와 환경변수에서 Notion, Discord, Codex, Chrome, 채널 API 토큰, 하네스 실패 주입 값을 읽는다.

`paths.py`는 `runtime` 내부 구조를 만든다. 주요 디렉터리는 다음과 같다.

- `runtime/work/codex-input`: Codex 작업 입력 JSON
- `runtime/work/codex-output`: Codex 작업 출력 JSON
- `runtime/logs/codex`: Codex 관련 로그
- `runtime/logs/system`: Notion, Discord, orchestrator 등 시스템 로그
- `runtime/logs/browser`: 브라우저 자동화 로그
- `runtime/logs/publish`: 발행 로그
- `runtime/cache`: 로컬 캐시와 인덱스
- `runtime/exports`: 최종 또는 중간 산출물

### 3. 데이터 모델

관련 파일:

- `src/content_automation/models.py`
- `schemas/*.schema.json`

핵심 데이터 단위는 다음과 같다.

- `SourceItem`: 수집된 원천 콘텐츠. URL, 작성자, 원문 발췌, 주제 힌트, 플랫폼 힌트를 포함한다.
- `PatternSignal`: 소스에서 뽑은 콘텐츠 신호. 주제, 각도, 훅, 포맷, 근거, 톤, CTA, 채널 적합도를 포함한다.
- `Brief`: 실제 콘텐츠 제작 전 기획 단위. 목표, 대상, 주제, 각도, 훅, 핵심 메시지, CTA, 채널 계획을 포함한다.
- `ContentItem`: 발행 대상 콘텐츠. 제목, 헤드라인, 본문, 채널별 렌더, 상태, 승인 상태를 포함한다.
- `Asset`: 생성 이미지나 업로드 자산의 경로, URL, checksum, provenance를 추적한다.
- `PublishAttempt`: 채널별 발행 시도와 결과를 기록한다.
- `FailureRecord`: 실패 위치, 에러 타입, 메시지, 재시도 수를 기록한다.

상태 흐름은 대략 다음과 같다.

```text
discovered
  -> analyzed
  -> briefed
  -> drafted
  -> awaiting_approval
  -> approved
  -> scheduled
  -> published
```

실패나 거절이 발생하면 `failed`, `revision_requested`, `quarantined`, `partially_published` 상태로 이동한다.

### 4. 소스 수집과 watchlist

관련 파일:

- `src/content_automation/source_discovery.py`
- `src/content_automation/watchlist_loader.py`
- `src/content_automation/watchlist_collectors.py`
- `src/content_automation/youtube_transcript_ingest.py`
- `src/content_automation/instagram_post_ingest.py`
- `src/content_automation/instagram_carousel_ingest.py`
- `src/content_automation/lilys_reel_ingest.py`
- `src/content_automation/lilys_url_ingest.py`
- `config/watchlists/*.seed.json`

이 영역은 콘텐츠 소재를 가져오는 계층이다.

`watchlist_loader.py`는 JSON seed 파일을 읽어 watcher profile로 변환한다. 각 watcher는 채널, 핸들, URL, 티어, 선정 이유, 주제 태그, 수집 전략, 권위/활동/참여 지표를 가진다.

`watchlist_collectors.py`는 웹페이지, YouTube 채널, Instagram 프로필에서 후보 링크와 본문을 추출해 SourceItem 또는 수집 리포트로 저장한다.

Instagram 정책 문서상 이 프로젝트는 Instagram 원본 미디어 재사용이 아니라 훅, CTA, 레이아웃, 캡션 구조 같은 신호 추출을 목표로 한다.

### 5. 패턴 추출

관련 파일:

- `src/content_automation/pattern_extractor.py`
- `src/content_automation/codex_runner.py`
- `schemas/pattern_signal.schema.json`

`PatternExtractorService`는 SourceItem을 Codex 작업으로 넘겨 PatternSignal을 만든다.

추출 대상은 다음과 같다.

- topic
- angle
- hook_type
- format_type
- evidence_type
- tone
- visual_style
- cta_type
- estimated_depth
- channel_fit
- confidence

Codex 실행은 `CodexRunner`가 담당한다. 기본은 `CODEX_CLI_MODE=stub`이며, 실제 Codex CLI를 호출하려면 `CODEX_CLI_MODE=exec`를 사용한다.

### 6. 브리프 생성과 포맷 라우팅

관련 파일:

- `src/content_automation/brief_generator.py`
- `schemas/brief.schema.json`

`BriefGeneratorService`는 PatternSignal을 콘텐츠 브리프로 변환한다.

`FormatRouter`는 신호를 보고 다음을 결정한다.

- 목표: `lead`, `reach`, `save`, `click`
- 대상 독자: `founder`, `designer`, `marketer`, `operator`
- 채널 계획
- 포맷 패밀리: `insight_post`, `carousel`, `short_text`, `article`
- 훅과 CTA 방향
- 점수 힌트

브리프의 사용자-facing 필드는 한국어로 생성하도록 설계되어 있다.

### 7. 초안 작성과 채널 렌더링

관련 파일:

- `src/content_automation/draft_composer.py`
- `src/content_automation/channel_renderers.py`
- `src/content_automation/templates/channels/*.html`

`DraftComposerService`는 Brief를 ContentItem으로 바꾸고, 채널별 HTML 렌더를 생성한다.

생성 산출물은 다음에 저장된다.

- `runtime/exports/draft_packages.json`
- `runtime/exports/channel-renders/{content_id}/website.html`
- `runtime/exports/channel-renders/{content_id}/linkedin.html`
- `runtime/exports/channel-renders/{content_id}/threads.html`
- `runtime/exports/channel-renders/{content_id}/instagram.html`
- `runtime/exports/channel-renders/{content_id}/line.html`

`ChannelRendererService`는 같은 ContentItem을 채널별 표현 방식으로 바꾼다.

- Website: 긴 글/랜딩형 HTML
- LinkedIn: 카드형 섹션
- Threads: 짧은 카드/스레드형 구조
- Instagram: 캐러셀 슬라이드형 HTML
- LINE: 짧은 메시지형 HTML

### 8. 승인 게이트

관련 파일:

- `src/content_automation/discord_gate.py`
- `src/content_automation/discord_interactions.py`
- `scripts/run_discord_interactions_server.py`
- `render.yaml`

Discord는 자동 발행 전 사람의 결정을 받는 게이트다.

승인 방식은 두 가지다.

- Discord 메시지 버튼: `Approve`, `Revise`, `Reject`
- 텍스트 명령 또는 반응 기반 결정

결정 결과는 다음처럼 반영된다.

- approve: 콘텐츠 상태를 `approved`로 변경하고 발행 큐에 등록한다.
- revise: 상태를 `revision_requested`로 바꾸고 수정 지시를 기다린다.
- reject: 상태를 `quarantined`로 바꾼다.

`render.yaml`은 Discord interactions 서버를 Render 웹 서비스로 띄우기 위한 설정이다.

### 9. 수정 루프

관련 파일:

- `src/content_automation/revision_runner.py`
- `src/content_automation/notion_store.py`
- `src/content_automation/discord_gate.py`

수정 요청이 들어오면 Notion 또는 로컬 캐시에 `revision_reason`이 기록된다.

`run-revisions` 명령은 `revision_requested` 상태의 콘텐츠를 찾아 수정 지시를 Codex 작업으로 넘기고, 새 revision을 만든다. 수정된 콘텐츠는 다시 승인 흐름으로 돌아간다.

### 10. 발행 큐와 발행 어댑터

관련 파일:

- `src/content_automation/publish_queue.py`
- `src/content_automation/publish_runner.py`
- `src/content_automation/publishers.py`

`PublishQueue`는 승인된 콘텐츠를 `runtime/cache/publish_jobs.json`에 큐로 저장한다.

idempotency key는 다음 형식이다.

```text
{content_id}:r{revision_number}
```

같은 revision이 중복 발행되는 것을 막기 위한 구조다.

`PublishRunnerService`는 큐에서 job을 하나 가져와 채널별 publisher를 실행한다.

현재 `publishers.py`의 채널별 publisher는 `StubPublisher`다. 따라서 실제 API 발행이 아니라 다음을 검증한다.

- 발행 시도 기록
- 채널별 로그 생성
- 실패 주입 처리
- ContentItem 상태 업데이트
- PublishAttempt 저장

### 11. Notion 저장소

관련 파일:

- `src/content_automation/notion_store.py`
- `src/content_automation/notion_api.py`
- `src/content_automation/notion_schema.py`
- `docs/NOTION_SCHEMA.md`

Notion은 런타임 상태 저장소로 설계되어 있다.

Notion DB 범위는 다음과 같다.

- Source Items
- Briefs
- Content Items
- Assets
- Publish Attempts
- Failures
- Experiments

Notion 토큰이나 DB ID가 없으면 완전히 멈추지 않고 로컬 로그와 outbox에 기록한다.

이 구조 덕분에 로컬 하네스 테스트를 먼저 하고, 나중에 Notion 연동을 붙일 수 있다.

### 12. 브라우저 자동화와 이미지 생성

관련 파일:

- `src/content_automation/browser_worker.py`
- `src/content_automation/chrome_cdp.py`
- `runtime/browser-profile/`
- `runtime/downloads/`

브라우저 계층은 Chrome 프로필과 다운로드 디렉터리를 사용해 이미지 생성 또는 외부 UI 자동화를 처리하려는 영역이다.

현재 설계 의도는 다음과 같다.

- Chrome 세션을 유지한다.
- Gemini, Nano Banana 같은 UI 기반 이미지 생성 도구를 브라우저로 조작한다.
- 생성된 이미지를 다운로드하고 Asset으로 기록한다.
- 실패 시 logs/browser와 FailureRecord로 남긴다.

현재는 하네스와 스텁 중심이며, 실제 UI 자동화는 확장 중인 영역으로 보는 것이 맞다.

## 전체 사용 흐름

### 초기 준비

```powershell
python main.py bootstrap
```

이 명령은 `runtime` 하위의 로그, 캐시, 작업 디렉터리를 준비한다.

### 연결 확인

```powershell
python main.py probe-codex
python main.py probe-notion
python main.py probe-discord
```

각 외부 연동의 설정 상태를 확인한다.

### Notion 스키마 생성

```powershell
python main.py bootstrap-notion
```

필요 조건:

- `NOTION_TOKEN`
- `NOTION_PARENT_PAGE_ID`

생성 결과는 `runtime/exports/notion_bootstrap_manifest.json`에 저장된다.

### 수동 소스 파일 기반 파이프라인

```powershell
python main.py discover-sources --input tests/fixtures/source/sample_source.json
python main.py extract-patterns --input runtime/exports/discovered_sources.json
python main.py generate-briefs --input runtime/exports/pattern_signals.json
python main.py compose-drafts --input runtime/exports/briefs.json
```

이 방식은 각 단계를 분리해서 확인할 때 적합하다.

### 수집 리포트 하나를 전체 파이프라인에 태우기

```powershell
python main.py run-source-pipeline --input path/to/report.json
```

이 명령은 다음을 한 번에 수행한다.

```text
report.json
  -> SourceItem 변환
  -> PatternSignal 생성
  -> Brief 생성
  -> ContentItem 초안 생성
  -> Discord 승인 요청
```

### Watchlist 기반 수집

```powershell
python main.py inspect-watchlist --input config/watchlists/instagram_watchers.seed.json
python main.py collect-website-watchlist
python main.py collect-linkedin-watchlist
python main.py collect-youtube-watchlist
python main.py collect-instagram-watchlist
```

개별 URL 또는 채널을 직접 수집할 수도 있다.

```powershell
python main.py collect-website-url --input https://example.com/article
python main.py collect-linkedin-url --input https://example.com/post
python main.py collect-youtube-channel --input https://www.youtube.com/@channel
python main.py collect-instagram-profile --input https://www.instagram.com/example/
python main.py ingest-instagram-post --input https://www.instagram.com/p/...
python main.py ingest-instagram-carousel --input https://www.instagram.com/p/...
python main.py ingest-instagram-reel --input https://www.instagram.com/reel/...
```

### Discord 승인 서버 실행

로컬 또는 배포 환경에서 실행한다.

```powershell
python main.py run-discord-interactions-server
```

Render 배포용 진입점은 다음이다.

```powershell
python scripts/run_discord_interactions_server.py
```

헬스체크 경로는 `render.yaml` 기준 `/healthz`다.

### 승인 후 발행 큐 처리

```powershell
python main.py run-publish-queue
```

현재는 스텁 발행이므로 실제 SNS에 올라가지는 않는다. 대신 발행 계약, 상태 전이, 로그가 검증된다.

### 수정 요청 처리

수정 지시를 직접 넣을 수 있다.

```powershell
python main.py set-revision-instruction --input "content_xxxxx::더 짧고 실무적인 톤으로 다시 작성"
python main.py run-revisions
```

수정된 콘텐츠는 다시 승인 대상으로 돌아간다.

### 데모 실행

```powershell
python main.py demo-run
```

이 명령은 스텁 기반으로 브리프, 콘텐츠, Codex 작업, 브라우저 작업, Discord 승인 요청, 로그 생성을 한 번에 시연한다.

## 환경변수

주요 환경변수는 `config/.env` 또는 실행 환경에서 설정한다.

### Codex

- `CODEX_CLI_MODE`: `stub` 또는 `exec`
- `CODEX_CLI_COMMAND`: Codex CLI 명령. 기본값은 `codex`
- `CODEX_CLI_TIMEOUT_SECONDS`: Codex 실행 제한 시간

### Notion

- `NOTION_TOKEN`
- `NOTION_PARENT_PAGE_ID`
- `NOTION_SOURCE_ITEMS_DATA_SOURCE_ID`
- `NOTION_BRIEFS_DATA_SOURCE_ID`
- `NOTION_CONTENT_ITEMS_DATA_SOURCE_ID`
- `NOTION_ASSETS_DATA_SOURCE_ID`
- `NOTION_PUBLISH_ATTEMPTS_DATA_SOURCE_ID`
- `NOTION_FAILURES_DATA_SOURCE_ID`
- `NOTION_EXPERIMENTS_DATA_SOURCE_ID`

### Discord

- `DISCORD_BOT_TOKEN`
- `DISCORD_APPLICATION_ID`
- `DISCORD_PUBLIC_KEY`
- `DISCORD_GUILD_ID`
- `DISCORD_APPROVAL_CHANNEL_ID`
- `DISCORD_APPROVAL_CHANNEL_NAME`
- `DISCORD_INTERACTIONS_HOST`
- `DISCORD_INTERACTIONS_PORT`
- `DISCORD_INTERACTIONS_PATH`

### 채널 발행 토큰

- `INSTAGRAM_ACCESS_TOKEN`
- `THREADS_ACCESS_TOKEN`
- `LINKEDIN_ACCESS_TOKEN`
- `LINE_ACCESS_TOKEN`
- `WEBSITE_PUBLISH_ENDPOINT`

현재 이 값들은 향후 실제 publisher 구현을 위한 설정값 성격이 강하다.

### 하네스 실패 주입

테스트와 장애 흐름 검증을 위해 다음 변수를 사용한다.

- `HARNESS_FAIL_CODEX`
- `HARNESS_FAIL_BROWSER`
- `HARNESS_FAIL_DISCORD`
- `HARNESS_FAIL_PUBLISH`

예를 들어 `HARNESS_FAIL_CODEX=1`을 설정하고 `demo-run`을 실행하면 Codex 단계 실패가 `quarantined`로 기록되는지 확인할 수 있다.

## 테스트와 검증 방향

테스트는 하네스 우선 구조다.

주요 테스트 범위는 다음과 같다.

- 런타임 디렉터리 생성
- Codex probe와 스텁 실행
- demo-run 상태 전이
- Codex, Browser, Discord 실패 주입과 quarantine 처리
- Source discovery와 Pattern extraction
- Discord 버튼 승인 처리
- 승인 후 publish queue 등록
- Notion 저장소 로컬 fallback
- 초안 생성과 채널별 렌더 생성
- 발행 큐와 publisher 계약

실행 예시는 다음과 같다.

```powershell
python -m pytest
```

또는 표준 unittest로도 일부 테스트가 실행 가능하다.

```powershell
python -m unittest
```

## 현재 완성도 판단

현재 구현된 것:

- Python 패키지 구조와 CLI 명령 체계
- 로컬 runtime 디렉터리와 로그/캐시/exports 구조
- SourceItem, PatternSignal, Brief, ContentItem, PublishAttempt, FailureRecord 모델
- Codex 작업 계약과 stub/exec 모드
- 소스 수집, 패턴 추출, 브리프 생성, 초안 생성 파이프라인
- 채널별 HTML 렌더 생성
- Notion 저장 및 outbox fallback
- Discord 승인 메시지, 버튼 interaction, 상태 업데이트
- 승인 후 발행 큐 등록
- 스텁 publisher와 실패 주입 테스트
- Render용 Discord interactions 서버 설정

아직 실제 서비스로 완성되지 않은 것:

- Instagram, Threads, LinkedIn, LINE 실제 발행 API 어댑터
- Website 실제 발행 endpoint 연동
- 브라우저 기반 이미지 생성의 완성된 자동화
- 자산 호스팅 provider 연동
- 운영용 scheduler 또는 장기 실행 job loop
- 수집 품질 점수화와 중복 제거의 고도화
- 기존 문서 일부의 인코딩 깨짐 정리

## 이 프로젝트를 어떻게 사용하려는가

사용 시나리오는 다음과 같이 정리할 수 있다.

1. 운영자가 watchlist 또는 URL을 등록한다.
2. 시스템이 소스를 수집하고 SourceItem으로 정규화한다.
3. Codex가 원본에서 복사 문장이 아니라 콘텐츠 구조 신호를 뽑는다.
4. FormatRouter가 채널과 포맷을 고른다.
5. Codex가 한국어 브리프와 초안을 만든다.
6. 시스템이 Website, LinkedIn, Threads, Instagram, LINE용 렌더를 만든다.
7. Discord에 승인 요청이 올라간다.
8. 사람이 승인, 수정, 거절 중 하나를 선택한다.
9. 승인되면 발행 큐에 들어간다.
10. 발행 runner가 채널별 publisher를 실행한다.
11. 성공과 실패가 Notion과 로컬 로그에 남는다.

따라서 최종 사용 형태는 “매번 사람이 처음부터 글을 쓰는 도구”가 아니라, “좋은 소스를 지속적으로 감시하고, 사람이 승인할 만한 초안 패키지를 자동으로 만들어주는 콘텐츠 운영 보조 시스템”이다.

## 읽어야 할 주요 파일

처음 프로젝트를 파악할 때는 다음 순서로 보면 된다.

1. `PROJECT_OVERVIEW.md`: 이 문서
2. `pyproject.toml`: 패키지 정의
3. `main.py`: 실행 진입점
4. `src/content_automation/cli.py`: 사용 가능한 명령 목록
5. `src/content_automation/models.py`: 핵심 데이터 모델
6. `src/content_automation/source_pipeline.py`: 주요 자동화 흐름
7. `src/content_automation/codex_runner.py`: AI 작업 계약
8. `src/content_automation/draft_composer.py`: 초안과 채널 렌더 생성
9. `src/content_automation/discord_gate.py`: 승인 게이트
10. `src/content_automation/publish_queue.py`: 승인 후 발행 큐
11. `src/content_automation/publishers.py`: 채널별 발행 어댑터
12. `docs/INSTAGRAM_WATCHLIST_POLICY.md`: Instagram watchlist 정책
13. `tests/`: 현재 의도와 계약을 검증하는 테스트
