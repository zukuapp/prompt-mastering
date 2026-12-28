# 첫 게임과 제작 기본기

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 조작을 전혀 모르는 사람이 첫 선택의 즉시 결과를 알아차리는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
처음 세 번의 입력과 실패 직후의 화면을 보여 줘. 재도전 뒤 남은 상태 중 의도한 것만 설명해 줘.
```

## 첫 선택부터 다시 시작까지 한 판 완성하기

```text
짧은 우편선 게임을 만들어 줘. 매 구간에서 빠른 길과 안전한 길을 비교하게 하고, 실패한 이유가 다음 도전에 도움이 되면 좋겠어.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-game-development/SKILL.md) · `game-development`

## 캔버스 아케이드의 시간과 조작 좌표 맞추기

```text
가로 화면에서는 잘 받는 빗방울이 세로 휴대폰에서는 손가락 위치를 벗어나. 바구니 속도와 터치 위치를 같이 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-html5-canvas-arcade/SKILL.md) · `html5-canvas-arcade`

## 여러 장에 걸쳐 선택이 이어지는 비주얼 노벨 만들기

```text
기차역에서 열쇠를 돌려줄지 고민하는 짧은 소설을 세 장짜리 게임으로 바꿔 줘. 첫 선택이 두 번째 장의 행동과 마지막 장의 표정에 남게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-longform-visual-novel-rpg/SKILL.md) · `longform-visual-novel-rpg`

## 3D 게임에서 카메라와 조준점 맞추기

```text
항구를 내려다보는 3D 게임에서 부두를 누르면 캐릭터가 조금 옆으로 가. 창 크기가 바뀌어도 발끝이 클릭한 곳에 닿게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-webgl-three-2d3d/SKILL.md) · `webgl-three-2d3d`

## 픽셀 캐릭터와 행동 효과음을 한 장면에 맞추기

```text
작은 탐사 로봇이 광석을 집는 네 장짜리 동작을 그려 줘. 집게가 닫힐 때만 사각 소리가 나고 무음에서도 성공이 보여야 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-procedural-pixel-audio-assets/SKILL.md) · `procedural-pixel-audio-assets`

## 플레이로 확인하는 게임 회귀 검사

```text
열쇠를 주운 채 멈췄다 돌아오면 문이 가끔 안 열려. 내보낸 판본에서 가장 짧은 재현 순서를 찾아 수정하고 재도전도 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-game-qa-playtest/SKILL.md) · `game-qa-playtest`

## 막히지 않는 격자 레벨 설계하기

```text
미로를 편집할 때 출구가 막히면 알려 줘. 문을 여는 열쇠를 먼저 주워야 하는 길도 찾고, 지름길을 뚫으면 몇 칸 줄어드는지 보여 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-agsr-level-design/SKILL.md) · `agsr-level-design`

## 보고 들은 정보로만 움직이는 경비병 만들기

```text
창고 경비병이 벽 뒤까지 정확히 쫓아와. 발소리를 들으면 주변을 살피지만 내가 조용히 숨으면 놓치게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-agsr-npc-ai/SKILL.md) · `agsr-npc-ai`

## 퀘스트 대화에서 조건과 보상을 한 번만 처리하기

```text
등대를 수리한 뒤 마을 사람과 다시 대화하면 동전을 또 받아. 옛 저장도 이어서 쓸 수 있게 한 번만 보상하도록 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-agsr-quest-dialogue/SKILL.md) · `agsr-quest-dialogue`

## 같은 전투 조건에서 난이도 변경 비교하기

```text
보스의 반격을 3에서 4로 올린 뒤 너무 어렵다는 말이 나와. 한 번 빗맞혀도 이길 수 있는지 먼저 살펴보고 대안을 비교해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-agsr-balance/SKILL.md) · `agsr-balance`

## 키보드·터치·게임패드 입력을 같은 행동으로 묶기

```text
화면을 누르면서 방향키를 써도 속도가 두 배가 되지 않게 해 줘. 두 손가락 중 점프 쪽을 떼면 이동은 계속돼야 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-agsr-input/SKILL.md) · `agsr-input`

## 기준 물체와 소리로 장면 재생 검증하기

```text
가져온 나무 상자가 바닥에 파묻히고 통과음이 두 번 나. 작은 시험 장면으로 모델 기준점과 일시정지 뒤 소리 예약을 따로 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-agsr-asset-audio-qa/SKILL.md) · `agsr-asset-audio-qa`
