# Notion 스키마 초안

## 1. 목적

이 문서는 현재 로컬 실행 스펙에서 사용하는 Notion 데이터베이스 구조의 초기안을 정의한다.

- 구현을 시작할 수 있을 정도로 구체적이어야 한다.
- 실제 제작 과정에서 일부 속성은 변경될 수 있다.
- 기본 원칙은 `여러 DB + Relation + Rollup`이다.

---

## 2. 데이터베이스 목록

초기 구성:

- `Source Items`
- `Briefs`
- `Content Items`
- `Assets`
- `Publish Attempts`
- `Failures`
- `Experiments`

선택 확장:

- `Approvals`
- `Channel Profiles`

초기 버전에서는 `Approvals`를 별도 DB로 만들지 않고 `Content Items`에 포함해도 된다.

---

## 3. Source Items

목적:

- 외부에서 수집한 source 후보 저장

권장 속성:

- `Title` : title
- `source_id` : rich text
- `source_type` : select
- `source_url` : url
- `author` : rich text
- `published_at` : date
- `language` : select
- `raw_excerpt` : rich text
- `normalized_text` : rich text
- `topic_hint` : multi-select
- `platform_hint` : multi-select
- `collection_method` : select
- `report_status` : select
- `report_url` : url
- `report_storage_path` : rich text
- `status` : select
- `ingested_at` : date
- `briefs` : relation -> `Briefs`
- `assets` : relation -> `Assets`

상태 예시:

- `discovered`
- `analyzed`
- `rejected`

---

## 4. Briefs

목적:

- source를 구조화해 콘텐츠 전략 단위로 정리

권장 속성:

- `Title` : title
- `brief_id` : rich text
- `goal` : select
- `audience` : multi-select
- `topic` : rich text
- `angle` : rich text
- `hook` : rich text
- `core_message` : rich text
- `cta` : rich text
- `format_family` : select
- `channel_plan` : multi-select
- `score` : number
- `status` : select
- `created_at` : date
- `source_items` : relation -> `Source Items`
- `content_items` : relation -> `Content Items`

상태 예시:

- `briefed`
- `queued`
- `dropped`

---

## 5. Content Items

목적:

- 실제 발행 대상이 되는 중심 레코드

권장 속성:

- `Title` : title
- `content_id` : rich text
- `revision_number` : number
- `primary_channel` : select
- `channel_targets` : multi-select
- `status` : select
- `approval_status` : select
- `approval_message_id` : rich text
- `approval_requested_at` : date
- `approved_at` : date
- `revision_reason` : rich text
- `headline` : rich text
- `summary` : rich text
- `cta` : rich text
- `format_family` : select
- `scheduled_for` : date
- `published_at` : date
- `quarantine_reason` : rich text
- `brief` : relation -> `Briefs`
- `assets` : relation -> `Assets`
- `publish_attempts` : relation -> `Publish Attempts`
- `failures` : relation -> `Failures`
- `experiments` : relation -> `Experiments`

상태 예시:

- `drafted`
- `rendered`
- `awaiting_approval`
- `revision_requested`
- `approved`
- `scheduled`
- `partially_published`
- `published`
- `failed`
- `quarantined`

approval_status 예시:

- `pending`
- `approved`
- `revision_requested`
- `rejected`

---

## 6. Assets

목적:

- 생성 이미지, 업로드 URL, 자산 provenance 저장

권장 속성:

- `Title` : title
- `asset_id` : rich text
- `asset_type` : select
- `provider` : select
- `local_path` : rich text
- `hosted_url` : url
- `source_url` : url
- `mime_type` : select
- `checksum` : rich text
- `provenance` : rich text
- `variant` : rich text
- `source_items` : relation -> `Source Items`
- `downloaded_at` : date
- `uploaded_at` : date
- `status` : select
- `content_items` : relation -> `Content Items`

상태 예시:

- `downloaded`
- `normalized`
- `hosted`
- `attached`
- `failed`

---

## 7. Publish Attempts

목적:

- 채널별 발행 시도와 결과 추적

권장 속성:

- `Title` : title
- `attempt_id` : rich text
- `channel` : select
- `publish_mode` : select
- `status` : select
- `attempt_number` : number
- `started_at` : date
- `finished_at` : date
- `external_post_id` : rich text
- `response_summary` : rich text
- `delivery_path` : select
- `content_item` : relation -> `Content Items`
- `assets` : relation -> `Assets`
- `failures` : relation -> `Failures`

status 예시:

- `queued`
- `publishing`
- `published`
- `failed`
- `quarantined`

delivery_path 예시:

- `official_api`
- `browser_fallback`

---

## 8. Failures

목적:

- 어디서 실패했는지 추적하고 재시도/격리 판단 근거를 남김

권장 속성:

- `Title` : title
- `failure_id` : rich text
- `scope` : select
- `step_name` : select
- `error_type` : select
- `message` : rich text
- `stderr_summary` : rich text
- `selector_snapshot` : rich text
- `http_status` : number
- `retry_count` : number
- `occurred_at` : date
- `resolved` : checkbox
- `content_item` : relation -> `Content Items`
- `publish_attempt` : relation -> `Publish Attempts`

scope 예시:

- `codex`
- `browser`
- `publish`
- `system`

---

## 9. Experiments

목적:

- 훅, 제목, CTA, 자산 variant 실험 기록

권장 속성:

- `Title` : title
- `experiment_id` : rich text
- `variant_name` : rich text
- `test_dimension` : select
- `hypothesis` : rich text
- `status` : select
- `winner` : checkbox
- `notes` : rich text
- `content_items` : relation -> `Content Items`

test_dimension 예시:

- `hook`
- `headline`
- `cta`
- `cover_text`
- `asset`

---

## 10. 핵심 Relation

- `Source Items` -> `Briefs`
- `Briefs` -> `Content Items`
- `Content Items` -> `Assets`
- `Content Items` -> `Publish Attempts`
- `Content Items` -> `Failures`
- `Content Items` -> `Experiments`
- `Publish Attempts` -> `Failures`

---

## 11. 추천 Rollup

`Content Items`에서 추천하는 rollup:

- `asset_count`
- `publish_attempt_count`
- `last_publish_status`
- `last_failure_message`
- `source_count`

`Briefs`에서 추천하는 rollup:

- `content_count`

---

## 12. 초기 구현 우선순위

1. `Content Items`
2. `Assets`
3. `Publish Attempts`
4. `Failures`
5. `Briefs`
6. `Source Items`
7. `Experiments`

초기에는 DB를 한 번에 완벽하게 만들기보다, 위 순서대로 늘려도 된다.
