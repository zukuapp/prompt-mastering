# 장르 설계와 시스템 기초

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 플레이어가 정한 목표에 따라 같은 도구를 다르게 쓸 수 있는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
서로 다른 목적을 가진 두 플레이어가 첫 30초에 고를 행동을 각각 써 줘. 선택이 같으면 비용이나 보상 하나만 조정해 줘.
```

## 입력을 행동 단위로 모으고 한 번씩 소비하기

```text
터치 이동과 키보드를 동시에 쓰는 탐험 게임이야. 공격을 빠르게 탭해도 한 번씩 반응하고 앱 복귀 후 저절로 걷지 않게 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-input-systems/SKILL.md) · `input-systems`

## 다음 행동을 알려 주는 게임 HUD 설계

```text
빙하 구조선의 산소가 부족할 때 귀환 방향이 보이는 HUD를 설계해 줘. 모바일 양손 조작과 키보드 정지 메뉴까지 검증해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-game-ui-ux/SKILL.md) · `game-ui-ux`

## 판정과 연출의 시간을 맞춰 조작감 다듬기

```text
광산에서 수정을 두드릴 때 입력이 늦고 파편이 두 번 나와. 피해량은 유지하면서 판정 시각과 타격 연출을 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-game-feel/SKILL.md) · `game-feel`

## 점프 궤적으로 발판 간격 정하기

```text
한 칸이 24픽셀인 플랫포머에서 높이 세 칸을 뛰게 해 줘. 발판 끝 점프, 짧은 점프, 아래에서 통과하는 다리도 같이 점검해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-platformer/SKILL.md) · `platformer`

## 퍼즐의 풀이 가능성과 되돌리기 검증

```text
네 등불 퍼즐의 최단 풀이를 판정해 줘. 한 단계만 알려 주는 힌트와 되돌리기가 같은 규칙을 쓰게 만들어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-puzzle/SKILL.md) · `puzzle`

## 카드 한 장이 해결되는 순서 고정하기

```text
배를 항구로 보내는 카드 게임에서 방금 낸 카드가 다시 뽑혀. 빈 덱 재구성과 도착 효과 순서를 고치고 취소와 연타도 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-card-game/SKILL.md) · `card-game`

## 한 판을 재현할 수 있는 로그라이크 구조

```text
등대를 오르는 로그라이크에서 상자를 다시 열어도 보상이 바뀌지 않게 해 줘. 패배 후 해금만 남기는 규칙과 같은 판 재현 절차도 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-roguelike/SKILL.md) · `roguelike`

## 퀘스트 진행과 세계의 반응을 일치시키기

```text
여행자가 먼저 주운 약초로도 산장 임무를 끝낼 수 있게 해 줘. 가방이 가득 찼거나 전달 버튼을 두 번 누를 때 보상이 꼬이지 않는지 검증해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-rpg/SKILL.md) · `rpg`

## 대사와 선택이 겹치지 않는 비주얼 노벨 진행

```text
우편선이 떠나는 장면에 두 갈래 선택지를 넣어 줘. 빠르게 넘겨도 선택이 자동 확정되지 않고 저장본에서 다른 결말을 볼 수 있게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-visual-novel/SKILL.md) · `visual-novel`

## 경로와 사격 기회를 기준으로 방어선 점검

```text
높은 다리를 지키는 디펜스 게임에서 포탑이 선두를 놓쳐. 길 막힘 방지와 첫 발 지연을 반영해 한 웨이브의 피해량을 검증해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-tower-defense/SKILL.md) · `tower-defense`

## 채집에서 제작까지 막히지 않는 생존 경로

```text
섬에서 첫 비 전에 천막을 만드는 구간을 설계해 줘. 채집 동선과 제작 시간을 계산하고 취소나 가방 부족으로 재료를 잃지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-survival-crafting/SKILL.md) · `survival-crafting`

## 조작할 공간이 먼저 보이는 추적 카메라

```text
부두를 따라 달릴 때 캐릭터가 앞을 가리고 작은 방에서 카메라가 튀어. 달리기 앞보기와 좁은 지형 경계를 조정해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-camera-systems/SKILL.md) · `camera-systems`

## 행동의 결과를 구별하는 게임 효과음 배치

```text
폭풍 관측소 게임에서 낙석 소리가 대피 신호를 덮어. 환경음과 충돌음의 우선순위를 정하고 무음으로도 신호를 알 수 있게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-audio-design/SKILL.md) · `audio-design`

## 진행 상황을 잃지 않는 저장과 복원

```text
자동 저장 중 종료해도 마지막 완전한 진행 상황이 남게 설계해 줘. 예전 장비 ID를 바꾸는 버전 변환과 손상 복구도 시험해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-save-systems/SKILL.md) · `save-systems`

## 한 가지 규칙을 익히고 응용하는 레벨 만들기

```text
물길을 건너는 세 구간을 설계해 줘. 첫 구간에서 장치를 스스로 이해하고 마지막 구간에서 두 가지 경로를 선택하도록 재도전 위치까지 잡아 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-level-design/SKILL.md) · `level-design`

## 단위와 시간 간격으로 물리 오차 좁히기

```text
공이 얇은 칸막이를 통과하고 벽을 칠 때마다 빨라져. 단위와 충돌 처리 순서를 추적해 재현 장면을 만들고 개선해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-physics-tuning/SKILL.md) · `physics-tuning`

## 검증할 수 있는 절차적 맵 생성

```text
열쇠로 수문을 여는 동굴을 자동 생성해 줘. 열쇠가 문 뒤에 갇히는 시드를 찾을 수 있게 하고 실패 시 재시도 횟수도 제한해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-procedural-gen/SKILL.md) · `procedural-gen`
