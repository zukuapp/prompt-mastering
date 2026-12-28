# 웹과 2D·3D 엔진

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 첫 장면 진입, 화면 변경, 비활성화 뒤 복귀가 안전한가?

결과가 아쉬울 때 이어서 보낼 요청

```text
느린 로딩, 창 크기 변경, 복귀 순서로 검사해 줘. 한 번의 입력에서 이벤트와 프레임 갱신이 몇 회 실행됐는지 알려 줘.
```

## Phaser에서 한 판과 HUD의 수명 맞추기

```text
Phaser에서 재시작할 때마다 점수가 10점씩 더 붙어. 플레이 장면과 HUD의 이벤트 연결·해제 위치를 찾고 세 번 재시작하는 검증을 만들어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-phaser-core/SKILL.md) · `phaser-core`

## Phaser Arcade Physics에서 충돌과 겹침 나누기

```text
Phaser Arcade Physics로 만든 횡스크롤 게임에서 열매가 두 번 집히고 빠른 탄환이 벽을 넘어가. 두 경우의 판정 방식과 회귀 검사를 나눠 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-phaser-arcade-physics/SKILL.md) · `phaser-arcade-physics`

## Three.js 화면 크기와 카메라 구도 고정하기

```text
Three.js 퍼즐판이 작은 휴대폰에서 잘려. 실제 컨테이너 크기와 시야각으로 보이는 범위를 계산하고 화면을 다시 열었을 때 렌더링 중복도 점검해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-threejs-scene-setup/SKILL.md) · `threejs-scene-setup`

## glTF 모델을 바꿔도 장면이 비지 않게 불러오기

```text
Three.js 캐릭터 선택에서 GLB를 빠르게 바꾸면 이전 캐릭터가 다시 보여. 마지막 선택 유지, 발 위치, 로딩 실패 시 복구까지 설계해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-threejs-gltf-loading/SKILL.md) · `threejs-gltf-loading`

## Three.js 재질을 기준 물체로 비교하기

```text
금속 열쇠가 Three.js 장면에서 검게 보여. 회색 구와 금속 구를 기준으로 색 공간, 반사 환경, 거칠기 중 어느 쪽 문제인지 판별해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-threejs-materials-lighting/SKILL.md) · `threejs-materials-lighting`

## PixiJS에서 붐비는 항구 화면 가볍게 그리기

```text
PixiJS 항구에서 물보라가 몰리면 프레임이 길어져. 표시 순서를 지키면서 아틀라스, 객체 재사용, 구역 캐시의 효과를 각각 비교해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-pixijs-rendering/SKILL.md) · `pixijs-rendering`

## Ebitengine에서 틱과 그리기 분리하기

```text
Go Ebitengine 프로젝트에서 저사양 환경만 이동 속도가 달라져. Update와 Draw를 분리하고 24틱 이동량을 고정 입력으로 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-ebitengine-game/SKILL.md) · `ebitengine-game`

## Bevy ECS에서 수확과 점수 처리를 한 번씩 실행하기

```text
Bevy 게임에서 두 캐릭터가 같은 열매를 수확하면 점수가 두 번 올라. 컴포넌트와 시스템 순서를 정리하고 중복 지급 테스트를 만들어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-bevy-ecs/SKILL.md) · `bevy-ecs`

## Defold에서 방 전환과 메시지 순서 정리하기

```text
Defold에서 출구를 연타하면 방이 두 번 바뀌고 캐릭터 입력이 사라져. 프록시 메시지와 입력 포커스 이전 순서를 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-defold-core/SKILL.md) · `defold-core`

## LÖVE에서 느린 프레임에도 점프를 한 번만 처리하기

```text
LÖVE 게임에서 창을 옮긴 뒤 캐릭터가 벽을 통과해. 고정 간격 갱신과 점프 입력 소비 구조를 제안하고 시간 상한의 영향도 알려 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-love2d-core/SKILL.md) · `love2d-core`

## pygame에서 하나의 루프로 시작과 재도전 처리하기

```text
pygame에서 천천히 움직이는 적이 멈춰 있고 재시작할수록 생성 속도가 빨라져. 좌표 누적과 이벤트 타이머의 수명을 함께 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-pygame-core/SKILL.md) · `pygame-core`
