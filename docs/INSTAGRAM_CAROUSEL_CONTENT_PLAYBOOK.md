# Instagram Carousel Content Playbook

검토일: 2026-04-15  
용도: Instagram 카드뉴스/캐러셀 콘텐츠를 생성할 때 사용할 구조 규칙 문서  
적용 대상: `discover-sources` -> `extract-patterns` -> `generate-briefs` -> `compose-drafts` -> `instagram.html`

관련 내부 문서:

- [GROWTHLINE_DESIGN_SYSTEM.md](./GROWTHLINE_DESIGN_SYSTEM.md)
- [INSTAGRAM_WATCHLIST_POLICY.md](./INSTAGRAM_WATCHLIST_POLICY.md)

## 1. 목적

이 문서는 인스타그램용 카드뉴스를 만들 때:

1. 어떤 훅으로 첫 장을 열지
2. 본문을 어떤 흐름으로 전개할지
3. 어떤 유형의 캐러셀로 분기할지
4. 슬라이드별로 무엇을 담을지
5. HTML 캡처용 이미지 자산으로 만들 때 어떤 제약을 지킬지

를 고정하기 위한 플레이북이다.

핵심 원칙은 아래 5개다.

1. 첫 장에서 멈추게 한다.
2. 한 장에 한 논점만 둔다.
3. 본문은 기승전결보다 `문제 -> 해석 -> 적용 -> 행동`에 가깝게 짠다.
4. 슬라이드에는 핵심만, 맥락과 출처는 캡션으로 넘긴다.
5. Growthline 톤은 유지하되, 인스타 문법에 맞게 더 빠르고 더 선명하게 압축한다.

## 2. 조사 범위

이번 문서는 아래 6개 레퍼런스 계정/링크를 기준으로 최근 게시물 10개씩 확인하고 만들었다.

- `inspirationfarm_`
- `snack__idea`
- `ref.hopper`
- `prettylittlemarketer`
- `newneek.official`
- `becauseofmarketing`

총 검토 게시물 수: 60개

보조로 참고한 외부 자료:

- Sprout Social, Instagram carousel guide  
  https://sproutsocial.com/insights/instagram-carousel/
- Hootsuite, Instagram carousel guide  
  https://blog.hootsuite.com/instagram-carousel/
- Socialinsider, social media tips  
  https://www.socialinsider.io/blog/social-media-tips/
- Later, scroll-stopping hook templates  
  https://later.com/resources/downloadable/scroll-stopping-hook-templates
- Later, Instagram carousel scheduling guide  
  https://later.com/blog/schedule-carousel-instagram/
- Sprout Social support, Instagram grid optimization  
  https://support.sproutsocial.com/hc/en-us/articles/38270825875597-Optimizing-Your-Instagram-Grid-Planner-for-an-Optimal-Feed

## 3. 레퍼런스 계정별 패턴

### 3.1 inspirationfarm_

관찰 요약:

- 캐러셀을 `영감 수확물`처럼 브랜딩한다.
- 매주/매월 반복되는 연재형 포맷이 강하다.
- `제철영감`, `고당도 영감`, `영감스낵`처럼 시리즈 이름을 먼저 만든다.
- 단순 사례 모음이 아니라 `엄선`, `수확`, `직송` 같은 선택 기준을 계속 말한다.

가져갈 것:

- 연재형 제목 구조
- 큐레이션 기준을 먼저 말하는 방식
- 한 번에 여러 사례를 묶되, 묶는 이유를 분명히 하는 방식

버릴 것:

- 농장 세계관 자체는 계정 고유 자산이므로 복제하지 않는다.

### 3.2 snack__idea

관찰 요약:

- `올해의 광고 카피`, `광고대상 수상작`, `해외 광고·마케팅 사이트`, `패키지 사례`처럼 바로 쓰기 좋은 주제가 많다.
- 훅이 늘 거창하지 않다. 대신 `지금 저장할 이유`가 분명하다.
- 종종 `친구에게 공유하기`, `광고회사 제작팀 친구에게 공유하기` 같은 공유 맥락을 직접 깐다.
- 사례 소개 뒤에 자기 해석이나 응용 아이디어를 붙인다.

가져갈 것:

- 실무 효용이 바로 보이는 주제명
- 저장/공유 목적이 분명한 커버 카피
- 사례만 모으지 말고 `어떻게 응용할지` 한 단계 더 말하는 방식

버릴 것:

- 계정 특유의 간식/덕질 감성은 Growthline 기본 톤과는 거리감이 있다.

### 3.3 ref.hopper

관찰 요약:

- 커버 카피가 짧고 은근히 도발적이다.
- `맥도날드 마케팅 섹시하다`, `광기의 시대가 온다`, `내 알고리즘에서 벗어나자`처럼 설명보다 궁금증을 남긴다.
- 이미 업계 문맥을 아는 사람을 상대로 한 인사이더 감각이 강하다.

가져갈 것:

- 첫 장에서 설명을 다 하지 않고 궁금증을 남기는 방식
- 짧고 강한 문장으로 톤을 잡는 방식

버릴 것:

- 문맥이 너무 내부자 중심이면 도달이 줄어든다.
- Growthline에서는 `짧되 모호하지 않게` 조정해야 한다.

### 3.4 prettylittlemarketer

관찰 요약:

- 가장 참고 가치가 높다.
- `your audience doesn’t owe you anything`, `community has become a buzzword`, `carousels are so back`처럼 주장형 훅이 강하다.
- 주장 뒤에 곧바로 프레임워크나 구조를 제시한다.
- 사례, 데이터, 실무 번역이 자연스럽게 이어진다.

가져갈 것:

- 진단형 한 문장 훅
- `왜 문제인가 -> 어떻게 봐야 하나 -> 무엇을 해야 하나` 흐름
- 프레임워크를 이름 붙여 설명하는 방식

버릴 것:

- 이모지 밀도와 커뮤니티 톤은 다소 낮춘다.

### 3.5 newneek.official

관찰 요약:

- 질문형 훅이 매우 강하다.
- `야근했는데 왜 월급은 그대로지?`, `반반차 사용 자유로운가요?`, `발전소가 터지면 무슨 일이 일어나는지 아나요?`처럼 독자 체감 질문으로 연다.
- 그 다음 장부터 배경, 제도/사건 요점, 왜 중요한지, 실질 영향 순으로 푼다.

가져갈 것:

- 뉴스/이슈형 카드뉴스의 질문 시작법
- 복잡한 내용을 짧게 재구성하는 설명력
- `이게 나와 무슨 상관인지`를 빨리 연결하는 방식

버릴 것:

- 뉴스레터 매체 톤 전체를 그대로 가져오진 않는다.

### 3.6 becauseofmarketing

관찰 요약:

- 글로벌 캠페인과 브랜드 움직임을 에디토리얼하게 다룬다.
- `Cover Campaign of the Week`처럼 반복되는 큐레이션 포맷이 있다.
- 단순 소개가 아니라 왜 이 캠페인이 의미 있는지까지 붙인다.
- 사례를 나열해도 `selection lens`가 있다.

가져갈 것:

- 케이스 리뷰를 에디토리얼하게 포장하는 방식
- 여러 브랜드 사례를 한 포스트에서 묶는 방식
- `무엇이 보였는가`보다 `왜 이게 의미 있는가`를 앞세우는 방식

버릴 것:

- 영어권 미디어 톤을 직역한 딱딱함

## 4. 종합 인사이트

60개 게시물을 훑고 나면 공통점이 꽤 선명하다.

### 4.1 잘 되는 캐러셀의 첫 장은 대체로 6가지 중 하나다

1. 질문  
   예: `왜 OOO인데 성과가 안 날까?`
2. 반전 주장  
   예: `문제는 OOO가 아니라 OOO입니다`
3. 저장할 이유가 있는 리스트  
   예: `이번 주 저장할 OOO 7`
4. 케이스 티저  
   예: `이 브랜드가 사람을 멈추게 만든 장면`
5. 지금성  
   예: `이번 주에 꼭 봐야 할 OOO`
6. 프레임워크 선언  
   예: `OOO는 이렇게 나눠서 봐야 합니다`

### 4.2 본문은 대체로 `설명`보다 `전개`가 있다

잘 되는 포스트는 그냥 정보 카드가 아니다.

- 1장: 멈춤
- 2장: 왜 지금 봐야 하는지
- 3~5장: 핵심 논리/사례/구조
- 마지막: 적용 또는 행동

즉, 정보량이 아니라 흐름이 중요하다.

### 4.3 캐러셀은 특히 `저장`과 `공유`를 노리는 포맷이다

외부 가이드에서도 공통적으로 캐러셀은 사용자가 멈추고, 넘기고, 저장하고, 공유하게 만드는 포맷으로 다뤄진다.  
우리도 좋아요 수보다 아래 지표를 더 우선해야 한다.

- 저장할 만한 구조인가
- 팀원에게 보내고 싶은가
- 실무에서 다시 열어볼 만한가

### 4.4 첫 장의 역할이 절대적이다

외부 자료와 실제 계정 패턴을 합치면 결론은 같다.

- 첫 장이 톤을 정한다.
- 첫 장이 스와이프를 만든다.
- 첫 장이 이후 슬라이드 크롭/구성 기준까지 사실상 결정한다.

따라서 훅은 슬라이드 1의 문장만 말하는 것이 아니라, 캐러셀 전체의 구조를 여는 문장이어야 한다.

## 5. 우리가 채택할 콘텐츠 유형

Growthline 인스타 캐러셀은 아래 4개 유형으로 고정한다.

### 5.1 Diagnostic Framework

언제 쓰나:

- 브랜딩/마케팅/운영 구조를 설명할 때
- 실무 관점의 진단 포스트를 만들 때

가장 가까운 레퍼런스:

- `prettylittlemarketer`

기본 흐름:

- 문제 제기
- 숨은 원인
- 프레임워크
- 적용 포인트
- CTA

### 5.2 Case Roundup

언제 쓰나:

- 레퍼런스/사례/캠페인을 여러 개 묶을 때
- 이번 주 저장용 포스트를 만들 때

가장 가까운 레퍼런스:

- `becauseofmarketing`
- `inspirationfarm_`
- `snack__idea`

기본 흐름:

- 이번 큐레이션의 기준
- 사례 3~5개
- 공통 패턴
- 실무 적용
- CTA

### 5.3 Issue Explainer

언제 쓰나:

- 정책/트렌드/뉴스/업데이트를 설명할 때
- 독자 체감도가 높은 이슈를 쉽게 풀 때

가장 가까운 레퍼런스:

- `newneek.official`

기본 흐름:

- 체감 질문
- 사건/변화 요약
- 왜 중요한가
- 누구에게 어떤 영향이 있나
- 지금 볼 포인트

### 5.4 Reference Snack

언제 쓰나:

- 짧고 강한 아이디어 모음
- 감도 있는 사례 훑어보기

가장 가까운 레퍼런스:

- `ref.hopper`
- `snack__idea`

기본 흐름:

- 짧은 훅
- 사례/레퍼런스 3~4개
- 한 줄 해석
- 저장/공유 CTA

## 6. 훅 설계 규칙

### 6.1 훅은 아래 순서로 만든다

1. 독자가 이미 느끼는 문제를 잡는다.
2. 그 문제를 뒤집거나 좁힌다.
3. 이 포스트를 넘기면 손해라는 신호를 준다.

### 6.2 기본 훅 공식

#### A. 문제 진단형

- `성과가 막혔다면, OOO부터 보세요`
- `사람들이 안 보는 이유는 OOO가 아니라 OOO입니다`
- `좋은 콘텐츠가 묻히는 건 대개 OOO 때문입니다`

가장 잘 맞는 유형:

- Diagnostic Framework

#### B. 반전 주장형

- `더 많이 올리는 게 답이 아닙니다`
- `브랜드 톤보다 먼저 고쳐야 할 게 있습니다`
- `사례를 많이 보는 사람보다, 이렇게 보는 사람이 이깁니다`

가장 잘 맞는 유형:

- Diagnostic Framework
- Case Roundup

#### C. 질문형

- `왜 열심히 올려도 반응이 없을까요?`
- `이 뉴스가 내 일과 무슨 상관일까요?`
- `이 브랜드는 왜 사람을 멈추게 했을까요?`

가장 잘 맞는 유형:

- Issue Explainer
- Case Roundup

#### D. 리스트형

- `이번 주 저장할 OOO 5`
- `요즘 마케터가 꼭 봐야 할 사례 7`
- `생각 막힐 때 꺼내볼 레퍼런스 10`

가장 잘 맞는 유형:

- Case Roundup
- Reference Snack

#### E. 프레임워크형

- `OOO는 이 3단계로 보면 정리됩니다`
- `성과 나는 계정은 이 순서가 다릅니다`
- `OOO를 grow / engage / retain으로 나눠보세요`

가장 잘 맞는 유형:

- Diagnostic Framework

#### F. 시의성형

- `지금 이 이슈를 봐야 하는 이유`
- `이번 업데이트에서 진짜 중요한 건 이 부분입니다`
- `이번 주에 놓치면 뒤늦게 따라가게 됩니다`

가장 잘 맞는 유형:

- Issue Explainer

### 6.3 훅 작성 금지 규칙

아래 같은 첫 장은 만들지 않는다.

- `마케팅 팁 5가지`
- `브랜딩이 중요합니다`
- `알고 계셨나요?`
- `요즘 트렌드 정리`
- 설명은 많은데 긴장감이 없는 문장

첫 장은 `주제`가 아니라 `갈등` 또는 `보상`이 보여야 한다.

## 7. 내용 전개 규칙

### 7.1 기본 서사

Growthline 캐러셀의 기본 서사는 아래다.

1. `기`: 멈추게 하는 갈등
2. `승`: 왜 이 문제가 생기는지 해석
3. `전`: 사례/프레임워크/증거 전개
4. `결`: 실무 적용과 다음 행동

전통적인 기승전결과 비슷하지만, 실무용 카드뉴스에서는 아래처럼 번역해서 쓴다.

- `기` = 문제 또는 반전
- `승` = 맥락
- `전` = 핵심 논리
- `결` = 행동

### 7.2 유형별 전개

#### Diagnostic Framework

1. 문제
2. 잘못 보는 방식
3. 새로운 프레임
4. 항목별 설명
5. 바로 적용할 체크포인트

#### Case Roundup

1. 이번 큐레이션의 기준
2. 사례 1
3. 사례 2
4. 사례 3
5. 공통 인사이트
6. 저장/공유 CTA

#### Issue Explainer

1. 체감 질문
2. 무슨 일이 있었나
3. 왜 벌어졌나
4. 누구에게 영향이 있나
5. 앞으로 뭘 봐야 하나

#### Reference Snack

1. 짧은 훅
2. 레퍼런스 1
3. 레퍼런스 2
4. 레퍼런스 3
5. 한 줄 정리

## 8. 슬라이드 계약

### 8.1 기본 슬라이드 수

권장 기본값:

- 진단형: 6~7장
- 큐레이션형: 7~8장
- 이슈형: 6~7장
- 스낵형: 5~6장

### 8.2 기본 7장 구조

#### Slide 1. Hook

- 역할: 멈춤
- 구성: 짧은 눈썹 문구 + 핵심 훅 1개
- 규칙: 1~2문장, 두괄식

#### Slide 2. Why now

- 역할: 왜 지금 봐야 하는지
- 구성: 문제 상황, 배경, 약속
- 규칙: 본문 전체를 예고한다

#### Slide 3. Point 1

- 역할: 첫 번째 핵심 논리
- 규칙: 한 장에 한 포인트만

#### Slide 4. Point 2

- 역할: 두 번째 핵심 논리 또는 사례

#### Slide 5. Point 3

- 역할: 세 번째 핵심 논리 또는 적용 포인트

#### Slide 6. Translation

- 역할: 그래서 실무에서 어떻게 봐야 하나
- 규칙: `우리 상황에 적용하면` 관점으로 번역

#### Slide 7. CTA

- 역할: 한 가지 행동 요청
- 규칙: CTA는 하나만 둔다

### 8.3 텍스트 밀도 규칙

슬라이드 한 장에는 아래 중 하나만 허용한다.

- 강한 헤드라인 + 짧은 설명 2줄
- 헤드라인 + 불릿 3개
- 사례 이미지/키워드 + 한 줄 해석

하지 말아야 할 것:

- 긴 문단
- 2개 이상의 메시지
- 커버와 본문의 톤 차이가 큰 경우

## 9. 캡션 계약

슬라이드에 다 못 담는 정보는 캡션으로 보낸다.

캡션은 아래 4개 중 3개 이상을 수행해야 한다.

1. 슬라이드 주장의 맥락 설명
2. 출처/브랜드/케이스 이름 제공
3. 추가 예시 또는 보충 문장
4. 댓글/공유/저장 유도

권장 구조:

1. 첫 문장: 슬라이드 핵심 재서술
2. 중간: 배경, 사례, 출처
3. 마지막: 한 가지 CTA

## 10. CTA 규칙

CTA는 포스트 목적과 맞아야 한다.

### 저장형

- `저장해두고 다음 기획 때 다시 보세요`
- `다음 회의 전에 다시 펼쳐보세요`

### 공유형

- `이 팀원에게 바로 보내세요`
- `이 주제로 막힌 동료에게 공유하세요`

### 댓글형

- `지금 가장 막히는 지점 하나만 남겨보세요`
- `여기서 제일 공감되는 장면을 댓글로 남겨보세요`

### 리드형

- `이 구조를 우리 브랜드에 맞춰 보고 싶다면 DM 주세요`

규칙:

- 한 포스트에는 CTA 1개만
- CTA는 명령보다 `행동 이유`가 같이 붙어야 한다

## 11. 디자인/HTML 반영 규칙

이 문서는 카드뉴스를 HTML로 만든 뒤 캡처해 업로드하는 흐름을 전제로 한다.

따라서 콘텐츠 작성 단계에서 아래를 지켜야 한다.

1. 모든 슬라이드는 독립 이미지로 캡처돼도 읽혀야 한다.
2. 핵심 문장은 상단 1/3 안에 배치 가능한 길이여야 한다.
3. 한 장에 담길 수 없는 정보는 다음 장으로 넘긴다.
4. 슬라이드마다 정보량이 급격히 흔들리지 않게 한다.
5. 제목이 길어질수록 본문은 더 짧아져야 한다.

Growthline Instagram HTML 기준:

- 세로 4:5 우선
- 1080 x 1350 기준
- 첫 장이 전체 톤을 정함
- 시리즈형이면 회차/카테고리 라벨을 고정
- 카드 내부 요소는 적고 강하게

## 12. 생성 단계용 실전 체크리스트

`compose-drafts` 또는 수동 생성 시 아래 순서로 만든다.

1. 이 콘텐츠는 어떤 유형인가  
   `diagnostic_framework | case_roundup | issue_explainer | reference_snack`
2. 독자가 이 포스트를 저장해야 하는 이유는 무엇인가
3. 첫 장 문장을 보고 넘겨도 손해가 느껴지는가
4. 슬라이드 2에서 `왜 지금 봐야 하는가`가 드러나는가
5. 중간 장들은 한 장에 한 논점만 있는가
6. 마지막 장의 CTA가 한 가지로 수렴하는가
7. 캡션에 슬라이드 밖 맥락과 출처가 들어갔는가

## 13. 생성 프롬프트용 출력 규격

콘텐츠 생성 단계에서는 아래 포맷으로 결과를 뽑는 것을 권장한다.

```md
format_family: diagnostic_framework | case_roundup | issue_explainer | reference_snack
content_goal: save | share | comment | lead
audience: ...
core_tension: ...
hook: ...
subhook: ...

slides:
  - slide_no: 1
    role: hook
    headline: ...
    body: ...
    visual_direction: ...
  - slide_no: 2
    role: why_now
    headline: ...
    body: ...
    visual_direction: ...
  - ...

caption:
  summary: ...
  context: ...
  CTA: ...
```

## 14. 추천 기본 템플릿

### 템플릿 A. Growthline 진단형

가장 기본값으로 쓸 템플릿.

1. `문제는 OOO가 아니라 OOO입니다`
2. 왜 다들 여기서 막히는가
3. 보이는 문제
4. 실제 원인
5. 이렇게 구조를 바꿔야 함
6. 다음 실행 체크
7. 저장 CTA

### 템플릿 B. 레퍼런스 큐레이션형

1. `이번 주 저장할 OOO 5`
2. 이번 선정 기준
3. 사례 1
4. 사례 2
5. 사례 3
6. 공통 패턴
7. 우리에게 주는 시사점
8. 공유 CTA

### 템플릿 C. 뉴스/이슈 설명형

1. `OOO, 내 일과 무슨 상관일까?`
2. 무슨 일이 있었나
3. 왜 나왔나
4. 핵심 포인트 1
5. 핵심 포인트 2
6. 실무 영향
7. 저장 CTA

## 15. 이번 조사에서 실제로 채택할 결론

이번 레퍼런스 조사를 기준으로, Growthline 인스타 콘텐츠는 아래 식으로 가는 것이 맞다.

1. 커버는 `질문형` 또는 `반전 주장형`으로 시작한다.
2. 본문은 `문제 -> 해석 -> 적용` 흐름으로 짠다.
3. 큐레이션 포스트는 반드시 `선정 기준`을 먼저 밝힌다.
4. 사례 포스트는 `사례 소개`보다 `왜 이 사례를 봐야 하는가`를 먼저 말한다.
5. 뉴스형 포스트는 `이게 나와 무슨 상관인가`를 2장 안에 끝낸다.
6. 마지막 장은 저장, 공유, 댓글, 리드 중 하나만 요청한다.

한 줄로 줄이면 이렇다.

> Growthline 인스타 캐러셀은 `강한 첫 장 + 명확한 논리 전개 + 실무 번역 + 단일 CTA` 구조로 만든다.

## 16. Appendix: 검토한 게시물

### inspirationfarm_

1. https://www.instagram.com/p/DQdHc6iE8rK/
2. https://www.instagram.com/p/DQdHUghk1-A/
3. https://www.instagram.com/p/DQdHOG3E1Wd/
4. https://www.instagram.com/p/DWyIOPFD-2h/
5. https://www.instagram.com/p/DWfWwFGD1b3/
6. https://www.instagram.com/p/DWYFPoEj2Fo/
7. https://www.instagram.com/p/DWTDeaCj-9C/
8. https://www.instagram.com/p/DWQjTXRj4UH/
9. https://www.instagram.com/p/DWN9chcD7M3/
10. https://www.instagram.com/p/DWLOWJmj_x-/

### snack__idea

1. https://www.instagram.com/p/DSFGGJrE_0N/
2. https://www.instagram.com/p/DR3jM82E9xE/
3. https://www.instagram.com/p/DRyVlKjE-eL/
4. https://www.instagram.com/p/DRtva1Wk61K/
5. https://www.instagram.com/p/DRcHHawE2Nj/
6. https://www.instagram.com/p/DRXCADKk1s4/
7. https://www.instagram.com/p/DRRlCsEExI_/
8. https://www.instagram.com/p/DRORnytk3v8/
9. https://www.instagram.com/p/DRMa124E-M3/
10. https://www.instagram.com/p/DRKTckAE0A4/

### ref.hopper

1. https://www.instagram.com/p/DNLJULyvDp1/
2. https://www.instagram.com/p/DEei7o0PlM0/
3. https://www.instagram.com/p/DLwcAwZPIuN/
4. https://www.instagram.com/p/DXBq27cmDOI/
5. https://www.instagram.com/p/DW6H53PGIwW/
6. https://www.instagram.com/p/DWyf4dxGNDI/
7. https://www.instagram.com/p/DWlqrSfGGG5/
8. https://www.instagram.com/p/DV-nJ7ljrcj/
9. https://www.instagram.com/p/DUP_-wIEhIo/
10. https://www.instagram.com/p/DT-MjwHkoue/

### prettylittlemarketer

1. https://www.instagram.com/p/DW0jPCvDd6D/
2. https://www.instagram.com/p/DWlGN3ojdvF/
3. https://www.instagram.com/p/DWf8EG3jLOL/
4. https://www.instagram.com/p/DWYWM8zDU3D/
5. https://www.instagram.com/p/DWQoOzPjadF/
6. https://www.instagram.com/p/DWBLGxzjPkd/
7. https://www.instagram.com/p/DV8BwLFjD6_/
8. https://www.instagram.com/p/DVxt-BuDU_9/
9. https://www.instagram.com/p/DVp_tH_DH8X/
10. https://www.instagram.com/p/DVfsndwDAlI/

### newneek.official

1. https://www.instagram.com/p/DXDDXSuE7r-/
2. https://www.instagram.com/p/DQfxFIcD7v5/
3. https://www.instagram.com/p/DXG0GRxjw5J/
4. https://www.instagram.com/p/DXF9-hMD0k-/
5. https://www.instagram.com/p/DXEG8GxD_lU/
6. https://www.instagram.com/p/DW7UoJtD8Dx/
7. https://www.instagram.com/p/DW59drsDz4g/
8. https://www.instagram.com/p/DW3Py5zD15I/
9. https://www.instagram.com/p/DW2R0U9D1ht/
10. https://www.instagram.com/p/DWz-Txpj4cP/

### becauseofmarketing

1. https://www.instagram.com/p/DXH-05BmEbz/
2. https://www.instagram.com/p/DXB-SkxmCBp/
3. https://www.instagram.com/p/DW7G4QbGAsS/
4. https://www.instagram.com/p/DWzKvgTGMhR/
5. https://www.instagram.com/p/DWrjPScGAZI/
6. https://www.instagram.com/p/DWlplEgmJU_/
7. https://www.instagram.com/p/DWerSVrGLGM/
8. https://www.instagram.com/p/DWXCC4AiNza/
9. https://www.instagram.com/p/DWRzSr0k-MA/
10. https://www.instagram.com/p/DWMpqAvFK5x/
