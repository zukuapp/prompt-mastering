# 화면 표현과 렌더링

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 시점을 옮기거나 화면 크기가 바뀌어도 깊이와 가시성이 맞는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
같은 물체를 정면, 비스듬한 각도, 가장자리에서 비교해 줘. 문제를 없앤 설정과 연산 증가를 분리해서 알려 줘.
```

## 3D 물체가 문을 지나갈 수 있게 맞추기

```text
내가 만든 손수레가 헛간 문을 못 지나가. 문과 수레의 실제 폭을 재고 충돌 상자와 회전 중심까지 맞춰 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-fit-models/SKILL.md) · `render-fit-models`

## 멀리서도 알아볼 수 있는 표지물

```text
들판 저편에 보이는 풍차는 길 안내에 중요해. 멀어지면 창문은 생략하되 날개가 사라지거나 깜빡이지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-distance-detail/SKILL.md) · `render-distance-detail`

## 모퉁이에서도 주인공을 놓치지 않는 카메라

```text
탐험 게임의 주인공이 골목에서 돌면 카메라가 벽 안으로 들어가. 좁은 곳은 바로 당기고 넓어진 뒤 천천히 돌아오게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-follow-through-corners/SKILL.md) · `render-follow-through-corners`

## 빛을 받을 때 검게 갈라지는 지면 고치기

```text
높이 지도로 만든 언덕에 어두운 삼각형이 보여. 면의 순서와 노멀을 확인하고 계단 모서리는 또렷하게 남겨 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-repair-surface-normals/SKILL.md) · `render-repair-surface-normals`

## 새 금속과 녹슨 부분, 젖은 돌 표현하기

```text
항구의 난간은 구리빛이 나고 오래된 부분에는 녹청이 보이게 해 줘. 젖은 바닥은 금속처럼 보이지 않게 조정해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-weathered-surfaces/SKILL.md) · `render-weathered-surfaces`

## 셰이더를 바꾼 뒤 화면이 비었을 때

```text
만든 호수 셰이더를 입히니 화면이 까매졌어. 단색부터 좌표와 물결까지 켜 보면서 어느 단계에서 문제가 생기는지 찾아 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-debug-webgl-shaders/SKILL.md) · `render-debug-webgl-shaders`

## 열린 문 너머의 방만 더 그리기

```text
세 방이 둥글게 이어진 지하 광산이야. 문 뒤가 보일 때만 멀리 있는 방을 그리되 광차 이동은 계속되게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-draw-visible-rooms/SKILL.md) · `render-draw-visible-rooms`

## 평균 속도에 가려진 끊김 찾기

```text
휴대폰에서 꽃잎이 날릴 때마다 게임이 끊겨. 느린 순간을 재서 그림자와 꽃잎 중 어느 쪽을 줄일지 알려 줘. 캐릭터 속도는 유지해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-measure-frame-time/SKILL.md) · `render-measure-frame-time`

## 화면을 돌려도 제자리에 맞는 터치

```text
게임을 가로로 돌리면 발사 버튼 옆을 눌러야 발사돼. 검은 여백은 입력에서 빼고 회전 뒤에도 점수는 남겨 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-align-rotated-touch/SKILL.md) · `render-align-rotated-touch`

## 처음 여는 순간부터 두 번째 판까지 검수하기

```text
만든 장애물 달리기 게임을 친구에게 보여 주기 전에 두 판 플레이해 줘. 첫 판은 일부러 실패하고 키보드와 터치에서 각각 다시 시작이 되는지 결과를 적어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-render-test-second-round/SKILL.md) · `render-test-second-round`
