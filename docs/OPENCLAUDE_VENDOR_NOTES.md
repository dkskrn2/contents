# OpenClaude Vendor Notes

이 디렉터리는 `C:\Users\dkskr\OneDrive\111\클로드 코드\openclaude`에서
현재 프로젝트가 참고하거나 포팅하기 좋은 핵심 소스만 복사한 참조본이다.

중요:
- `vendor/openclaude`는 `reference-only` 자산이다.
- 현재 프로젝트 런타임은 이 디렉터리를 import 하거나 실행 의존성으로 사용하지 않는다.
- 이 디렉터리는 구조 분석, 아이디어 비교, 로컬 LLM UX 참고 용도만 가진다.
- 공통 기준은 [EXTERNAL_REFERENCE_POLICY.md](c:/Users/dkskr/OneDrive/111/contents/docs/EXTERNAL_REFERENCE_POLICY.md)를 따른다.

위치:
- `vendor/openclaude`

복사한 기준:
- 런타임 진입 구조
- 명령/툴 레지스트리
- 모델 provider 선택 로직
- OpenAI-compatible shim
- 로컬 provider 부트스트랩/런처 스크립트

핵심 파일:
- `vendor/openclaude/README.md`
- `vendor/openclaude/package.json`
- `vendor/openclaude/src/main.tsx`
- `vendor/openclaude/src/commands.ts`
- `vendor/openclaude/src/tools.ts`
- `vendor/openclaude/src/QueryEngine.ts`
- `vendor/openclaude/src/Tool.ts`
- `vendor/openclaude/src/services/api/client.ts`
- `vendor/openclaude/src/services/api/openaiShim.ts`
- `vendor/openclaude/src/utils/model/providers.ts`
- `vendor/openclaude/src/utils/model/model.ts`
- `vendor/openclaude/scripts/provider-bootstrap.ts`
- `vendor/openclaude/scripts/provider-launch.ts`
- `vendor/openclaude/scripts/system-check.ts`

주의:
- 이것은 전체 프로젝트 복제가 아니다.
- 현재 `contents` 프로젝트에서 참고/비교/부분 포팅하기 위한 최소 참조본이다.
- 이 디렉터리만으로는 `openclaude`를 빌드하거나 실행할 수 없다.
- 현재 프로젝트는 이 디렉터리가 없어도 수집, 저장, 승인, 발행 파이프라인이 동작해야 한다.

권장 사용 방식:
- `commands.ts`, `tools.ts`를 보고 현재 런타임의 명령/툴 계층 설계를 보강
- `client.ts`, `openaiShim.ts`, `providers.ts`, `model.ts`를 보고 로컬 LLM 연결 계층 설계
- `provider-bootstrap.ts`, `provider-launch.ts`, `system-check.ts`를 보고 로컬 모델 부트스트랩 절차 설계
- 위 내용은 모두 참고용이다. 실제 반영은 `src/content_automation` 내부 코드로 재구현한다.
