# 콘텐츠 탐색 기반 멀티채널 자동 업로드 시스템 계획서

## 1. 목적

이 문서의 목적은 `무슨 콘텐츠를 올릴지`를 미리 고정하는 것이 아니라, 매번 달라지는 주제와 소스를 바탕으로 적절한 콘텐츠를 생성하고 이를 인스타그램, 유튜브, 스레드, 블로그/자사 사이트 등에 자동 업로드하는 시스템의 구조를 정의하는 것입니다.

핵심 방향은 다음과 같습니다.

- 콘텐츠 내용은 유동적이어도 시스템 구조는 고정한다.
- 생성과 업로드를 분리한다.
- 플랫폼별 규격 차이는 렌더러와 퍼블리셔 계층에서 처리한다.
- 특정 계정이나 외부 콘텐츠는 `복사`가 아니라 `신호 추출`과 `해설형 재구성` 용도로만 사용한다.

---

## 2. 핵심 원칙

### 2.0 추천 시스템 기준으로 설계한다

이 시스템은 단순 게시 자동화가 아니라, 각 플랫폼의 추천 시스템이 선호하는 신호를 만들어내는 엔진으로 설계한다.

플랫폼 공통 핵심 신호:

- `행동 신호`: 시청 지속, 완주, 스킵, 재시청, 체류 시간
- `상호작용 신호`: 좋아요, 댓글, 저장, 공유, 팔로우
- `적합성 신호`: 제목, 썸네일, 캡션, 키워드, 해시태그, 사운드
- `품질/정책 신호`: 저작권, 광고 표기, 스팸성 여부, 정책 적합성

즉, 시스템의 목적은 업로드 자체가 아니라 `좋은 신호를 설계하고 누적하는 것`이다.

### 2.1 생성과 업로드의 분리

시스템은 크게 두 계층으로 나뉜다.

- `Content Intelligence Layer`
  - 외부 소스 탐색
  - 신호 추출
  - 콘텐츠 브리프 생성
  - 포맷 선택
- `Publishing Layer`
  - 플랫폼별 렌더링
  - 미디어 생성/업로드
  - 실제 API 발행
  - 상태 저장 및 재시도

이렇게 분리해야 하는 이유는 다음과 같다.

- 생성은 가변적이다.
- 업로드는 결정적이어야 한다.
- 장애 추적과 중복 방지는 퍼블리셔가 담당해야 한다.

### 2.2 콘텐츠를 먼저 생각하지 말고 포맷을 먼저 생각한다

자동화의 기본 단위는 `주제`가 아니라 `포맷`이다.

인기 콘텐츠를 다시 분석한 결과, 플랫폼별로 주제는 계속 바뀌지만 구조는 반복된다.

- 인스타그램: `훅 -> 문제 -> 전개 -> 증거 -> CTA`
- 유튜브 숏츠: `첫 1~2초 훅 -> 단일 메시지 -> 빠른 전개 -> 마무리 CTA`
- 유튜브 롱폼: `질문 -> 해설 -> 예시 -> 결론`
- 블로그: `Problem -> Solution -> Proof` 또는 `가이드/비교/정의형`
- 스레드: `짧은 주장 -> 맥락 -> 한 줄 결론/질문`

따라서 시스템은 먼저 입력을 분석해 어떤 구조로 패키징할지를 결정해야 한다.

### 2.2.1 첫 선택 지점을 설계한다

숏폼의 첫 1~3초와 블로그의 제목/첫 문장은 동일한 기능을 한다.

모든 포맷은 초반에 아래 3가지를 압축해서 전달해야 한다.

1. `무엇을 다루는가`
2. `누구에게 왜 중요한가`
3. `끝까지 보면 무엇을 얻는가`

후킹은 자극의 크기보다 `즉시 맥락 + 즉시 보상 + 즉시 증거`를 보여주는 구조로 설계한다.

### 2.3 숏폼 문법을 블로그에 이식한다

이 시스템은 블로그를 단순한 장문 저장소로 취급하지 않는다.

블로그는 다음 요소를 통해 숏폼의 문법을 텍스트에 이식한 결과물이어야 한다.

- `3초 후킹의 텍스트화`
- `인지적 긴장감 유지`
- `호기심 공백 설계`
- `중간 이탈 방지용 시각적 쉼표`
- `내부 링크 기반 무한 루프`
- `통합형 CTA 섹션`

즉, 블로그는 긴 글이 아니라 `후킹 -> 설득 -> 루프 -> 전환`으로 설계된 심리적 구조물로 본다.

### 2.4 외부 계정 참고는 구조 학습으로 제한한다

특정 인스타, 유튜브, 스레드, 블로그를 참고할 수는 있지만 다음만 추출한다.

- 훅 패턴
- 포맷 유형
- 길이
- 전개 순서
- 증거 제시 방식
- CTA 방식
- 비주얼 스타일

다음은 기본 금지 대상으로 본다.

- 원문 복사
- 원본 이미지 재사용
- 슬라이드 문구를 거의 그대로 사용
- 출처 없이 재가공한 재업로드

### 2.5 양보다 질, 그리고 동질화 방지

생성형 AI 환경에서는 얕은 정보의 대량 생산이 가장 큰 리스크다.

따라서 시스템은 다음 정책을 기본값으로 둔다.

- `Publish less but better`
- 일반론보다 관점, 프레임워크, 사례를 우선한다.
- 탐색 결과를 평균화하지 않고 차별적 시각을 남긴다.
- 인간의 경험, 선택, 편집 흔적이 없는 결과물은 발행 우선순위를 낮춘다.

### 2.6 Harness-First 원칙

이 시스템은 구현 후 테스트를 붙이는 방식이 아니라, 각 단계 구현 전에 `하네스 계약`을 먼저 정의하는 방식으로 진행한다.

핵심 원칙:

- 모든 단계는 하네스 없이 구현하지 않는다.
- 실제 외부 연동 전에 `입력`, `출력`, `상태 전이`, `실패 로그`가 재현 가능해야 한다.
- Codex, 브라우저, Discord, Notion, 퍼블리셔는 모두 `stub -> harness -> real integration` 순서로 확장한다.
- 각 단계는 하네스 통과 전까지 다음 단계로 넘어가지 않는다.

즉, 이 프로젝트의 최소 실행 단위는 기능 구현이 아니라 `하네스가 보장하는 계약`이다.

---

## 3. 현재 인기 콘텐츠 구조 분석 요약

### 3.1 인스타그램

현재 인스타그램에서 자동화 대상으로 유효한 포맷은 크게 두 가지다.

- `Reach 포맷`: Reels
- `Engagement 포맷`: Carousels

실행 관점에서 중요한 점은 다음과 같다.

- Reels는 신규 도달에 강하다.
- Carousels는 저장, 공유, 댓글 같은 깊은 반응에 강하다.
- 단일 이미지 포스트는 자동화 우선순위가 낮다.

인스타 캐러셀 구조의 대표 패턴:

1. 첫 장 훅
2. 문제 또는 오해 제시
3. 설명 또는 프레임워크
4. 실제 사례/숫자/체크리스트
5. 마지막 CTA

자동화 시사점:

- 인스타는 `릴스용 구조`와 `캐러셀용 구조`를 별도 지원해야 한다.
- 모든 콘텐츠를 하나의 비주얼 포맷으로 밀어 넣으면 안 된다.
- 핵심 KPI는 조회수 단독이 아니라 `평균 시청 시간`, `저장`, `공유`, `프로필 방문`, `팔로우 전환`으로 본다.
- 캡션과 해시태그는 과다 입력보다 적합성과 검색 문맥을 우선한다.

### 3.2 유튜브

유튜브는 두 채널을 분리해서 생각해야 한다.

- `Shorts`
- `Long-form`

실행 관점의 특징:

- Shorts는 ROI와 도달 측면에서 매우 강하다.
- 롱폼은 신뢰, 검색, 설명, 자산 축적에 유리하다.
- 반복 템플릿만 조금 바꾼 대량 생성물은 정책 및 품질 리스크가 있다.

Shorts 구조의 대표 패턴:

1. 첫 1~2초 훅
2. 단일 포인트 전달
3. 빠른 컷 또는 강한 전개
4. 질문/다음 영상 연결/프로필 유도

Long-form 구조의 대표 패턴:

1. 질문 또는 문제 제기
2. 배경 설명
3. 사례 또는 화면 시연
4. 정리
5. 다음 행동 제안

자동화 시사점:

- 숏츠는 `빠른 생산`, `배치 제작`, `롱폼/블로그 재가공` 구조로 설계한다.
- 롱폼은 별도 스크립트 생성기와 검수 단계를 둔다.
- 유튜브는 완전 무인 대량 양산보다 `시리즈형 자동화`가 적합하다.
- 숏츠 평가는 `Views`보다 `Engaged views`, 완주율, 평균 시청 지속시간 중심으로 본다.
- 제목과 썸네일은 클릭만이 아니라 실제 내용과의 정확한 일치를 우선한다.
- 제목은 `검색형`과 `브라우즈형` 두 가지 변형을 실험 대상으로 둔다.

### 3.3 블로그

블로그는 여전히 B2B 기준에서 중요하다.

- 검색 자산이 된다.
- 설계형, 비교형, 해설형 콘텐츠를 길게 풀 수 있다.
- 다른 채널로 재가공하기 좋은 원본 자산이 된다.
- 체류 시간과 내부 링크를 통해 `텍스트 기반 무한 루프`를 만들 수 있다.

현재 강한 블로그 구조:

- `How-to Guide`
- `Beginner Guide`
- `Comparison`
- `Expanded Definition`
- `Case Study`
- `Contrarian Thought Leadership`
- `Pillar Page + Supporting Article`

도입부 구조는 대체로 아래 중 하나로 통일된다.

- `Problem -> Solution -> Proof`
- `질문 -> 답 -> 근거`
- `문제 -> 동요(Agitate) -> 해결`
- `통념 -> 반박 -> 근거 -> 대안`

자동화 시사점:

- 블로그는 소셜 채널의 부산물이 아니라 핵심 원본 자산으로 둔다.
- 블로그 1개에서 스레드, 링크드인, 인스타, 숏츠를 파생하는 구조가 효율적이다.
- 서론 첫 문장은 `예측 붕괴`, `권위`, `데이터`, `질문` 중 하나의 후킹 전략을 반드시 포함해야 한다.
- 본문은 `자이가르닉 효과`를 유발하도록 중간 결론 유보, 다음 섹션 암시, 단계형 전개를 지원해야 한다.
- 텍스트 벽을 방지하기 위해 시각적 쉼표, 표, 도표, 딥 캡션, 요약 박스가 기본 요소가 되어야 한다.
- 단일 글이 끝나면 끝나는 구조가 아니라 다음 글로 이어지는 내부 링크 루프를 가져야 한다.
- 네이버 블로그까지 포함할 경우 `주제 전문성 축적`과 `문서 경험 최적화`를 함께 설계해야 한다.

### 3.4 블로그 체류 시간 구조

블로그의 핵심 KPI는 단순 조회수가 아니라 `체류 시간`, `스크롤 깊이`, `내부 링크 클릭`, `CTA 전환`이다.

체류 시간을 높이기 위한 기본 구조:

1. `제목/첫 문장 후킹`
2. `문제 인식 강화`
3. `보상 예측`
4. `중간 시각 요소 배치`
5. `부분 종결 + 다음 섹션 예고`
6. `문맥적 내부 링크`
7. `마지막 CTA 섹션`

즉, 블로그는 읽기 흐름을 끊지 않으면서도 계속 다음 행동을 유도해야 한다.

### 3.4.1 네이버 블로그 운영 해석

네이버 블로그는 일반 웹 블로그보다 `출처 신뢰/전문성`과 `문서 경험/사용자 선호`의 비중을 함께 본다고 가정하고 운영해야 한다.

실행 규칙:

- 주제 축을 좁혀 특정 카테고리의 출처로 인식되게 한다.
- 연재 구조와 카테고리를 통해 전문성을 누적한다.
- 제목, 본문, 소제목, 표, 이미지, 절차 설명을 검색 의도에 맞춘다.
- 발행량보다 문서 만족도와 일관성을 우선한다.

### 3.5 바이럴과 공유 구조

공유되는 콘텐츠는 단순히 유용한 것보다 `공유할 명분`이 있어야 한다.

시스템은 STEPPS 요소를 분석과 생성에 모두 반영한다.

- `Social Currency`
- `Triggers`
- `Emotion`
- `Public`
- `Practical Value`
- `Stories`

자동화 시사점:

- 정보만 있는 콘텐츠보다 `공유했을 때 자신이 똑똑해 보이는 콘텐츠`를 우선 점수화한다.
- 실무 체크리스트, 독특한 관점, 새로운 프레임워크, 숫자 기반 요약은 우선순위를 높인다.
- 고각성 감정이 전혀 없는 평평한 문장은 감점한다.

### 3.6 스레드

스레드는 완성된 카드보다 `짧은 주장`, `관찰`, `운영자 시점`, `질문형 마무리`가 더 맞는다.

대표 구조:

1. 한 줄 주장
2. 짧은 맥락
3. 예시 또는 한 줄 증거
4. 질문 또는 결론

자동화 시사점:

- 스레드는 긴 원고를 그대로 줄여 붙이는 식으로 만들면 안 된다.
- `한 가지 주장만 남기는 압축 렌더러`가 필요하다.

---

## 4. 시스템 목표

이 시스템은 다음을 달성해야 한다.

- 외부 소스를 탐색해 발행 가능한 후보를 만든다.
- 외부 콘텐츠를 그대로 쓰지 않고 구조적 신호만 추출한다.
- 하나의 표준 콘텐츠 객체를 중심으로 모든 플랫폼에 맞게 변환한다.
- 이미지/영상 생성과 자산 업로드를 분리한다.
- 플랫폼별 업로드 상태를 기록하고 중복 업로드를 막는다.
- 예약 발행, 실패 재시도, 자동 승인 모드를 지원한다.
- 블로그 체류 시간과 내부 링크 루프를 시스템 차원에서 설계한다.
- OSMU와 크로스 플랫폼 재가공을 기본 전략으로 둔다.
- GEO 관점에서 인용 가능한 구조화된 출처, 데이터, 시각 자료를 포함한다.
- 플랫폼별 메타데이터와 정책 컴플라이언스를 발행 전 점검한다.
- 조회수 단일 지표가 아니라 퍼널 기반 KPI 트리로 성과를 측정한다.

---

## 5. 표준 콘텐츠 객체

시스템의 중심은 `Standard Content Object`다.

이 객체 하나를 기준으로 모든 렌더러와 퍼블리셔가 움직인다.

```json
{
  "content_id": "uuid",
  "status": "draft",
  "language": "ko",
  "goal": "reach | engagement | click | lead",
  "platform_goal": "discovery | trust | consideration | conversion",
  "topic": "string",
  "angle": "string",
  "audience": "founder | marketer | operator",
  "format_family": "reel | carousel | short_text | article | short_video | long_video",
  "hook_framework": "question | data | authority | story | contrarian",
  "hook": "string",
  "core_message": "string",
  "support_points": ["..."],
  "proof_points": ["..."],
  "curiosity_gap": {
    "enabled": true,
    "open_loop_points": ["..."]
  },
  "dwell_time_design": {
    "visual_breaks": ["table", "quote", "diagram"],
    "deep_captions": true,
    "mid_cta": false,
    "internal_link_targets": ["content_id_1", "content_id_2"]
  },
  "stepps": {
    "social_currency": 0,
    "triggers": 0,
    "emotion": 0,
    "public": 0,
    "practical_value": 0,
    "stories": 0
  },
  "cta": "string",
  "primary_cta_type": "save | comment | follow | click | subscribe | lead",
  "cta_section": {
    "headline": "string",
    "support_text": "string",
    "button_label": "string",
    "interactive_widget": "none | quiz | calculator | checklist"
  },
  "assets": {
    "caption": "string",
    "slides": [],
    "script": "string",
    "image_prompts": [],
    "video_prompt": "string",
    "cover_brief": "string",
    "visual_hierarchy_notes": []
  },
  "source_refs": [
    {
      "url": "https://...",
      "type": "blog | youtube | instagram | threads | rss",
      "usage": "inspiration | evidence | commentary"
    }
  ],
  "risk": {
    "copyright_risk": "low | medium | high",
    "needs_review": true,
    "policy_flags": []
  },
  "lineage": {
    "source_item_ids": [],
    "brief_id": "string",
    "parent_content_id": null,
    "derived_content_ids": [],
    "asset_ids": [],
    "published_post_ids": []
  },
  "metadata": {
    "title_variants": [],
    "thumbnail_text": "string",
    "caption_keywords": [],
    "hashtags": []
  },
  "metrics_targets": {
    "watch_time_target": null,
    "engaged_view_target": null,
    "save_rate_target": null,
    "internal_click_target": null,
    "conversion_target": null
  },
  "geo_signals": {
    "has_original_data": false,
    "has_expert_pov": true,
    "has_structured_citations": true,
    "has_multimedia": true
  }
}
```

핵심 규칙:

- 탐색 결과는 모두 이 객체로 정규화한다.
- 퍼블리셔는 원문이 아니라 이 객체만 읽는다.
- 포맷이 바뀌어도 인터페이스는 유지한다.

---

## 6. 지원할 콘텐츠 형태

초기 버전에서 지원할 콘텐츠 형태는 아래 10개로 제한한다.

### 6.1 `reach_reel`

- 채널: Instagram Reels, YouTube Shorts
- 목표: 도달
- 구조: `훅 -> 1개 메시지 -> 빠른 전개 -> CTA`
- 규칙: CTA는 1개만 사용하고, 왜 그 행동을 해야 하는지 1문장으로 설명한다.

### 6.2 `proof_carousel`

- 채널: Instagram
- 목표: 저장, 공유, 댓글
- 구조: `훅 -> 문제 -> 설명 -> 증거 -> CTA`

### 6.3 `short_text_take`

- 채널: Threads, LinkedIn short post
- 목표: 대화, 의견, 반응
- 구조: `주장 -> 맥락 -> 한 줄 결론`
- 규칙: 링크 유도보다 댓글, 공감, 재공유 같은 반응 유도를 우선한다.

### 6.4 `search_guide`

- 채널: Blog, Website
- 목표: 검색 유입, 신뢰 형성
- 구조: `Problem -> Solution -> Proof`
- 규칙: 제목은 검색 의도와 정확히 맞아야 하며, FAQ와 내부 링크를 포함한다.

### 6.5 `pillar_page`

- 채널: Blog, Website
- 목표: 토픽 클러스터 중심축
- 구조: `주제 개요 -> 하위 토픽 지도 -> 내부 링크 허브 -> CTA`

### 6.6 `comparison_post`

- 채널: Blog, LinkedIn, Carousel
- 목표: 고려 단계 공략
- 구조: `기준 제시 -> 비교 -> 추천 -> 주의점`

### 6.7 `case_breakdown`

- 채널: Blog, LinkedIn, YouTube
- 목표: 설계력 증명
- 구조: `상황 -> 문제 -> 조치 -> 결과 -> 교훈`

### 6.8 `contrarian_take`

- 채널: Threads, LinkedIn, YouTube
- 목표: 인식 전환, 브랜딩
- 구조: `통념 -> 반박 -> 근거 -> 대안`

### 6.9 `interactive_article`

- 채널: Blog, Website
- 목표: 체류 시간, 전환, 1st-party data 확보
- 구조: `문제 제기 -> 설명 -> 인터랙티브 블록 -> 결과 확인 -> CTA`

### 6.10 `naver_trust_post`

- 채널: Naver Blog
- 목표: 검색 신뢰, 문의, 톡톡/폼 전환
- 구조: `검색 의도 일치 제목 -> 체험/절차/비교 -> 이미지/표 -> 요약 -> CTA`
- 규칙: 출처 전문성, 문서 만족도, 주제 연재 구조를 함께 반영한다.

---

## 7. 아키텍처

전체 구조는 다음과 같다.

```text
Workflow Orchestrator
  -> Job Queue / Retry Queue / Quarantine Queue / Dead-Letter Queue
  -> Lineage Registry
Source Discovery
  -> Signal Extraction
  -> Brief Generator
  -> Candidate Scoring
  -> Format Router
  -> Content Composer
  -> Dwell-Time Optimizer
  -> Internal Link Graph Builder
  -> Metadata Optimizer
  -> Compliance Checker
  -> Asset Generator
  -> Shared Asset Hosting
  -> Platform-Native Media Upload
  -> Platform Renderers
  -> Publishers
  -> State Store / Analytics / GEO Signals
  -> Harness / Acceptance Gates
```

### 7.0 Harness Layer

역할:

- 각 단계의 입출력 계약을 검증한다.
- 상태 전이가 계획대로 움직이는지 확인한다.
- 외부 연동 전 stub 결과와 로그를 검사한다.
- 실패 상황을 주입해 retry, quarantine, approval 경로가 올바른지 확인한다.

검증 대상:

- `Codex Runner`
- `Browser Image Worker`
- `Discord Approval Gate`
- `Notion Store`
- `Publisher Adapter`
- `Orchestrator State Machine`

하네스 산출물:

- fixture 입력
- golden output
- state transition log
- failure injection report
- acceptance summary

### 7.1 Workflow Orchestrator and Queues

역할:

- 전체 워크플로를 순서대로 실행한다.
- 상태 전이를 강제한다.
- 재시도와 fallback 경로를 관리한다.
- Discord Bot 승인과 수정 요청 경로를 제어한다.

핵심 구성:

- `Job Queue`: 일반 작업 실행
- `Retry Queue`: 재시도 가능한 실패 작업
- `Quarantine Queue`: 자동 발행 불가 또는 보류 대상 작업
- `Dead-Letter Queue`: 반복 실패 또는 영구 중단 대상 작업
- `Failure Log`: 실패 원인, 단계, selector, API 응답, 세션 문제 기록

원칙:

- 상태 변경은 `Workflow Orchestrator`만 수행한다.
- `Compliance Checker`와 `Publisher`는 advisory가 아니라 hard gate다.
- 승인 경로는 `Discord Bot 승인 게이트`를 사용한다.
- queue 동작은 하네스에서 재현 가능해야 한다.

### 7.0.1 Content Lineage Registry

역할:

- `source_item -> brief -> draft -> asset -> published post` 관계를 버전 단위로 추적한다.

추적 대상:

- 원본 소스
- 브리프 버전
- 포맷 변형본
- 실험군
- 자산 버전
- 발행 결과

이 계층이 있어야 재가공, A/B 테스트, 실패 복구, 내부 링크 재생성을 같은 계보 안에서 추적할 수 있다.

### 7.0.2 Candidate Scoring

역할:

- 발행 후보를 점수화하고 우선순위를 정한다.

점수 요소:

- 채널 적합성
- 퍼널 단계 적합성
- 후킹 강도
- 증거 밀도
- 상록수 여부
- 재가공 가능성
- 정책/저작권 리스크
- 브랜드 적합성

출력:

- `priority_score`
- `format_family`
- `publish_recommendation`
- `needs_review`

### 7.0.3 Quarantine and Failure Handling

역할:

- 자동 발행이 불가한 콘텐츠를 격리하고 실패 원인을 남긴다.

기본 흐름:

1. `Compliance Checker` 또는 실행 단계가 발행 불가 상태를 감지
2. `Workflow Orchestrator`가 `Quarantine Queue` 또는 `Retry Queue`로 이동
3. 재시도 가능하면 지정 횟수만큼 재시도
4. 재시도 불가면 `quarantined` 또는 `dead-letter`

기록 항목:

- stage
- error_type
- raw_error
- timestamp
- retryable
- recovery_hint

### 7.0.4 Module Contracts

카피와 구조를 다루는 모듈이 많기 때문에 단계별 입출력 계약을 명시한다.

- `Content Composer`: 초안 생성만 담당
- `Dwell-Time Optimizer`: 본문 구조 보정만 담당
- `Retention Editor`: 첫 선택 지점, 루프, 페이싱 보정만 담당
- `Metadata Optimizer`: 제목, 썸네일 문구, 캡션, 키워드 생성만 담당

즉, 같은 레이어가 같은 필드를 무제한으로 덮어쓰지 않도록 계약을 둔다.

### 7.0.5 멀티 에이전트 구조

시스템은 아래 에이전트 집합으로 분리한다.

| 에이전트 | 책임 | 입력 | 출력 | 실패 시 처리 |
|---|---|---|---|---|
| `Orchestrator Agent` | 전체 순서 제어, 상태 전이, 재시도, quarantine 분기 | source batch, schedules, policies | job dispatch, state transitions | retry queue 또는 quarantine queue 이동 |
| `Source Scout Agent` | RSS, 블로그, 유튜브, watchlist 등에서 후보 수집 | source configs, feeds | `source_item[]` | connector 재시도, source quarantine |
| `Pattern Extractor Agent` | 훅, 포맷, CTA, 증거, 비주얼 스타일 추출 | `source_item[]` | normalized pattern signals | extraction retry 또는 quarantine |
| `Content Strategist Agent` | 대상 독자, 퍼널, 포맷, 우선순위 결정 | extracted signals | scored brief, platform plan | low confidence 시 quarantine |
| `Composer Agent` | 콘텐츠 초안 작성 | brief | draft content object | redraft 1회 후 quarantine |
| `Retention Editor Agent` | 후킹, 열린 루프, CTA, 페이싱 보정 | draft | retention-optimized draft | previous draft rollback |
| `Link Architect Agent` | 토픽 클러스터, 내부 링크, 후속 글 후보 설계 | optimized draft, site graph | internal links, pillar/support map | orphan backlog에 기록 |
| `Visual Director Agent` | 비주얼 방향, 레이아웃, 커버 문구 결정 | optimized draft | asset brief, hierarchy notes | fallback template 사용 |
| `Asset Producer Agent` | 카드, 썸네일, 비디오, 표 등 생성 | asset brief | render-ready assets | asset retry queue |
| `Metadata Agent` | 제목, 썸네일 문구, 캡션, 해시태그 최적화 | content + assets | metadata package | alternate variant 생성 |
| `Compliance Agent` | 저작권, 광고 표기, 정책 리스크 판정 | full package | compliance report, approve/block | quarantine |
| `Publisher Agent` | 채널별 API 발행 | approved package | platform post ids, logs | idempotent retry 또는 compensate |
| `Analytics Agent` | 성과 수집 및 표준화 | published posts | KPI snapshots | partial metrics 기록 |
| `Experiment Agent` | 실험 설계, 승자 판정, 규칙 갱신 | KPI snapshots, lineage | experiment updates, next tests | no-decision 보류 |

핵심 handoff 체인:

1. `Source Scout Agent`
2. `Pattern Extractor Agent`
3. `Content Strategist Agent`
4. `Composer Agent`
5. `Retention Editor Agent`
6. `Link Architect Agent`
7. `Visual Director Agent`
8. `Asset Producer Agent`
9. `Metadata Agent`
10. `Compliance Agent`
11. `Publisher Agent`
12. `Analytics Agent`
13. `Experiment Agent`

### 7.0.6 스킬 체계

에이전트는 아래 재사용 가능한 스킬을 조합해 사용한다.

| 스킬 | 역할 | 주 사용 에이전트 |
|---|---|---|
| `source-discovery-skill` | 피드 수집, watchlist 순회, dedupe | Source Scout Agent |
| `codex-cli-analysis-skill` | 로컬 문맥 기반 분석, 브리프 작성, 장문 초안 생성, 리뷰 | Pattern Extractor Agent, Content Strategist Agent, Composer Agent, Retention Editor Agent, Experiment Agent |
| `pattern-extraction-skill` | 훅, CTA, 포맷, 증거, 스타일 추출 | Pattern Extractor Agent |
| `brief-scoring-skill` | audience, funnel, format fit, priority score 계산 | Content Strategist Agent |
| `shortform-script-skill` | 릴스/쇼츠 구조화, 1메시지 설계, 루프 엔딩 | Composer Agent, Retention Editor Agent |
| `blog-structure-skill` | PSP/PAS/AIDA 적용, FAQ, GEO 구조, section flow | Composer Agent |
| `retention-optimization-skill` | hook tightening, open loops, CTA compression | Retention Editor Agent |
| `internal-linking-skill` | pillar/support map, anchor, orphan 방지 | Link Architect Agent |
| `visual-brief-skill` | 썸네일 논리, 슬라이드 위계, 커버 문구 | Visual Director Agent |
| `template-rendering-skill` | 브랜드 안전한 자산 조립 | Asset Producer Agent |
| `browser-automation-skill` | 브라우저 기반 생성 서비스 조작, 결과 다운로드, 세션 유지 | Asset Producer Agent |
| `metadata-optimization-skill` | 검색형/브라우즈형 제목, 키워드, 해시태그 | Metadata Agent |
| `policy-compliance-skill` | 광고 표기, 저작권, 음원, 스팸 리스크 점검 | Compliance Agent |
| `publisher-adapter-skill` | 플랫폼별 payload 구성, idempotency, retry | Publisher Agent |
| `analytics-interpretation-skill` | retention, quality, conversion 해석 | Analytics Agent |
| `experiment-design-skill` | 단일 변수 실험 설계, 승자 판정, rollout | Experiment Agent |

운영 원칙:

- 한 에이전트는 1차 책임 스킬 1~3개만 가진다.
- 상태 전이는 스킬이 아니라 `Orchestrator Agent`가 수행한다.
- `Compliance Agent`와 `Publisher Agent`는 hard gate다.
- 브라우저 자동화가 필요한 자산 생성은 `playwright` 계열 스킬을 우선 사용한다.
- 분석과 핵심 글 생성은 `Codex CLI`를 1차 추론 엔진으로 사용한다.

### 7.0.7 Execution Runtime Model

시스템은 현재 배포 프로필에서 아래 4개 런타임으로 구분한다.

- `Server Runtime`
  - 상태 저장, 큐, 오케스트레이션, 스케줄러, 로컬 규칙 엔진
- `Codex CLI Runtime`
  - 분석, 브리프 생성, 글 초안, 리라이팅, 실험 해석
- `External API Runtime`
  - 발행 API, 호스팅 API, 공식 생성 API
- `Browser Automation Runtime`
  - 웹 UI 기반 이미지 생성, API 없는 관리자 화면 조작

기본 원칙:

- `Codex CLI Runtime`을 분석과 글 생성의 기본 런타임으로 둔다.
- 외부 fallback LLM은 사용하지 않는다.
- 발행은 가능한 한 공식 API를 우선한다.
- API가 없는 기능만 브라우저 자동화 런타임으로 보낸다.
- 현재 배포 프로필은 로컬 단독 실행을 전제로 한다.

### 7.0.8 Runtime Mapping

| 에이전트 | Primary Runtime | Secondary / Fallback Runtime | 비고 |
|---|---|---|---|
| `Orchestrator Agent` | Server Runtime | - | 상태 전이와 큐 소유 |
| `Source Scout Agent` | Server Runtime | Browser Automation Runtime | RSS/API 우선, UI 소스는 브라우저 |
| `Pattern Extractor Agent` | Codex CLI Runtime | - | 깊은 읽기와 구조 추출은 Codex 우선 |
| `Content Strategist Agent` | Codex CLI Runtime | - | 포맷/퍼널/우선순위 판단 |
| `Composer Agent` | Codex CLI Runtime | - | 핵심 초안은 Codex로 생성 |
| `Retention Editor Agent` | Codex CLI Runtime | - | 후킹, 루프, CTA, 페이싱 보정 |
| `Link Architect Agent` | Codex CLI Runtime | Server Runtime | 추론은 Codex, 그래프 저장은 서버 |
| `Visual Director Agent` | Codex CLI Runtime | - | 비주얼 방향은 Codex 우선 |
| `Asset Producer Agent` | Server Runtime | Browser Automation Runtime / External API Runtime | 템플릿은 로컬, 생성 서비스는 외부/브라우저 |
| `Metadata Agent` | Codex CLI Runtime | - | 메타 생성도 Codex로 통일 |
| `Compliance Agent` | Server Runtime | Codex CLI Runtime | 룰 체크는 서버, 애매한 판정은 Codex 검토 |
| `Publisher Agent` | External API Runtime | Browser Automation Runtime | 공식 API 우선, 필요 시 브라우저 fallback |
| `Analytics Agent` | Server Runtime | - | 현재 배포 프로필은 로컬 실행 로그와 발행 결과 중심 |
| `Experiment Agent` | Codex CLI Runtime | Server Runtime | 판단은 Codex, 집계는 서버 |

### 7.0.9 Codex CLI 적용 범위

`Codex CLI`를 우선 적용하는 작업:

- source 패턴 분석
- hook, proof, CTA 구조 추출
- brief 작성
- audience / funnel / format 결정
- 블로그 초안 작성
- 숏폼 스크립트 작성
- retention editing
- 실험 결과 해석
- 최종 품질 리뷰

Codex CLI가 아닌 외부 기능이 더 적합한 작업:

- 이미지 생성
- 퍼블릭 자산 호스팅
- 플랫폼 발행
- 플랫폼 미디어 업로드

### 7.0.10 Optional Providers

현재 배포 프로필의 provider 고정값:

- `Primary Reasoning Engine`: Codex CLI
- `Fallback LLM`: 사용하지 않음
- `Image Generation Provider`: BrowserAutomationImageProvider
- `Image Generation Targets`: Gemini 웹 UI, 나노바나나
- `Publishing Provider`: 공식 API 우선, 필요 시 브라우저 자동화 fallback 허용
- `Secrets Management`: 로컬 `.env`
- `Deployment Mode`: 로컬 단독 실행
- `Persistence Layer`: 외부 저장소 사용
- `Persistence Provider`: Notion
- `Publishing Cadence`: 채널별 콘텐츠 하루 1건
- `Performance Analytics Connectors`: 사용하지 않음

남은 결정 항목:

- `Notion Schema`: 초기안 작성 후 구현 중 조정

### 7.1 Source Discovery

역할:

- 참고할 콘텐츠를 수집한다.

대상 소스:

- 블로그/RSS
- 뉴스레터 아카이브
- 유튜브 채널/영상 메타데이터
- 스레드/인스타 공개 텍스트 범위
- 내부 작업 로그
- 기존 블로그/문서

출력:

- `source_item[]`

### 7.2 Signal Extraction

역할:

- 소스의 구조적 특징만 추출한다.

추출 항목:

- topic
- angle
- hook_type
- format_type
- evidence_type
- tone
- visual_style
- cta_type
- estimated_depth

### 7.3 Brief Generator

역할:

- 추출된 신호를 바탕으로 발행 가능한 브리프를 만든다.

출력:

- 목표
- 타깃 독자
- 핵심 메시지
- 예상 포맷
- 사용할 증거 유형
- 위험도

### 7.4 Format Router

역할:

- 브리프를 어떤 콘텐츠 구조로 패키징할지 결정한다.

예시 규칙:

- 짧고 강한 주장 + 트렌드성 주제 -> `short_text_take`
- 사례 + 수치 + 설명 가능 -> `proof_carousel` 또는 `case_breakdown`
- 검색 의도 강한 질문형 주제 -> `search_guide`
- 강한 반대 의견 가능 -> `contrarian_take`
- 짧은 팁 1개 -> `reach_reel`
- 네이버 검색 문맥과 후기/절차 성격이 강함 -> `naver_trust_post`

### 7.5 Content Composer

역할:

- 선택된 포맷에 맞춰 원고를 생성한다.

출력 예시:

- 스레드용 짧은 문안
- 인스타 캐러셀 슬라이드 초안
- 블로그 개요 및 본문
- 유튜브 숏츠 스크립트

추가 원칙:

- 블로그는 첫 문단에서 문제 해결 가능성을 즉시 제시한다.
- 중간 섹션에는 열린 루프와 다음 정보 예고를 포함한다.
- 결론 직전 CTA를 넣기보다 `CTA 섹션 블록`으로 문맥을 강화한다.
- 숏폼은 `한 콘텐츠=주 CTA 1개` 원칙을 지킨다.

### 7.6 Dwell-Time Optimizer

역할:

- 블로그/롱폼 콘텐츠의 체류 시간을 높이도록 구조를 보정한다.

처리 항목:

- 첫 문장 후킹 강화
- PAS/AIDA/4P's/PASTOR 중 적합한 프레임워크 선택
- 자이가르닉 효과용 열린 루프 삽입
- 시각적 쉼표 위치 결정
- 딥 캡션 생성
- CTA 섹션 위치 결정

### 7.6.1 Retention Editor

역할:

- 숏폼과 롱폼의 이탈 지점을 줄이도록 구조를 보정한다.

처리 항목:

- 첫 선택 지점 문장 압축
- 1문장=1장면 원칙 점검
- 진행률 바 또는 단계 신호 삽입
- 미니 클리프행어 삽입
- 마지막 루프 또는 다음 행동 연결

### 7.7 Internal Link Graph Builder

역할:

- 토픽 클러스터와 내부 링크 루프를 생성한다.

출력:

- pillar page 연결
- supporting article 추천
- exact/partial match anchor 제안
- orphan 방지용 링크 후보

원칙:

- 한 글은 최소 2개 이상의 문맥적 내부 링크를 가진다.
- 신규 글은 기존 핵심 페이지로 권위를 전달한다.
- 검색/전환 페이지로 가는 가상 사일로 구조를 지원한다.

### 7.8 Metadata Optimizer

역할:

- 제목, 썸네일 문구, 캡션, 해시태그, 키워드를 플랫폼별 신호에 맞춰 최적화한다.

원칙:

- 해시태그는 많이 넣는 것보다 검색 문맥에 맞는 적정 수를 쓴다.
- 제목은 클릭 유도보다 정확성을 우선한다.
- 유튜브는 검색형/브라우즈형 제목을 분리 실험한다.
- 인스타와 틱톡 계열은 자막과 캡션 키워드의 일치를 중시한다.

### 7.9 Compliance Checker

역할:

- 발행 전에 정책, 광고, 저작권, 스팸 리스크를 점검한다.

체크 항목:

- 상업/협찬 라벨 필요 여부
- 음원 라이선스
- 저작권/재사용 위험
- 플랫폼별 커뮤니티 가이드라인
- 검색 제한 위험 요소

산출물:

- `compliance_report`
- `disclosure_flags`
- `license_evidence`
- `policy_check_snapshot`
- `approve | review_required | block`

### 7.10 Asset Generator

역할:

- 이미지, 카드, 썸네일, 쇼츠 자막용 비주얼 자산을 만든다.

원칙:

- AI는 배경과 보조 그래픽에 사용한다.
- 최종 결과물은 템플릿 엔진이 조립한다.
- 한글 타이포와 브랜드 일관성은 템플릿이 담당한다.
- 블로그용 표, 도표, 요약 박스, pull quote도 시각 자산으로 본다.
- 시각 요소는 본문 흐름을 끊는 장식이 아니라 체류 시간 장치로 설계한다.

자산 생성 provider:

- `TemplateProvider`: 로컬 템플릿 기반 카드/썸네일 렌더링
- `BrowserAutomationImageProvider`: 브라우저를 조작해 웹 기반 생성 서비스를 사용

선택 규칙:

- 현재 배포 프로필은 `BrowserAutomationImageProvider`를 사용한다.
- 단순 카드/표/커버는 `TemplateProvider`를 우선한다.

### 7.10.1 BrowserAutomationImageProvider

역할:

- 브라우저를 조작해 이미지 생성 웹 서비스를 사용하고 결과물을 로컬 파이프라인으로 반환한다.

대표 흐름:

1. 로그인 세션 확인
2. 생성 모델/모드 선택
3. 프롬프트 입력
4. 생성 완료까지 대기
5. 결과 이미지 다운로드
6. 파일명/메타데이터 정리
7. checksum / provenance 기록
8. 실패 시 재시도 또는 quarantine

적용 예:

- Gemini 웹 UI
- 나노바나나 같은 웹 기반 이미지 생성 서비스
- 사내 비공개 이미지 생성 콘솔

운영 규칙:

- 브라우저 조작은 `playwright` 스킬 또는 동등한 브라우저 자동화 계층으로 수행한다.
- UI selector는 버전 변경에 깨질 수 있으므로 snapshot 기반으로 관리한다.
- 로그인, 세션 만료, CAPTCHA, rate limit, UI 변경을 실패 원인으로 따로 기록한다.
- 다운로드 결과는 즉시 checksum과 provenance를 기록한다.
- 생성이 끝나도 다운로드가 실패하면 발행 단계로 넘기지 않는다.
- 현재 배포 프로필은 Gemini 웹 UI와 나노바나나를 1차 생성 대상으로 고정한다.

### 7.11 Asset Hosting

역할:

- 생성된 자산을 퍼블릭 URL로 업로드한다.

권장 저장소:

- S3
- Cloudflare R2
- Cloudinary
- 자사 CDN

호스팅이 필요한 이유:

- 인스타그램과 스레드는 퍼블릭 `image_url` 또는 `video_url`이 필요한 경우가 많다.
- 로컬 파일 경로는 외부 플랫폼이 접근할 수 없다.
- 블로그/웹사이트 커버 이미지도 외부 접근 가능한 URL이 있어야 재사용이 쉽다.

즉, 호스팅은 블로그 때문만이 아니라 `소셜 발행용 미디어 URL 확보` 때문에 필요하다.

추가 검증:

- `URL health check`
- `TTL 검증`
- `mime/type 검증`
- `CDN propagation 확인`
- `retryable asset publish`

### 7.11.1 Platform-Native Media Upload

역할:

- 단순 퍼블릭 CDN 업로드가 아니라 플랫폼 고유 업로드 절차가 필요한 자산을 처리한다.

예:

- YouTube video upload
- LinkedIn image asset upload
- Naver editor image upload
- CMS native media library upload

### 7.12 Platform Renderers

역할:

- 표준 콘텐츠 객체를 플랫폼별 업로드 payload 직전 형태로 변환한다.

예:

- Instagram Renderer
  - 캡션
  - 캐러셀 슬라이드 이미지 목록
  - 릴스 설명
  - 커버 문구
- Threads Renderer
  - 짧은 본문
  - 첨부 이미지 0~1장
- Blog Renderer
  - HTML/Markdown
  - SEO title
  - excerpt
  - mid-article visual blocks
  - internal link blocks
  - CTA section
  - structured data
  - FAQ block
  - Naver-friendly sectioning
- Naver Renderer
  - search-intent title
  - section blocks
  - image placement plan
  - in-post CTA
  - internal link suggestions
- YouTube Renderer
  - 제목
  - 설명
  - 태그
  - 썸네일
  - 영상 파일 경로
  - 검색형/브라우즈형 제목 variants

### 7.13 Publishers

역할:

- 실제 플랫폼 API 호출
- 상태 기록
- 오류 처리

현재 배포 원칙:

- 발행은 공식 API를 우선 사용한다.
- 공식 API가 부족하거나 업로드 제약이 큰 경우 브라우저 자동화를 fallback으로 허용한다.
- 브라우저 fallback을 사용할 때도 idempotency, failure log, quarantine 규칙은 동일하게 적용한다.

퍼블리셔 공통 인터페이스:

```text
validate(content)
render(content)
upload_assets(rendered)
publish(rendered)
rollback_or_compensate(result)
record_compliance(report)
record_result(result)
```

### 7.14 State Store

역할:

- 중복 업로드 방지
- 실패 재시도
- 예약 발행
- 성과 수집

저장 위치 원칙:

- 상태 저장은 로컬 파일이 아니라 외부 저장소를 기본값으로 둔다.
- 로컬은 캐시와 임시 작업 파일만 사용한다.
- 최종 시스템 상태, lineage, publish log, compliance report는 외부 저장소에 적재한다.

현재 배포 프로필:

- 상태 저장소는 `Notion`으로 고정한다.
- 단일 테이블이 아니라 `여러 데이터베이스 + Relation + Rollup` 구조를 사용한다.
- 한 테이블은 한 객체 유형만 담당한다.

구조 원칙:

- `Source Items`, `Briefs`, `Content Items`, `Assets`, `Publish Attempts`, `Failures`, `Experiments`를 분리한다.
- 객체 간 연결은 `Relation`으로 표현한다.
- 요약 상태, 최근 실패 여부, 발행 수 등은 `Rollup`으로 표현한다.
- 같은 행에 원본, 초안, 자산, 발행 로그를 섞지 않는다.

필수 저장 항목:

- content_id
- source_refs
- format_family
- platform
- asset_urls
- asset_upload_status
- publish_attempt_id
- published_post_id
- published_at
- platform_result[]
- indexing_status
- experiment_variant
- quarantine_reason
- retry_count
- status
- error_log
- distribution_surface
- title_variant_used
- primary_cta_type
- compliance_report_id
- idempotency_key

### 7.15 Analytics Layer

역할:

- 현재 배포 프로필에서는 외부 분석 API를 연결하지 않고, 로컬 실행 로그와 발행 결과를 중심으로 기록한다.

KPI 트리:

- `Reach`: impressions, reach, views
- `Retention`: engaged views, average watch time, completion rate, dwell time, hook hold rate, loop rate
- `Quality`: saves, shares, comments, follows
- `Conversion`: profile clicks, link clicks, leads, purchases

채널별 세부 KPI:

- `Short-form`: hook hold rate, average watch time, completion rate, loop rate, saves, shares
- `Blog / Website`: dwell time, scroll depth, internal link CTR, return visits, CTA CTR
- `Naver Blog`: indexation, query-level CTR, position, search query inflow, neighbor/follow conversion, inquiry conversion, reflection delay

집계 차원:

- platform
- format_family
- source pattern
- hook pattern
- CTA type
- audience
- experiment variant

실험 원칙:

- 같은 주제, 같은 길이, 같은 포맷에서 변수 1개만 바꾼다.
- 유기 콘텐츠는 24~72시간 간격의 준실험으로 본다.
- 승자 판정은 조회수보다 retention, quality, conversion을 함께 본다.

실험 계약:

- `승자 판정 기간`을 미리 고정한다.
- `최소 샘플` 미만이면 no-decision 처리한다.
- 채널별 1차 지표를 따로 둔다.
- 지연 전환은 attribution window 안에서만 반영한다.
- 패배 실험은 중단 조건을 넘으면 자동 종료한다.

현재 배포 프로필:

- 외부 분석 커넥터 미사용
- 로컬 state, publish result, execution log만 저장
- 향후 필요 시 YouTube Analytics, Meta Insights, Search Console, Search Advisor를 별도 연결

---

## 8. 이미지와 영상 생성 계획

### 8.1 기본 원칙

이미지는 매번 같은 방식으로 생성하지 않는다. 대신 다음 3단계 구조를 고정한다.

1. `visual brief 생성`
2. `배경/보조 비주얼 생성`
3. `템플릿 합성`

즉, 완전 자유 생성형이 아니라 하이브리드 방식으로 간다.

추가로 생성 경로는 3가지 provider 중 하나를 선택한다.

- `TemplateProvider`
- `BrowserAutomationImageProvider`

### 8.2 이유

- 브랜드 톤 유지가 쉽다.
- 한글 텍스트 품질을 제어할 수 있다.
- 인스타 캐러셀, 썸네일, 블로그 커버를 일관되게 뽑을 수 있다.
- AI 생성물의 변동성을 흡수할 수 있다.
- 블로그의 시각적 계층 구조와 시각적 쉼표를 안정적으로 설계할 수 있다.

### 8.3 출력 규격

초기 버전은 아래만 지원한다.

- 인스타 캐러셀: `1080x1350`
- 스레드/링크드인 이미지: `1200x1200`
- 유튜브 썸네일: `1280x720`
- 블로그 커버: `1600x900`

### 8.4 업로드 방식

생성된 최종 파일은 반드시 스토리지에 업로드해 퍼블릭 URL을 확보한다.

이후:

- Instagram: `image_url` 또는 `video_url`
- Threads: `image_url`
- Blog: 내부 미디어 또는 CDN URL

### 8.4.1 브라우저 자동화 기반 생성 경로

웹 UI만 제공하는 이미지 생성 서비스는 브라우저 자동화로 연결한다.

권장 흐름:

1. `Visual Director Agent`가 이미지 브리프와 프롬프트 생성
2. `Asset Producer Agent`가 `BrowserAutomationImageProvider` 선택
3. Playwright 기반 브라우저 세션 실행
4. 서비스 로그인 상태 확인
5. 모델과 생성 옵션 선택
6. 프롬프트 입력 후 생성 요청
7. 결과 이미지 다운로드
8. 로컬 템플릿 합성 또는 그대로 업로드
9. 최종 자산을 CDN/R2/S3 등에 업로드

적용 메모:

- Gemini 웹 UI와 나노바나나 같은 서비스는 이 경로로 붙일 수 있다.
- 이 경우 생성 품질은 외부 서비스에 의존하고, 로컬은 오케스트레이션과 후처리를 담당한다.
- 브라우저 경로는 UI 변경에 취약하므로 selector maintenance와 실패 로그가 필수다.
- CAPTCHA나 로그인 갱신이 필요한 경우 quarantine 처리하고 실패 로그를 남긴다.

### 8.5 블로그 시각 구조 원칙

블로그 자산은 단순 커버 이미지만 의미하지 않는다.

반드시 고려할 요소:

- H1 아래 핵심 요약 박스
- 중간 비교 표
- pull quote
- deep caption
- 데이터 카드
- CTA 섹션 배경 블록

이 요소들은 모두 체류 시간 최적화 자산으로 취급한다.

---

## 9. 플랫폼별 계획

아래 규칙은 2026년 3월 31일 기준 공개된 공식 문서와 1차 자료를 우선 반영한다.

## 9.1 Instagram

자동화 대상:

- Reels
- Carousel

MVP 범위:

- 이미지 캐러셀 업로드
- 릴스용 영상 URL 업로드
- 캡션 자동 생성

정책:

- 원본성 없는 대량 반복 카드 생성 금지
- 동일 템플릿 반복 시 제목/훅/전개 구조도 함께 바뀌어야 함
- 저장/공유형 CTA를 우선 실험한다.

상위 노출 반영 규칙:

- `original-first`: 재업로드, 경미 편집, 워터마크 재활용보다 원본 제작물을 우선한다.
- `freshness`: 시의성 있는 원본 게시물을 우선 배포한다.
- `cover accuracy`: 커버 문구와 첫 장면은 실제 내용과 정확히 일치해야 한다.
- `save/share design`: 저장과 공유를 유도하는 체크리스트, 사례, before/after 구조를 우선한다.
- `caption fit`: 캡션 첫 1~2줄에 핵심 맥락과 보상을 배치한다.
- `keyword relevance`: 해시태그는 과다 삽입하지 않고 주제 적합성과 검색 맥락 위주로 제한한다.

업로드 시 적용:

- 동일 영상의 단순 재가공본은 자동 발행 우선순위를 낮춘다.
- 인스타 전용 커버 문구를 별도로 생성한다.
- 게시 직전 `originality`, `cover-text accuracy`, `caption relevance` 점검을 통과해야 한다.

## 9.2 YouTube

자동화 대상:

- Shorts
- Long-form

MVP 권장 범위:

- Shorts 중심
- 롱폼은 2차 범위

정책:

- 반복적 재활용 영상 금지
- 타 채널 영상 재편집 후 업로드 금지
- 해설, 시연, 오리지널 구성 중심으로 설계
- Shorts는 `Engaged views`와 평균 시청 지속시간을 주요 비교 지표로 둔다.

상위 노출 반영 규칙:

- `performance + personalization`: 포맷 자체가 아니라 시청자 반응과 개인화 성과를 우선한다.
- `hook hold`: Shorts는 첫 선택 지점에서 `choose to view`, 평균 시청 지속시간, 평균 시청 비율을 높여야 한다.
- `title-thumbnail truth`: 제목과 썸네일은 클릭 유도보다 내용 정확성이 우선이다.
- `description keywords`: 설명 첫 줄에 핵심 주제와 검색 키워드를 명확히 넣는다.
- `retention diagnostics`: intro retention, dips, spikes를 기준으로 훅과 중간 전개를 수정한다.
- `no misleading metadata`: 과장된 제목, 썸네일, 설명은 디스커버리와 정책 양쪽에서 리스크다.

업로드 시 적용:

- Shorts는 `hook hold rate`, `avg view duration`, `avg % viewed`, `engaged views`를 저장한다.
- 제목은 `search title`과 `browse title` 두 변형을 생성한다.
- 설명란은 첫 2~3줄을 검색형 요약으로 고정한다.
- 썸네일/제목이 영상 내용과 어긋나면 발행을 차단한다.

## 9.3 Threads

자동화 대상:

- 짧은 의견 포스트
- 이미지 포함 포스트

구조:

- 짧고 단일 메시지 중심
- 질문형 마무리 가능

상위 노출 반영 규칙:

- `topic tagging`: 주제 태그를 포함한 게시물을 우선한다.
- `conversation fit`: 하나의 주장과 하나의 질문으로 대화 진입 장벽을 낮춘다.
- `community alignment`: 프로필 토픽, 커뮤니티, 커스텀 피드와 맞는 게시물을 우선한다.
- `reply quality`: 댓글과 quote를 유도하되, 소음이 큰 주제는 답글 제어 옵션을 고려한다.

업로드 시 적용:

- 모든 Threads 후보는 관련 `topic tag` 후보를 함께 생성한다.
- 한 게시물에 메시지는 하나만 남기고 불필요한 링크성 문장을 줄인다.
- 커뮤니티형 주제는 일반 타임라인용 포스트와 별도로 분기한다.

## 9.4 Blog / Website

자동화 대상:

- Markdown/HTML 게시
- SEO title, excerpt, category 생성

역할:

- 검색 자산 축적
- 다른 플랫폼용 원본 문서 저장소
- FAQ, structured data, 내부 링크 허브를 통해 검색엔진과 생성형 엔진 모두를 고려한다.

상위 노출 반영 규칙:

- `people-first`: 검색 조작이 아니라 사용자 문제 해결을 우선한다.
- `original value`: 원본 정보, 분석, 경험, 리서치, 해설을 포함한다.
- `clear title`: 페이지 제목과 H1은 과장 없이 내용을 요약해야 한다.
- `unique description`: 페이지별 meta description은 고유한 요약으로 생성한다.
- `structured data`: Article, Breadcrumb, FAQ, HowTo 등 지원되는 구조화 데이터를 적용한다.
- `who/how/why`: 작성 주체, 생성 방식, 작성 목적이 신뢰 가능하게 보여야 한다.
- `internal loop`: 관련 글, pillar page, FAQ, CTA section으로 후속 탐색을 설계한다.

업로드 시 적용:

- 블로그 렌더러는 `SEO title`, `meta description`, `FAQ`, `structured data`를 함께 생성한다.
- 본문은 `문제 해결`, `원본성`, `출처`, `내부 링크`, `CTA` 점검을 통과해야 한다.
- GEO 대응을 위해 표, 정의, 요약, 이미지, FAQ 블록을 우선 배치한다.

## 9.5 LinkedIn

자동화 대상:

- 짧은 인사이트 포스트
- 이미지 포함 포스트
- 사이트/블로그 유입용 해설 포스트

핵심 원칙:

- 과장보다 명확한 문제 정의와 실무적 인사이트를 우선한다.
- 첫 2~3문장에서 대상 독자와 얻는 보상을 분명히 한다.
- 링크 삽입은 맥락이 있을 때만 사용하고, 링크 없이도 본문 자체 가치가 있어야 한다.

업로드 시 적용:

- `search title`보다 `professional hook`을 우선 생성한다.
- 본문은 1개 핵심 주장과 2~4개 지원 포인트로 제한한다.
- 이미지 첨부 시 텍스트와 커버 문구가 동일한 메시지를 반복하지 않도록 조정한다.

## 9.6 LINE

자동화 대상:

- 짧은 메시지형 포스트
- 링크 동반 공지형 포스트
- 카드/이미지 동반 포스트

핵심 원칙:

- 짧고 명확한 한 가지 메시지를 우선한다.
- 링크 클릭 또는 채널 이동 목적이 분명해야 한다.
- 과도한 해시태그, 스팸성 반복 발행, 의미 없는 홍보문구를 피한다.
- 이미지가 붙는 경우 첫 문장과 비주얼 메시지가 충돌하지 않아야 한다.

운영 지표:

- 클릭
- 전환
- 도달
- 메시지 반응
- 채널 이동

상위 노출 반영 규칙:

- `single-message clarity`: 한 포스트에 메시지는 하나만 남긴다.
- `visual-text match`: 이미지와 본문 첫 문장이 같은 약속을 해야 한다.
- `click intent`: 링크를 넣는 경우 클릭 이유가 첫 2문장 안에 드러나야 한다.
- `channel fit`: LINE 채널 문법에 맞는 짧은 길이와 즉시 이해 가능한 문장을 우선한다.
- `repeat control`: 동일 캠페인 반복 발행은 간격과 표현 변형을 둔다.

업로드 시 적용:

- LINE 전용 짧은 카피 템플릿을 사용한다.
- 링크 포함 시 preview와 본문 첫 문장을 함께 점검한다.
- 현재 배포 프로필에서 `Naver Blog`는 제외하고 `LINE`만 지원한다.

---

## 10. 자동화 모드

시스템은 최소 5개의 자동화 모드를 가진다.

### 10.1 Original Generation

- 탐색 신호를 보고 새 콘텐츠를 생성

### 10.2 Curated Commentary

- 특정 계정/글/영상의 구조와 아이디어를 참고해 해설형 콘텐츠 생성

### 10.3 Repurpose

- 기존 블로그/노트/영상에서 다른 플랫폼용 파생 콘텐츠 생성

### 10.4 Loop Expansion

- 발행된 블로그를 기준으로 내부 링크 후보, 후속 글 후보, 요약 캐러셀, 숏츠, 스레드 파생안을 자동 생성

### 10.5 Experiment Mode

- 제목, 후킹 문장, CTA, 커버 문구, 길이, 첫 장면을 변수 1개 기준으로 반복 실험
- 승자 판정 기간, 최소 샘플, 채널별 1차 KPI, 중단 조건을 사전에 고정한다.

---

## 11. 상태 머신

권장 상태는 다음과 같다.

- `discovered`
- `analyzed`
- `briefed`
- `drafted`
- `rendered`
- `awaiting_approval`
- `revision_requested`
- `approved`
- `scheduled`
- `partially_published`
- `published`
- `indexing`
- `failed`
- `quarantined`
- `archived`

전이 예시:

```text
discovered
  -> analyzed
  -> briefed
  -> drafted
  -> rendered
  -> awaiting_approval
  -> approved
  -> scheduled
  -> published
```

실패 시:

```text
published 실패
  -> failed
  -> retry queued
  -> published
```

추가 원칙:

- 상태 전이는 `Orchestrator Agent`만 수행한다.
- Discord Bot 승인 대기 시 `awaiting_approval`
- 수정 요청 수신 시 `revision_requested`
- 승인 완료 시 `approved`
- 일부 채널만 성공 시 `partially_published`
- 검색 반영 대기 시 `indexing`
- 정책/저작권 격리 시 `quarantined`

---

## 12. 운영 정책

### 12.1 원본성 정책

- 외부 콘텐츠는 구조 학습과 해설의 근거로만 사용
- 원문 복제 금지
- 이미지 재사용 금지
- 유튜브는 재사용/반복 콘텐츠 리스크 우선 관리
- AI 평균값 같은 문체는 감점
- 독자 고충, 관점, 사례, 데이터가 없는 제너럴리스트 문서는 발행 우선순위를 낮춤

### 12.2 검수 정책

검수는 자동 승인 방식이 아니라 `Discord Bot 승인 게이트`를 사용한다.

아래 조건이면 반드시 승인 요청 본문에 명시한다.

- copyright_risk = medium 이상
- 특정 기업/브랜드/사람 비평 포함
- 수치 근거가 약함
- 외부 콘텐츠 의존도가 높음

승인 결과:

- 승인 시 `approved`
- 수정 요청 시 `revision_requested`
- 장기 보류 또는 위험 판정 시 `quarantined`

### 12.3 업로드 정책

- 드라이런 모드 지원
- 예약 발행 지원
- 채널별 rate limit 고려
- 동일 주제 과다 반복 방지
- 숏폼은 CTA를 1개만 남긴다.
- 제목과 썸네일은 실제 내용과 정확히 일치해야 한다.

CTA 정책 세분화:

- `short-form`: primary CTA 1개만 허용
- `blog/article`: primary CTA 1개 + secondary CTA로 내부 링크/요약 박스 허용
- `naver_trust_post`: primary CTA 1개 + 문맥적 내부 링크와 문의 유도 허용

### 12.4 GEO 대응 정책

- 통계, 사례, 표, 원본 관점을 포함한 문서를 우선 생성
- AI 요약 엔진이 인용하기 쉬운 구조화된 제목, 표, 정의, 요약을 포함
- 텍스트만이 아니라 차트, 표, 영상, 인터랙티브 요소가 결합된 문서를 우선시

### 12.5 광고/저작권/플랫폼 표기 정책

- 유료 프로모션, 협찬, 브랜디드 콘텐츠는 플랫폼 라벨 규칙에 맞게 명시
- 상업 목적 영상은 음원 라이선스 범위를 점검
- 재사용 영상, 타인 자산, 과도한 해시태그, 스팸성 발행을 금지

---

## 13. MVP 범위

초기 버전은 범위를 줄여야 한다.

### 13.1 지원 소스

- RSS/블로그
- 유튜브 영상 메타데이터
- 수동 URL 입력
- 내부 노트/문서
- 네이버 블로그 기존 자산

### 13.2 지원 포맷

- `proof_carousel`
- `short_text_take`
- `search_guide`
- `reach_reel`
- `pillar_page`
- `interactive_article`
- `naver_trust_post`

### 13.3 지원 채널

- Instagram
- Threads
- Blog / Website
- LinkedIn
- LINE

YouTube 계열은 참고 분석 대상으로만 두고 현재 배포 프로필에서는 제외한다.

### 13.4 업로드 모드

- dry-run
- scheduled publish
- auto publish
- harness-run

### 13.5 발행 빈도

- 기본 발행 빈도는 `채널별 콘텐츠 하루 1건`으로 고정한다.

---

## 14. 구현 우선순위

모든 Phase는 `하네스 준비 -> stub 구현 -> 실제 연동` 순서로 진행한다.

### Phase 0. Harness Foundation

- fixture 디렉토리 구조 생성
- 상태 전이 검증 규칙 정의
- log assertion 규칙 정의
- stub acceptance 기준 정의
- 채널별 contract test 항목 정의

### Phase 1. 구조 확정

- 표준 콘텐츠 객체 설계
- 포맷 10종 스펙 확정
- 플랫폼 렌더러 인터페이스 확정
- 상태 저장 구조 설계
- 하네스용 input/output schema 고정

### Phase 2. 탐색과 브리프 생성

- 소스 수집기 구현
- 신호 추출기 구현
- 브리프 생성기 구현
- 포맷 라우터 구현
- source -> brief 하네스 통과

### Phase 2.5. 체류 시간 엔진

- 후킹 프레임워크 선택기 구현
- 열린 루프 삽입기 구현
- 내부 링크 그래프 생성기 구현
- CTA 섹션 생성기 구현
- content rewrite 하네스 통과

### Phase 2.6. 메타데이터/컴플라이언스 엔진

- 제목/썸네일/캡션 최적화기 구현
- 정책 라벨 체크기 구현
- 저작권/음원/스팸 리스크 필터 구현
- metadata/compliance 하네스 통과

### Phase 3. 자산 생성

- 이미지 템플릿 설계
- 배경 이미지 생성 로직 설계
- 브라우저 자동화 기반 이미지 provider 설계
- 스토리지 업로드 로직 설계
- browser/download/asset 하네스 통과

### Phase 4. 퍼블리셔

- Threads 퍼블리셔
- Instagram 퍼블리셔
- Website 퍼블리셔
- LinkedIn 퍼블리셔
- LINE 퍼블리셔
- channel publish contract 하네스 통과

### Phase 5. 운영 자동화

- 예약 발행
- 재시도
- 로그 수집
- Discord Bot 승인 대기
- 수정 요청 재생성
- A/B 테스트 로그 축적
- orchestrator end-to-end 하네스 통과

---

## 15. 추천 실행 흐름

초기 실행 흐름은 아래와 같이 설계한다.

1. 매일 정해진 시간에 소스 탐색
2. 수집한 소스에서 구조적 신호 추출
3. 발행 가능한 브리프 후보 N개 생성
4. 점수화 후 상위 후보 선택
5. 포맷 라우터가 플랫폼별 형태 선택
6. 체류 시간 엔진이 후킹/루프/CTA를 보정
7. 카피와 자산 생성
8. 퍼블릭 URL 업로드
9. 채널별 퍼블리셔 실행
10. 결과 저장
11. 성과 데이터 수집 후 다음 점수 계산에 반영

하네스 기준 실행 흐름은 아래와 같이 별도로 가진다.

1. fixture 입력 로드
2. stub runner 실행
3. expected output 비교
4. state transition 검증
5. failure injection 실행
6. acceptance gate 통과 여부 기록

---

## 16. 업로드 전 점검 규칙

### 16.1 숏폼 공통 체크

- 첫 1~2초에 결과, 문제, 반전 중 하나가 시각적으로 보이는가
- 제목, 커버, 첫 장면이 실제 내용과 일치하는가
- 주 CTA가 1개뿐인가
- 그 행동을 해야 하는 이유가 1문장으로 설명되는가
- 상업/협찬/브랜디드 콘텐츠 표기가 필요한가
- 음원, 영상, 이미지의 권리 범위가 확인되었는가
- 브라우저 자동화 생성 자산이면 세션/다운로드/출처 기록이 남았는가

### 16.2 블로그 공통 체크

- 제목이 검색 의도와 정확히 일치하는가
- 첫 문단이 문제 해결 가능성을 바로 보여주는가
- 소제목, 표, 리스트, 요약, FAQ, 내부 링크가 있는가
- 동일 주제 연재 구조 안에 들어가는가
- 스팸성 자동생성물처럼 보일 위험이 없는가

---

## 17. 결론

이 시스템의 핵심은 `콘텐츠를 자동으로 많이 만드는 것`이 아니다.

핵심은 다음 세 가지다.

- 어떤 입력이 들어와도 표준 콘텐츠 객체로 정리한다.
- 그 객체를 인기 있는 플랫폼 구조에 맞게 렌더링한다.
- 업로드는 완전히 결정적이고 추적 가능하게 만든다.

즉, 앞으로의 설계 기준은 다음 한 줄로 정리된다.

`탐색 기반 아이디어 생성 + 포맷 기반 구조화 + 채널별 결정적 퍼블리싱`

---

## 18. 착수 직전 결정 항목

아래 항목은 지금 바로 구현하지 않고, 각 단계 착수 직전에 확정한다.

### 18.0 Harness 준비 공통 항목

- fixture 세트 확정
- golden output 포맷 확정
- acceptance 기준 확정
- failure injection 항목 확정
- 채널별 contract test 목록 확정

### 18.1 Notion 세팅 직전

- [NOTION_SCHEMA.md](c:/Users/dkskr/OneDrive/111/contents/docs/NOTION_SCHEMA.md) 기준으로 실제 DB 생성
- 속성명과 relation/rollup 미세 조정
- Discord Bot 메시지와 연결할 property 확정

### 18.2 Codex Runner 구현 직전

- 입력 JSON 스키마 최종 확정
- 출력 JSON 스키마 최종 확정
- step별 timeout과 retry 규칙 고정
- 실패 로그 포맷 고정

### 18.3 Browser Worker 구현 직전

- Chrome 프로필 경로 최종 확인
- 다운로드 감시 방식 확정
- Gemini 웹 UI selector 규칙 정리
- 나노바나나 selector 규칙 정리
- 스크린샷과 provenance 저장 형식 고정

### 18.4 Discord Bot 승인 게이트 구현 직전

- bot 명령어 또는 slash command 포맷 확정
- 수정 요청 명령어 포맷 확정
- 승인 타임아웃과 재알림 규칙 확정
- revision 요청 시 variant naming 규칙 확정

### 18.5 호스팅 레이어 구현 직전

- provider 선택
- 공개 URL 정책
- 파일 경로 규칙
- 만료 정책
- asset 업로드 실패 시 retry/quarantine 규칙

---

## 19. External Reference Supplement

이 섹션은 현재 계획 문서의 외부 참고 저장소 경계를 보완한다.

핵심 원칙:

- 현재 프로젝트의 메인 백엔드는 `contents` 로컬 런타임이다.
- 외부 저장소는 메인 백엔드를 대체하지 않는다.
- 외부 저장소는 `분석 / 글 생성 / 리라이팅 / 로컬 LLM 실험`을 설계할 때 참고하는 개발 자료다.
- 상태 저장, 승인, 이미지 생성, 발행, 실패 처리의 책임은 계속 현재 런타임이 가진다.

참조 경로:

- `vendor/openclaude/`
- `docs/OPENCLAUDE_VENDOR_NOTES.md`

### 19.1 왜 OpenClaude를 넣는가

현재 런타임은 `오케스트레이션`에는 강하지만, 추론 엔진은 `Codex CLI` 단일 경로에 가깝다.

외부 참조본을 두는 이유:

- 로컬 LLM/Ollama/OpenAI-compatible provider 연결 방식을 참고하기 쉽다.
- Claude Code 계열의 `commands`, `tools`, `QueryEngine`, `provider shim` 구조를 참고할 수 있다.
- source 분석, 브리프 생성, 채널별 초안 생성 같은 반복 작업의 콘솔/워커 구조를 비교하기 좋다.

### 19.2 참고 저장소의 역할

외부 저장소는 아래 작업의 참고 자료다.

- source 패턴 분석
- brief 초안 생성
- 플랫폼별 본문/캡션/스레드 초안 생성
- retention rewrite
- metadata variant 생성 실험

반대로 아래는 외부 저장소로 대체하지 않는다.

- Notion persistence
- Discord approval gate
- BrowserAutomationImageProvider
- Publisher adapters
- orchestrator state machine
- retry / quarantine / failure logging

### 19.3 Runtime 보완 정의

기존 Runtime Model 위에 아래를 추가한다.

- `Reference Repository`
  - 위치: 로컬 별도 프로젝트 또는 `vendor/openclaude` 같은 참조본
  - 역할: 구조 분석, UX 비교, 로컬 LLM 연결 아이디어 참고
  - 실행 의무: 없음
  - 런타임 의존성: 없음

정리:

- `Codex CLI Runtime`
  - 기본 추론 엔진
- `Reference Repository`
  - 개발 참고 자산

### 19.4 통합 방식

현재 프로젝트와 참고 저장소의 관계는 `실행 연동`이 아니라 `문서/구현 참고`를 기본으로 한다.
즉, 현재 런타임은 참고 저장소를 직접 호출하지 않는다.

### 19.5 현재 우선순위

참고 저장소는 즉시 핵심 경로로 편입하지 않는다.

우선순위:

1. 기존 `Codex CLI Runtime`으로 end-to-end 경로를 먼저 안정화
2. 외부 저장소에서 필요한 구조만 발췌해 현재 프로젝트 코드로 재구현
3. 품질과 속도는 현재 프로젝트 구현 기준으로 검증
4. 런타임이 외부 저장소 없이 유지되는지 계속 확인

즉 현재 단계의 계획은 `런타임 편입`이 아니라 `참고 후 내부 구현`이다.

---

## 20. Runtime Topology Summary

전체 런타임은 아래 순서로 동작한다.

1. `Source Scout`
   - source 수집 / 수동 입력 / watchlist 입력
2. `Pattern Extractor`
   - source 구조 신호 추출
3. `Brief Generator`
   - audience / angle / format / CTA / channel fit 결정
4. `Composer`
   - 채널별 초안 생성
5. `Retention / Metadata / Compliance`
   - 후킹, 루프, 제목, 캡션, 정책 라벨 조정
6. `Discord Approval Gate`
   - 텍스트 초안 기준 승인 / 수정 요청 / 재검토
7. `Visual Director + Asset Producer`
   - 승인된 카피를 기준으로 이미지 브리프 작성, 브라우저 이미지 생성, 다운로드
8. `Notion Store`
   - source / brief / content / assets / attempts / failures 기록
9. `Publisher`
   - 채널별 업로드
10. `Failure / Retry / Quarantine`
   - 오류 처리와 재시도

현재 구현 상태 기준:

- source discovery: 초판 구현 완료
- pattern extraction: 초판 구현 완료
- Codex draft generation: 구현 완료
- Notion persistence: 실제 연동 완료
- Discord bot delivery: 실제 연동 완료
- browser image generation: 계획 및 스텁 단계
- channel publishers: contract/stub 단계

즉 지금 런타임은 `분석 -> 초안 -> 저장 -> 승인 요청`까지는 실제로 작동하고,
`이미지 생성 -> 채널 발행`은 다음 단계다.

---

## 21. Asset Ordering Rule

이미지 생성은 앞단 작업이 아니라 `승인 이후 자산화 단계`로 취급한다.

적용 원칙:

- source 탐색만으로 이미지를 만들지 않는다.
- brief만 확정된 상태에서도 이미지를 만들지 않는다.
- 채널별 텍스트 초안과 CTA가 정리된 뒤 승인 요청을 보낸다.
- 승인 또는 수정 확정 후에만 `Visual Director`와 `Asset Producer`를 실행한다.
- 수정 요청이 들어오면 기존 이미지를 재사용하지 않고, 필요 시 이미지 브리프부터 다시 계산한다.

권장 순서:

1. source 탐색
2. 패턴 분석
3. brief 생성
4. 채널별 텍스트 초안 생성
5. retention / metadata / compliance 정리
6. Discord 승인 / 수정 요청
7. 승인된 카피 기준 이미지 브리프 생성
8. 이미지 생성 및 다운로드
9. 자산 URL 준비
10. 채널 발행

이 규칙의 목적:

- 승인 전에 이미지가 낭비되는 것을 막는다.
- 수정 요청 시 이미지 재작업 범위를 명확히 한다.
- 텍스트와 비주얼의 불일치를 줄인다.

우선순위 수정:

- `Discord inbound 승인/수정 처리`
- `Brief Generator + Format Router`
- `채널 1개 실제 발행`

위 세 가지가 `BrowserAutomationImageProvider` 실구현보다 앞선다.

### 18.6 퍼블리셔 구현 직전

- Instagram API/브라우저 경로 확정
- Threads API/브라우저 경로 확정
- Website 게시 방식 확정
- LinkedIn API/브라우저 경로 확정
- LINE API/브라우저 경로 확정

## 참고 근거

- Buffer social media benchmarks and format data
- HubSpot 2026 State of Marketing
- YouTube Search & Discovery tips for Shorts and Video
- YouTube titles/thumbnails best practices and Shorts metrics docs
- Ahrefs blog formatting and content template guides
- 국내 SaaS 블로그 분석 자료
- JANDI, Channel Talk 등 국내 B2B 실무형 콘텐츠 사례
- [deep-research-report.md](c:/Users/dkskr/OneDrive/111/contents/seed/deep-research-report.md)
- Meta, 2026: AI Drives Performance
- Meta / Threads announcements on topic tags, communities, and custom feeds
- Google Search Central docs on helpful content, title links, meta descriptions, and structured data
- Naver Search Advisor docs on URL inspection, SEO signals, and structured data support

---

## 22. Instagram Watchlist Policy

Instagram is the primary discovery channel.
The runtime should maintain a dedicated watchlist for Instagram accounts with high authority, strong engagement, and reusable educational content structure.

Selection priorities:

- follower scale or repeated public ranking presence
- engagement rate or visible audience reaction
- recent activity in the last 14 to 30 days
- strong relevance to branding, marketing, content systems, social media, growth, or business education
- high reusability for carousel, caption, blog, Threads, LinkedIn, and LINE repurposing

Collection policy:

- use the Lilys AI extension as the primary extraction path for Instagram reels
- collect caption text first when Lilys is unavailable or not applicable
- collect first-card or cover image URL as reference
- use OCR on the first card when needed as a fallback
- do not treat original media as reusable output assets
- do not bulk-download all carousel media by default

Tiering:

- `tier_1`: scan every run
- `tier_2`: scan on slower rotation
- `search_pool`: promote only after repeated quality checks

Seed configuration:

- `config/watchlists/instagram_watchers.seed.json`
- `schemas/watcher_profile.schema.json`
- `docs/INSTAGRAM_WATCHLIST_POLICY.md`

Instagram remains the main discovery channel, but it should still be supported by:

- YouTube transcript-first collection
- website and RSS collection
- keyword search pool discovery

---

## 23. Global Source, Korean Output Policy

Source collection is global by default.
The runtime may collect source material from non-Korean creators, brands, channels, and websites when they provide stronger structural signals than local sources.

Collection policy:

- source language may be `ko`, `en`, or other languages
- watchlists may include global creators and brands
- scoring should prioritize relevance and structure quality over country
- YouTube should remain transcript-first, regardless of source language

Output policy:

- every final user-facing artifact must be written in Korean
- brief fields intended for content planning should be normalized in Korean
- draft outputs for website, Instagram, Threads, LinkedIn, and LINE should be written in Korean
- source language is metadata, not the output language

Translation policy:

- do not literally translate the source
- extract the structure, angle, and signal from the source
- rewrite the final content in natural Korean for the target channel

---

## 24. Instagram Reel Understanding Pipeline

Instagram is a primary discovery channel and many high-value business creators are reel-first.
For those accounts, caption-only extraction is not sufficient.
The preferred extraction path uses the locally installed Lilys AI Chrome extension on the user's real Chrome profile.

Required reel extraction flow:

1. collect reel URL, caption, post metadata
2. open the reel in the user's real Chrome `Default` profile
3. trigger the Lilys AI extension from the toolbar
4. wait until note generation is complete
5. capture the generated note URL, digest identifier, or exportable note body
6. persist the raw note and metadata locally
7. normalize the note into `merged_text`
8. store the normalized text as the analysis input for pattern extraction

Fallback extraction flow:

1. if Lilys fails or returns no usable note, obtain a direct media file
2. capture cover image and representative frames
3. run OCR on cover text and sampled frames
4. extract audio and run speech-to-text
5. merge `caption + cover_text + ocr_text + speech_transcript`

Policy:

- reel video is not watched manually as a publish asset source
- Lilys note extraction is the primary path for Instagram reels
- OCR and STT are fallback paths only
- reel content is converted into text for analysis
- the final content should still be rewritten in Korean
- caption-only fallback is allowed only as a last resort

Storage policy:

- save the raw Lilys response under `runtime/cache/lilys/reports/{source_id}.json`
- save a readable export under `runtime/cache/lilys/raw/{source_id}.md`
- store `collection_method`, `report_status`, `report_url`, `report_storage_path`, and `normalized_text` with the source record
- register the saved report artifact in `Assets` as a source-side artifact, not as a publish asset
- keep the original reel URL linked to the source record for lineage

Output contract:

- `schemas/reel_extraction_result.schema.json`

Runtime component:

- `src/content_automation/reel_extractor.py`

Priority rule:

- Instagram reel understanding belongs to source collection and source normalization
- it is separate from post-approval image generation
- Lilys-based reel understanding should be implemented before treating reel-first creators as high-confidence primary watchers
---

## Deferred Items

### Discord Interactions fixed hosting

Status: deferred

Reason:

- Current local runtime can handle Discord interactions only while the local server and temporary tunnel are alive.
- A fixed Discord endpoint requires a public HTTPS host that stays up continuously.
- This is not a blocker for the current source collection and content-generation work, so it is intentionally postponed.

Planned target state:

- Deploy the Discord interactions server as a hosted web service
- Use a fixed HTTPS domain instead of `trycloudflare`
- Register the hosted endpoint in Discord Developer Portal once
- Keep approval / revise / reject actions event-driven without local polling dependency

Implementation notes already prepared:

- Hosted entrypoint: [scripts/run_discord_interactions_server.py](/c:/Users/dkskr/OneDrive/111/contents/scripts/run_discord_interactions_server.py)
- Render blueprint: [render.yaml](/c:/Users/dkskr/OneDrive/111/contents/render.yaml)
- Deployment notes: [docs/discord_fixed_endpoint.md](/c:/Users/dkskr/OneDrive/111/contents/docs/discord_fixed_endpoint.md)

Required later:

1. Push the repository to GitHub
2. Create a hosted web service on Render or equivalent
3. Set Discord and Notion environment variables on the host
4. Verify `GET /healthz`
5. Register `https://<real-domain>/discord/interactions` in Discord Developer Portal
