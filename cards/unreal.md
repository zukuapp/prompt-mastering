# Unreal Engine

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 편집기와 패키지에서 필요한 에셋과 이벤트의 순서가 같은가?

결과가 아쉬울 때 이어서 보낼 요청

```text
최소 재현 맵에서 생성, 입력, 종료 순서를 적고 편집기에서만 동작하는 연결을 표시해 줘.
```

## 블루프린트로 여러 발판이 제어하는 문 만들기

```text
Unreal 블루프린트로 두 발판을 모두 밟아야 열리는 창고 문을 설계해 줘. 노드 연결과 닫히는 도중 다시 밟을 때의 동작도 알려 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unreal-blueprints/SKILL.md) · `unreal-blueprints`

## Unreal 경비병이 시야를 잃었을 때의 행동 설계

```text
Unreal 경비병이 벽 너머까지 추격해. Blackboard 키와 AI Perception 이벤트를 검토하고 4초 수색 후 순찰로 복귀하게 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unreal-behavior-trees/SKILL.md) · `unreal-behavior-trees`

## Unreal C++에서 재사용 가능한 회복 장치 구성

```text
Unreal C++ 회복 장치를 여러 액터가 붙여 쓰는 컴포넌트로 바꿔 줘. 블루프린트에서 설정할 값과 중복 사용 방지 테스트를 포함해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unreal-cpp-gameplay/SKILL.md) · `unreal-cpp-gameplay`

## Enhanced Input으로 조종 상태 바꾸기

```text
Unreal에서 보행과 배 조종의 입력 컨텍스트를 분리해 줘. 패드 반힘 이동, 승하차, 메뉴 복귀 직후 입력까지 점검해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unreal-enhanced-input/SKILL.md) · `unreal-enhanced-input`

## Niagara 착지 먼지의 방향과 수명 조절

```text
절벽 착지 때만 강한 먼지가 나도록 Niagara 사용자 매개변수와 생성 수 공식을 설계해 줘. 경사면에서 방향이 틀어지는 경우도 다뤄 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unreal-niagara/SKILL.md) · `unreal-niagara`

## Unreal 패키지에서 빠진 맵 찾기

```text
Unreal 패키지에서만 두 번째 방이 열리지 않아. 맵 참조와 쿠킹 결과를 대조하고 독립 실행본에서 재현할 순서를 작성해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unreal-packaging/SKILL.md) · `unreal-packaging`
