# 조작·전투·성장

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 짧게 누른 입력과 유지한 입력이 프레임 속도에 따라 달라지지 않는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
빠르게 두 번 누르기와 길게 한 번 누르기를 비교하고 동작이 취소되거나 중복되는 첫 시점을 기록해 줘.
```

## 점프의 가장자리 유예와 착지 예약

```text
작은 발판 사이를 뛰는 게임에서 가장자리를 떠난 직후와 착지 직전의 점프 입력을 짧게 받아 줘. 이중 점프는 생기지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-jump-window/SKILL.md) · `jump-window`

## 얇은 발판의 통과와 내려가기

```text
나무 위 발판을 아래에서 통과해 밟고 아래 키와 점프를 동시에 누르면 한 층만 내려가도록 만들어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-drop-through/SKILL.md) · `drop-through`

## 움직이는 발판의 상대 이동

```text
왕복하는 나룻배 발판 위에서 가만히 서 있어도 떨어지지 않게 해 줘. 배에서 뛰면 떠날 때의 속도만 절반 물려받게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-moving-platform/SKILL.md) · `moving-platform`

## 고속 대시의 벽 충돌과 관통

```text
검객이 빠르게 돌진하는 기술을 고쳐 줘. 벽에 막히기 전까지의 적만 한 번씩 맞고 벽 건너편에는 피해가 없어야 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-dash-sweep/SKILL.md) · `dash-sweep`

## 패링의 예고와 반격 창

```text
방패 연습장을 만들어 줘. 적의 예고를 보고 직전에 누르면 반격하고 미리 들고 있으면 피해만 줄게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-parry-window/SKILL.md) · `parry-window`

## 연속기의 입력 예약과 취소

```text
두 번 베는 연속기를 넣어 줘. 첫 베기가 맞았을 때 빠르게 누른 다음 입력 하나만 이어지고 빗나가면 자세를 끝까지 회복하게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-combo-cancel/SKILL.md) · `combo-cancel`

## 보스 장판의 예고와 실제 피해

```text
거대한 발자국이 떨어지는 보스전을 만들어 줘. 바닥에 찍힌 위치가 끝까지 고정되고 원 한가운데서도 피할 시간이 있어야 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-windup-zones/SKILL.md) · `windup-zones`

## 조준 보정의 표적 유지

```text
두 연습 표적이 서로 교차하는 조준 연습을 만들어 줘. 손이 조금 흔들려도 표적이 바뀌지 않고 가림막 뒤에 숨으면 보정을 풀어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-aim-assist-lock/SKILL.md) · `aim-assist-lock`

## 적대치와 도발 뒤 표적 전환

```text
작은 파티 전투에서 전사가 잠시 적을 붙잡는 도발을 만들어 줘. 끝난 뒤에는 실제로 가장 큰 위협을 준 대상을 다시 쫓게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-aggro-handoff/SKILL.md) · `aggro-handoff`

## 장비 교체와 중복 버프 계산

```text
장비와 임시 강화를 각각 켜고 끄는 능력치 화면을 만들어 줘. 같은 공격력의 두 반지 중 하나만 벗어도 계산이 맞아야 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-stat-sources/SKILL.md) · `stat-sources`

## 경험치 이월과 다중 레벨 업

```text
큰 임무 보상으로 여러 레벨이 올라가는 상황을 고쳐 줘. 경험치를 다음 단계에 이월하고 보상 선택을 오른 횟수만큼 순서대로 열어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-xp-overflow/SKILL.md) · `xp-overflow`

## 턴 순서와 속도 변화

```text
행동 속도가 다른 세 캐릭터의 다음 차례를 보여 줘. 속도 강화가 사라지면 남은 준비량을 기준으로 순서가 바로 바뀌게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-turn-queue/SKILL.md) · `turn-queue`

## 제작 재료와 가방 용량 정산

```text
대장간의 제작 기능을 고쳐 줘. 마지막 재료를 써서 생기는 빈칸까지 계산하고 부산물을 넣을 자리가 없을 때는 재료를 돌려줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-craft-transaction/SKILL.md) · `craft-transaction`

## 두 손가락 이동과 공격 분리

```text
왼손으로 움직이며 오른손으로 공격할 수 있는 터치 조작을 만들어 줘. 두 손가락이 화면 가운데서 교차해도 역할을 유지해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-twin-touch/SKILL.md) · `twin-touch`

## 탭과 드래그의 선택 충돌

```text
가방을 위아래로 움직이다 회복약을 쓰는 실수를 막아 줘. 잠깐 누른 경우만 사용하고 끌기는 시작점으로 돌아와도 취소로 처리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-gesture-threshold/SKILL.md) · `gesture-threshold`

## 스틱의 사각지대와 대각선 속도

```text
스틱을 놓으면 캐릭터가 멈추고 살짝 밀면 천천히 걷게 해 줘. 대각선과 직선은 같은 속력으로 맞춰 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-pad-deadzone/SKILL.md) · `pad-deadzone`

## 타격 정지와 다음 입력

```text
큰 망치가 맞을 때만 전투가 잠깐 멈추게 해 줘. 그동안 누른 다음 공격 하나는 재개 직후 이어지되 여러 적을 때려도 멈춤이 길어지지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-hit-pause/SKILL.md) · `hit-pause`

## 적 무리의 등장 거리와 전투 압력

```text
좁은 다리 방어전의 적 등장 간격을 맞춰 줘. 평균 처치 시간과 다리를 건너오는 시간을 비교하고 정비할 틈을 남겨 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-spawn-pressure/SKILL.md) · `spawn-pressure`
