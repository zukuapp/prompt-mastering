# Godot

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 씬을 나갔다가 돌아와도 신호 연결과 노드 수명이 맞는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
사용 중인 Godot 버전을 먼저 확인해 줘. 씬 전환 두 번 뒤 남은 연결과 해제된 노드를 적어 줘.
```

## GDScript로 상호작용 상태를 한곳에서 관리하기

```text
Godot 4에서 보급함에 가까이 가서 열기 키를 누르면 한 번만 보상이 나오게 해 줘. 저장 후 돌아왔을 때 수량도 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-gdscript/SKILL.md) · `godot-gdscript`

## CharacterBody2D에서 속도와 변위 구분하기

```text
Godot 4 횡스크롤 캐릭터가 벽에 붙고 기기마다 속도가 달라져. 가속, 점프, 바닥 판정을 이 예제와 비교해 원인을 찾아 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-2d-movement/SKILL.md) · `godot-2d-movement`

## Godot 3D 장면의 기준축과 크기 잡기

```text
Godot 3D 관측소에서 카메라를 돌리면 전진 방향이 어긋나. 모델의 정면과 카메라 축을 분리하고 문과 충돌체 크기도 맞춰 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-3d-essentials/SKILL.md) · `godot-3d-essentials`

## Godot 애니메이션 전환과 행동 종료 관리

```text
Godot에서 달리다가 우산을 펼치면 첫 장면이 반복돼. AnimationTree의 전환과 도중 피격 시 방어 취소를 함께 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-animation/SKILL.md) · `godot-animation`

## Godot 오디오 버스와 재생 노드의 수명 맞추기

```text
Godot에서 문을 열면 소리가 중간에 끊기고 비 오는 방을 다시 들어가면 비가 두 배로 들려. 재생 노드 수명과 환경 버스를 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-audio/SKILL.md) · `godot-audio`

## Godot C# 노드의 참조와 구독 수명 관리

```text
Godot C# 상점에서 패널을 다시 열 때마다 주문이 늘어나. 시그널 연결과 비동기 완료 처리를 추적하고 한 번 클릭에 한 건만 기록되게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-csharp/SKILL.md) · `godot-csharp`

## Godot 내보내기 결과에서 빠진 리소스 찾기

```text
Godot에서 내보낸 버전만 다섯 번째 방이 비어 있어. 동적 로드와 포함 목록을 비교하고 기존 프리셋을 보존한 채 별도 출력으로 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-export/SKILL.md) · `godot-export`

## Godot 헤드리스 테스트에서 실패를 확실히 전달하기

```text
문을 연 뒤 열쇠가 두 번 줄어드는 회귀를 Godot 헤드리스 검사로 잡아 줘. 정상과 의도적인 실패에서 종료 코드가 달라야 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-gdscript-headless-testing/SKILL.md) · `godot-gdscript-headless-testing`

## Godot 협동 플레이에서 명령과 확정 상태 구분하기

```text
Godot 협동 게임에서 마지막 횃불을 동시에 집을 때 두 사람 모두 획득하는 문제를 고쳐 줘. 뒤늦게 참여한 사람도 같은 보관함을 보도록 시험해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-multiplayer/SKILL.md) · `godot-multiplayer`

## Godot 씬의 소유 범위와 생성 순서 정하기

```text
Godot의 여러 방에 복사해 둔 출입문을 재사용 씬으로 정리해 줘. 목적지만 다르게 설정하고 방을 오가도 이전 문이 남지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-nodes-scenes/SKILL.md) · `godot-nodes-scenes`

## Godot 물리 레이어와 접촉 사건 점검

```text
Godot 2D에서 두 사람이 동시에 밟으면 열리고 모두 떠나면 닫히는 발판을 만들어 줘. 충돌 모양이 여러 개인 캐릭터도 한 명으로 세어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-physics/SKILL.md) · `godot-physics`

## Godot Resource에서 공유할 값 고르기

```text
Godot에서 같은 아이템 리소스를 쓰는 등불들이 연료를 공유해. 정의와 개체 상태를 분리하고 두 개를 동시에 켰을 때와 저장 복귀 후를 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-resources/SKILL.md) · `godot-resources`

## Godot 스프라이트의 색과 투명도를 보존하는 피격 효과

```text
Godot 스프라이트 피격 효과를 만들면 옆 캐릭터도 하얗게 변해. 반투명 가장자리와 노드 색을 유지하면서 맞은 대상만 잠깐 강조해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-shaders/SKILL.md) · `godot-shaders`

## Godot 시그널과 그룹으로 문과 장치 연결하기

```text
Godot 퍼즐 방에서 스위치 세 개를 켜면 열리는 금고를 구현해 줘. 중복 신호와 방 초기화, 저장 뒤 늦게 붙는 장치까지 검증해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-signals-groups/SKILL.md) · `godot-signals-groups`

## Godot 타일 좌표와 실제 이동 가능 영역 맞추기

```text
Godot 타일맵에서 카메라를 확대하면 다리가 한 칸 옆에 놓여. 음수 좌표와 레이어 이동을 포함해 배치와 충돌, 길찾기를 맞춰 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-tilemap/SKILL.md) · `godot-tilemap`

## Godot Control 메뉴의 크기와 입력 흐름 설계

```text
Godot의 정지 메뉴에서 작은 화면은 버튼이 잘리고 패드는 설정 창을 닫으면 포커스를 잃어. 컨테이너와 이동 순서를 같이 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-godot-ui-control/SKILL.md) · `godot-ui-control`
