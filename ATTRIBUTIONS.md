# Attributions

본 저장소는 다음 외부 오픈소스 자산을 포함한다. 모두 MIT 라이선스 하에 재배포한다.

## Concurrency

| 경로 | 출처 | 저작권 | 라이선스 |
|---|---|---|---|
| `skills/swift-concurrency/` | [AvdLee/Swift-Concurrency-Agent-Skill](https://github.com/AvdLee/Swift-Concurrency-Agent-Skill) | © 2026 Antoine van der Lee | MIT |
| `skills/swift-concurrency-pro/` | [twostraws/Swift-Concurrency-Agent-Skill](https://github.com/twostraws/Swift-Concurrency-Agent-Skill) | © 2026 Paul Hudson | MIT |

## SwiftUI / SwiftData / Testing — Paul Hudson "Pro" 시리즈

| 경로 | 출처 | 저작권 | 라이선스 |
|---|---|---|---|
| `skills/swiftui-pro/` | [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill) | © 2026 Paul Hudson | MIT |
| `skills/swiftdata-pro/` | [twostraws/SwiftData-Agent-Skill](https://github.com/twostraws/SwiftData-Agent-Skill) | © 2026 Paul Hudson | MIT |
| `skills/swift-testing-pro/` | [twostraws/Swift-Testing-Agent-Skill](https://github.com/twostraws/Swift-Testing-Agent-Skill) | © 2026 Paul Hudson | MIT |

## Swift Language / Accessibility / Security / Tool

| 경로 | 출처 | 저작권 | 라이선스 |
|---|---|---|---|
| `skills/swift-api-design-guidelines/` | [Erikote04/Swift-API-Design-Guidelines-Agent-Skill](https://github.com/Erikote04/Swift-API-Design-Guidelines-Agent-Skill) | © 2026 Erik Sebastián de Erice Jerez | MIT |
| `skills/ios-accessibility/` | [dadederk/iOS-Accessibility-Agent-Skill](https://github.com/dadederk/iOS-Accessibility-Agent-Skill) | © 2025 Daniel Devesa Derksen-Staats | MIT |
| `skills/swift-security-expert/` | [ivan-magda/swift-security-skill](https://github.com/ivan-magda/swift-security-skill) | © 2026 Ivan Magda | MIT |
| `skills/ios-simulator/` | [conorluddy/ios-simulator-skill](https://github.com/conorluddy/ios-simulator-skill) | © Conor Luddy | MIT |

## Dimillian/Skills (Thomas Ricouard, MIT)

`skills/swiftui-ui-patterns/`, `skills/swiftui-view-refactor/`, `skills/swiftui-liquid-glass/`,
`skills/app-store-changelog/`, `skills/ios-debugger-agent/` 는 모두
[Dimillian/Skills](https://github.com/Dimillian/Skills) (© 2026 Thomas Ricouard, MIT) 의 모노레포에서
필요한 폴더만 발췌해 가져왔다.

## Architecture playbook (clean-architecture 보강)

| 경로 | 출처 | 저작권 | 라이선스 |
|---|---|---|---|
| `skills/clean-architecture/PLAYBOOK.md`, `references/` | [efremidze/swift-architecture-skill](https://github.com/efremidze/swift-architecture-skill) | © 2026 Lasha Efremidze | MIT |

> 우리 자체 `skills/clean-architecture/SKILL.md` 와 병존시키며,
> efremidze 의 architecture 선택 워크플로우/참조는 보조 자료로 사용한다.

## Catalog / AGENTS.md 템플릿

| 경로 | 출처 | 비고 |
|---|---|---|
| `docs/external-swift-agent-skills.md` | [twostraws/swift-agent-skills](https://github.com/twostraws/swift-agent-skills) (© 2026 Paul Hudson, MIT) | 카탈로그 README |
| `docs/external-agents-md/SwiftAgents.md` | [twostraws/SwiftAgents](https://github.com/twostraws/SwiftAgents) (© Paul Hudson) | AGENTS.md 템플릿 — 원 저장소에 LICENSE 표기 없으나 공개 가이드 자료로 출처를 명시해 참조 용도로 보존. 재배포가 문제 되는 경우 즉시 제거한다. |

## spec-kit (Spec-Driven Development)

| 경로 | 출처 | 저작권 | 라이선스 |
|---|---|---|---|
| `skills/speckit-*/`, `spec-kit/` | [github/spec-kit](https://github.com/github/spec-kit) | © GitHub, Inc. | MIT |

> `specify init --integration claude` 로 렌더링한 산출물을 vendoring 했다.
> `skills/speckit-*` 는 원본 그대로이며, `skills/speckit-init` 와 `scripts/speckit-init.sh` 는
> 프로젝트에 `.specify/` 를 스캐폴딩하기 위해 자체 추가한 것이다.

---

원문 라이선스 전문은 각 저장소의 `LICENSE` 파일을 참조한다.
스킬 내용 (SKILL.md, references/*) 은 원본을 거의 그대로 사용하며, 내부 변경이 발생할 경우
본 파일 또는 커밋 로그에 기록한다.
***

## ingeun92/claude-code-configs

- 출처: https://github.com/ingeun92/claude-code-configs (커밋 9d2c8bc)
- 라이선스: README 에 MIT 표기 (저장소에 `LICENSE` 파일 없음)
- 가져온 것: `machine/skills/polish`, `machine/skills/worklog`, `machine/scripts/generate-worklog.py`, `machine/rules/refactor-safety.md`
- 내부 변경: rules 에 Swift·Kotlin 경로 추가, worklog 의 심볼릭 링크 쓰기 거부·마커 이스케이프·exclude 개행·동명 디렉터리 안내
