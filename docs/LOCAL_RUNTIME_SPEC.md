# 로컬 실행 스펙

## 1. 목적

이 문서는 현재 프로젝트의 실행 방식을 고정한다.

- 로컬 단독 프로그램으로 실행한다.
- 분석과 글 생성은 `Codex CLI`를 사용한다.
- 이미지 생성은 `Chrome + 브라우저 자동화`로 수행한다.
- 발행은 `공식 API 우선 + 브라우저 fallback`으로 진행한다.
- 상태 저장은 `Notion`을 사용한다.
- 외부 fallback LLM은 사용하지 않는다.

이 문서는 [CONTENT_AUTOMATION_PLAN.md](c:/Users/dkskr/OneDrive/111/contents/CONTENT_AUTOMATION_PLAN.md)의 실행 프로필 우선 문서로 취급한다.

하네스 기준 실행 계획은 [HARNESS_PLAN.md](c:/Users/dkskr/OneDrive/111/contents/docs/HARNESS_PLAN.md)를 따른다.

---

## 2. 앱 형태

초기 구현은 `단일 Python 프로세스 + job loop`로 진행한다.

구성:

- `scheduler`
  - 하루 1회 실행 시점을 관리한다.
- `orchestrator`
  - 전체 단계 순서를 제어한다.
- `codex runner`
  - 분석, 브리프, 초안, 리라이트를 호출한다.
- `browser worker`
  - Chrome을 열어 Gemini 웹 UI 또는 나노바나나를 조작한다.
- `publisher`
  - 채널별 공식 API 발행을 수행한다.
- `notion store`
  - 상태, lineage, 발행 로그, 실패 로그를 기록한다.
- `discord approval bot`
  - 승인 요청, 수정 요청, 승인 명령 처리를 담당한다.

초기에는 API 서버를 만들지 않는다.

이유:

- 로컬 단독 실행이 목적이다.
- 디버깅 포인트를 최소화해야 한다.
- 현재는 작업 수가 하루 1건이라 프로세스 분리 이점이 작다.

---

## 3. Codex CLI 규칙

## 3.1 사용 범위

`Codex CLI`는 아래 단계의 기본 엔진이다.

- source 분석
- 패턴 추출
- brief 생성
- 플랫폼별 초안 생성
- 블로그 구조화
- CTA/훅/오프너 리라이트
- 최종 품질 점검

## 3.2 호출 원칙

- 모든 Codex 작업은 `입력 JSON 파일 -> Codex CLI 실행 -> 출력 JSON 파일` 구조를 따른다.
- stdout 자유 형식 텍스트를 바로 다음 단계 입력으로 사용하지 않는다.
- 각 호출은 `job_id`, `content_id`, `step_name`을 가진다.
- 실패 시 재시도보다 먼저 실패 로그를 남긴다.

## 3.3 입출력 계약

입력 파일:

- 위치: `runtime/work/codex-input/`
- 형식: UTF-8 JSON
- 파일명: `{timestamp}_{job_id}_{step_name}.json`

출력 파일:

- 위치: `runtime/work/codex-output/`
- 형식: UTF-8 JSON
- 파일명: `{timestamp}_{job_id}_{step_name}.json`

최소 출력 키:

```json
{
  "job_id": "string",
  "content_id": "string",
  "step_name": "string",
  "status": "success | failed",
  "result": {},
  "warnings": [],
  "error": null
}
```

## 3.4 실패 규칙

- Codex CLI 실패 시 외부 LLM으로 fallback 하지 않는다.
- 실패는 `runtime/logs/codex/`와 Notion `Failures` DB에 모두 남긴다.
- 1차 실패 후 1회만 재시도한다.
- 재시도 후 실패하면 `quarantined`로 보낸다.

실패 로그 필드:

- `job_id`
- `content_id`
- `step_name`
- `started_at`
- `failed_at`
- `exit_code`
- `stderr_summary`
- `input_file`
- `output_file`
- `retry_count`

---

## 4. 브라우저 자동화 규칙

## 4.1 브라우저

- 브라우저는 `Chrome`으로 고정한다.
- 자동화는 Playwright 계열 워커를 사용한다.
- 사용자 세션은 로컬 프로필 디렉토리에 유지한다.

브라우저 관련 디렉토리:

- 프로필: `runtime/browser-profile/`
- 다운로드: `runtime/downloads/`
- 임시 작업: `runtime/work/browser/`
- 스크린샷: `runtime/logs/browser/`

## 4.2 이미지 생성 대상

- `Gemini 웹 UI`
- `나노바나나`

## 4.3 생성 절차

1. Chrome 프로필 로드
2. 로그인 세션 확인
3. 서비스 선택
4. 프롬프트 입력
5. 생성 완료 대기
6. 결과 이미지 다운로드
7. 파일명 정규화
8. checksum 기록
9. provenance 기록
10. 후속 단계로 전달

## 4.4 다운로드 규칙

파일명 규칙:

`{date}_{content_id}_{provider}_{variant}_{attempt}.png`

예:

`20260331_cnt_001_gemini_v1_a1.png`

다운로드 성공 판정:

- 파일이 실제로 생성되었는가
- 파일 크기가 0이 아닌가
- 확장자가 예상 범위인가
- 생성 요청 content_id와 provenance가 연결되는가

## 4.5 실패 규칙

아래 경우는 재시도 또는 quarantine 대상이다.

- 로그인 만료
- CAPTCHA
- selector 변경
- 생성 시간 초과
- 다운로드 실패
- 손상 파일

모든 실패는 `runtime/logs/browser/`와 Notion `Failures` DB에 기록한다.

---

## 5. 호스팅이 필요한 이유

호스팅은 블로그 때문에만 필요한 것이 아니다.

주요 이유:

- Instagram, Threads는 발행 시 외부에서 접근 가능한 미디어 URL이 필요한 흐름이 많다.
- 로컬 파일 경로는 플랫폼 서버가 접근할 수 없다.
- 브라우저 자동화로 생성한 이미지를 API 발행 단계에서 다시 참조하려면 공개 URL이 필요하다.

채널별 판단:

- `Instagram`: 필요
- `Threads`: 필요
- `Website`: 사이트가 직접 파일을 받으면 선택 사항, 외부 URL 삽입 구조면 필요
- `LinkedIn`: 업로드 API 흐름이면 필수는 아닐 수 있으나 자산 재사용 관점에서 유용
- `LINE`: API 요구사항과 브라우저 fallback 난이도를 함께 판단

현재 결정:

- 호스팅 레이어는 유지한다.
- 실제 provider 선택은 발행 구현 직전 확정한다.

---

## 6. 채널 범위

현재 운영 채널:

- Instagram
- Threads
- Website
- LinkedIn
- LINE

주의:

- 현재 범위에서 `Naver Blog`는 제외한다.
- `LINE`은 공식 경로가 부족하더라도 브라우저 자동화 fallback이 가능하면 유지한다.

## 6.1 발행 빈도

`채널별 콘텐츠 1건`으로 고정한다.

뜻:

- 하루 기준 각 채널에 최대 1건 발행한다.
- 하나의 source에서 여러 채널로 fan-out 할 수 있다.
- 단, 같은 채널에 같은 날 2건 이상 자동 발행하지 않는다.

---

## 7. 승인 및 수정 프로세스

이제 승인 방식은 `자동 승인`이 아니라 `Discord Bot 승인 게이트`로 변경한다.

상태:

- `draft_ready`
- `awaiting_approval`
- `revision_requested`
- `approved`
- `scheduled`
- `published`
- `failed`
- `quarantined`

## 7.1 승인 흐름

1. 초안/자산/발행 패키지 생성
2. Discord Bot이 승인 채널에 승인 요청 전송
3. 사용자가 확인
4. 승인 시 `approved`
5. 수정 요청 시 `revision_requested`
6. 수정 후 다시 Discord 승인 요청 전송
7. 승인 후 발행

## 7.2 Discord Bot 메시지 내용

승인 요청 메시지에는 아래를 포함한다.

- `content_id`
- 채널
- 제목/오프너
- 짧은 요약
- 자산 미리보기 경로 또는 URL
- CTA
- source refs 요약
- 승인 명령 안내
- 수정 요청 명령 안내
- 필요 시 slash command 또는 bot command 안내

## 7.3 수정 요청 규칙

수정 요청이 오면:

- 기존 draft를 덮어쓰지 않는다.
- `revision_number`를 증가시킨 새 variant를 만든다.
- 변경 이유를 Notion `Content Items` 또는 `Experiments`에 기록한다.
- Discord Bot이 재검토 메시지를 다시 보낸다.

---

## 8. Notion 저장 원칙

Persistence는 `Notion`으로 고정한다.

초기 DB 구조는 아래를 기준으로 한다.

- `Source Items`
- `Briefs`
- `Content Items`
- `Assets`
- `Publish Attempts`
- `Failures`
- `Experiments`

상세 속성명과 relation/rollup은 별도 스키마 문서에서 확정한다.

로컬에는 아래만 둔다.

- 다운로드 파일
- 임시 작업 파일
- 캐시
- 실행 로그

---

## 9. 로컬 파일 구조

현재 로컬 구조는 아래를 기준으로 한다.

```text
contents/
  CONTENT_AUTOMATION_PLAN.md
  docs/
    LOCAL_RUNTIME_SPEC.md
  config/
  schemas/
  scripts/
    bootstrap-utf8.ps1
  runtime/
    browser-profile/
    cache/
    downloads/
    exports/
    logs/
      browser/
      codex/
      publish/
      system/
    work/
      browser/
      codex-input/
      codex-output/
      drafts/
      publish/
  seed/
```

## 9.1 디렉토리 역할

- `config/`
  - `.env`, 채널 설정, 로컬 실행 설정
- `schemas/`
  - JSON schema, Notion property contract
- `scripts/`
  - 로컬 부트스트랩과 실행 스크립트
- `runtime/browser-profile/`
  - Chrome 세션 유지
- `runtime/downloads/`
  - 생성된 이미지 원본 다운로드
- `runtime/cache/`
  - 중간 캐시
- `runtime/exports/`
  - 최종 산출물 내보내기
- `runtime/logs/`
  - 시스템, Codex, 브라우저, 발행 로그
- `runtime/work/`
  - 단계별 임시 파일

---

## 10. PowerShell UTF-8 정책

파일 인코딩은 `UTF-8`로 고정한다.

권장 사항:

- 콘솔은 UTF-8 코드페이지를 사용한다.
- PowerShell 입출력 인코딩을 UTF-8로 고정한다.
- Python은 `PYTHONUTF8=1`을 사용한다.
- 파일 읽기/쓰기는 항상 UTF-8을 명시한다.

실행 방법:

```powershell
.\\scripts\\bootstrap-utf8.ps1
```

추가 원칙:

- PowerShell에서 `Get-Content`, `Set-Content`, `Out-File`은 UTF-8로 사용한다.
- Markdown, JSON, 로그 파일은 모두 UTF-8로 저장한다.
- 콘솔이 깨져도 파일 인코딩은 바꾸지 않는다.

이유:

- Notion, JSON, Markdown, 브라우저 자동화 결과물, API 연동은 UTF-8이 가장 안전하다.
- `cp949`로 바꾸면 다른 계층에서 더 자주 깨진다.

---

## 11. 다음 문서

다음으로 별도 문서화가 필요한 항목:

- Notion 스키마 상세
- Codex CLI 실제 호출 예시
- Discord Bot 명령 포맷
- 채널별 발행 adapter 계약
- 호스팅 provider 결정 문서

---

## 12. External Reference Boundary

현재 실행 스펙은 이 저장소 내부 코드만으로 동작한다.
외부 GitHub 저장소와 `vendor/*` 자산은 개발 참고자료이지, 런타임 구성요소가 아니다.

참조:

- [vendor/openclaude/](c:/Users/dkskr/OneDrive/111/contents/vendor/openclaude)
- [OPENCLAUDE_VENDOR_NOTES.md](c:/Users/dkskr/OneDrive/111/contents/docs/OPENCLAUDE_VENDOR_NOTES.md)
- [EXTERNAL_REFERENCE_POLICY.md](c:/Users/dkskr/OneDrive/111/contents/docs/EXTERNAL_REFERENCE_POLICY.md)

원칙:

- `Codex CLI`는 기본 경로를 유지한다.
- 외부 저장소는 구조 참고, UX 참고, 구현 비교 자료로만 사용한다.
- 상태 저장, 승인, 이미지 생성, 발행은 현재 런타임의 책임이다.
- 외부 저장소는 메인 백엔드를 대체하지 않는다.
- 현재 런타임은 `vendor/*` import 없이 동작해야 한다.

### 12.1 Reference-Only 범위

참고하기 좋은 영역:

- `extract_patterns`
- `generate_brief`
- `compose_platform_drafts`
- `rewrite_for_retention`

외부 참조가 직접 개입하면 안 되는 영역:

- `notion persistence`
- `discord approval`
- `browser image generation`
- `publisher execution`
- `retry / quarantine`

### 12.2 운영 원칙

외부 저장소를 다룰 때는 아래 원칙을 유지한다.

1. 현재 프로젝트의 실행 코드는 `src/content_automation` 내부에 둔다.
2. 외부 저장소는 import 하지 않고 사람이 읽는 참조본으로만 유지한다.
3. 필요한 아이디어는 문서화 후 현재 프로젝트 코드로 재구현한다.
4. 외부 저장소를 제거해도 현재 런타임은 동일하게 동작해야 한다.

---

## 13. Image Generation Ordering

이미지 생성은 승인 전 단계가 아니라 승인 이후 자산화 단계다.

고정 순서:

1. source 분석
2. brief 생성
3. 채널별 텍스트 초안 생성
4. retention / metadata / compliance 정리
5. Discord 승인 요청
6. 승인 또는 수정 요청 수신
7. 승인된 카피 기준 이미지 브리프 생성
8. browser worker 실행
9. 결과 다운로드 / checksum / provenance 기록
10. 발행 패키지 조립
11. 채널 업로드

운영 규칙:

- 초안 검토는 텍스트 중심으로 진행한다.
- `browser worker`는 `approved` 이후에만 실행한다.
- `revision_requested`가 오면 이미지 생성은 다시 뒤로 미룬다.
- 이미지 생성은 `콘텐츠 방향 확정 이후`의 작업이다.

우선순위:

- `Discord inbound 승인/수정 처리`
- `Brief Generator + Format Router`
- `채널 1개 실제 발행`

위 세 항목이 `browser worker` 실구현보다 앞선다.

---

## 14. Instagram Watchlist Runtime Inputs

Instagram is the primary source discovery channel.

Static seed path:

- `config/watchlists/instagram_watchers.seed.json`

Validation schema:

- `schemas/watcher_profile.schema.json`

Policy reference:

- [INSTAGRAM_WATCHLIST_POLICY.md](c:/Users/dkskr/OneDrive/111/contents/docs/INSTAGRAM_WATCHLIST_POLICY.md)

Runtime expectations:

1. load watcher seeds
2. fetch recent public Instagram posts from the watcher list
3. normalize results to `SourceItem`
4. use the Lilys AI extension as the primary extraction path for reel-first posts
5. pass normalized sources to `extract_patterns`

Collection priority for Instagram:

- Lilys reel note
- caption text
- hashtags
- first-card image URL
- likes/comments if visible
- reel or carousel type

Do not use Instagram media as publish-ready assets.
Use it only for:

- note extraction
- OCR fallback
- hook and cover-text analysis
- visual structure reference

---

## 15. Global Collection and Korean Output

The runtime collects sources globally and publishes locally in Korean.

Rules:

- collectors may ingest English and other-language sources
- source language should be preserved in metadata
- reasoning workers should normalize briefs in Korean
- draft generators should produce Korean output by default
- translation should be adaptive rewriting, not literal translation

Priority:

- global source quality is allowed to outrank local source familiarity
- final output language remains Korean across all supported channels

---

## 16. Instagram Reel Extraction Runtime

If a watcher is reel-first, the runtime must not rely on caption-only extraction.
The preferred path is Lilys-first and the OCR/STT path is fallback-only.

Expected extraction stages:

1. reel page fetch
2. open the reel in real Chrome `Default` profile
3. trigger the Lilys AI extension
4. wait for note generation completion
5. capture note URL, digest identifier, and note body
6. persist raw note artifacts locally
7. merged text assembly from the Lilys note

Fallback stages:

1. media download
2. cover capture
3. sampled-frame OCR
4. audio extraction
5. speech-to-text
6. merged text assembly

Merged text fields:

- `caption_text`
- `lilys_note_text`
- `cover_text`
- `ocr_text[]`
- `speech_transcript`
- `merged_text`

Storage targets:

- `runtime/cache/lilys/reports/{source_id}.json`
- `runtime/cache/lilys/raw/{source_id}.md`
- Notion `Source Items`: `collection_method`, `report_status`, `report_url`, `report_storage_path`, `normalized_text`
- Notion `Assets`: source-side report artifact record

Contract:

- [reel_extraction_result.schema.json](c:/Users/dkskr/OneDrive/111/contents/schemas/reel_extraction_result.schema.json)

Current implementation status:

- runtime stub exists in [reel_extractor.py](c:/Users/dkskr/OneDrive/111/contents/src/content_automation/reel_extractor.py)
- Lilys execution was manually validated on a real Instagram reel page in the user's Chrome profile
- current runtime automation for Lilys report retrieval is not yet implemented
- OCR and STT fallback are still planned, not active
