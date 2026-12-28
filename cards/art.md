# 그림·타일·애니메이션

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 작은 크기와 역광에서도 상호작용 대상이 읽히는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
색을 제거하고 절반 크기로 줄였을 때 섞이는 실루엣을 찾아 줘. 장식은 그대로 두고 형태 하나만 바꿔 봐.
```

## 전투 화면의 실루엣과 명도

```text
사막 전투 화면을 작게 보면 적이 보상처럼 보여. 그림자만 봐도 돌진 방향과 수집할 고리를 구별하게 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-silhouette-read/SKILL.md) · `silhouette-read`

## 장면별 팔레트와 위험 신호

```text
낮에는 들판, 밤에는 푸른 안개가 보이는 게임이야. 어느 시간에도 구덩이와 보석을 모양으로 알아보게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-palette-script/SKILL.md) · `palette-script`

## 스프라이트 시트의 발 기준점

```text
여섯 칸짜리 걷기 그림을 연결해 줘. 천천히 걸어도 발이 밀리지 않고 뒤돌 때 발바닥이 땅에 붙어 있었으면 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-sheet-anchor/SKILL.md) · `sheet-anchor`

## 픽셀 아트의 카메라 떨림 방지

```text
카메라가 살짝만 움직여도 돌바닥이 갈라져 보여. 물리 이동은 그대로 두고 화면에 그리는 위치를 맞춰 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-pixel-snap/SKILL.md) · `pixel-snap`

## 아틀라스의 색 번짐과 여백

```text
과일 아이콘을 모아 둔 그림에서 회전하는 사과 끝에 초록빛이 새어 나와. 가장자리 색과 잘라 쓰는 범위를 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-atlas-bleed/SKILL.md) · `atlas-bleed`

## 지형 자동 연결과 안쪽 모서리

```text
섬 편집기에서 모래 칸을 칠하면 길이 알아서 이어지게 해 줘. 대각선으로만 닿은 두 섬은 걸어서 건널 수 없게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-tile-seams/SKILL.md) · `tile-seams`

## 시차 배경의 반복과 지평선

```text
기차 창밖으로 먼 산은 천천히, 가까운 소나무는 빨리 지나가게 해 줘. 반대 방향으로 달릴 때도 풍경이 끊기지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-looping-horizon/SKILL.md) · `looping-horizon`

## 베기 궤적과 타격 지점

```text
바람 검을 휘두르면 칼끝에 짧은 초승달이 보이게 해 줘. 허공을 벨 때는 적중 불꽃이 없어야 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-impact-arc/SKILL.md) · `impact-arc`

## 게임용 모델의 비례와 통행 폭

```text
작은 역사를 탐험하는 여행자 모델을 잡아 줘. 모자나 가방을 다듬기 전에 좁은 문과 계단부터 걸어 보게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-mesh-blockout/SKILL.md) · `mesh-blockout`

## 경첩과 바퀴의 회전축

```text
장난감 수레에 여닫는 짐칸을 달아 줘. 차체를 돌려도 뚜껑 뒤쪽이 붙어 있고 바퀴가 실제 거리만큼 돌게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-rigid-hinge/SKILL.md) · `rigid-hinge`

## 팔꿈치 변형과 관절 웨이트

```text
소매를 걷은 탐험가가 망원경을 들면 팔꿈치가 납작해져. 팔찌는 단단하게 고정하고 소매와 팔의 굽힘을 다듬어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-joint-skin/SKILL.md) · `joint-skin`

## 노멀 베이크의 모서리와 투사 거리

```text
가방 가죽 주름을 가벼운 모델에 옮겨 줘. 금속 버클의 형체가 덮개에 찍히는 문제도 함께 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-uv-bake-cage/SKILL.md) · `uv-bake-cage`

## 주광과 테두리 빛으로 인물 분리

```text
밤 기차역에 서 있는 안내원의 손짓이 잘 보이게 해 줘. 얼굴 그늘은 남기고 어깨가 검은 배경과 구분되면 좋겠어.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-key-fill-rim/SKILL.md) · `key-fill-rim`

## 셀 셰이딩의 명암 경계

```text
만화풍 우체부에게 세 단계 명암을 입혀 줘. 우체부가 천천히 돌아설 때 볼의 그림자가 덜 떨리게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-toon-bands/SKILL.md) · `toon-bands`

## 거리별 모델과 전환 경계

```text
멀리 있는 행상인의 가방 장식을 단순하게 바꿔 줘. 줌을 조금씩 움직일 때 두 모델이 번갈아 번쩍이지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-lod-hysteresis/SKILL.md) · `lod-hysteresis`

## 벽 뒤 캐릭터와 가림 복구

```text
골목의 벽에 주인공이 가려져. 동료까지 모두 빠져나온 뒤에만 각 벽이 원래 진하기로 돌아오게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-occluder-fade/SKILL.md) · `occluder-fade`
