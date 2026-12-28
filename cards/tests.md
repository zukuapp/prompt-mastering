# 플레이 검사와 문제 재현

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 관찰과 추정이 분리되고 다른 사람이 같은 실패를 재현할 수 있는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
초기 상태와 가장 짧은 입력 순서를 제시하고 기대값과 관측값을 따로 적어 줘. 실행하지 못한 항목은 비워 둬.
```

## 시작하자마자 읽히는 첫 선택

```text
항구로 가는 배 게임이야. 첫 조작은 손해 없이 배우고 이후에는 시간과 연료 중 무엇을 아낄지 선택하게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-first-choice/SKILL.md) · `first-choice`

## 도달 가능한 결말과 재도전

```text
등불 세 개를 켜는 게임에서 끝나는 순간 마지막 등불을 누르면 성공으로 처리해 줘. 성공과 실패에서 다시 하기가 되는지도 각각 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-win-loss-proof/SKILL.md) · `win-loss-proof`

## 발판 간격과 착지 여유

```text
옥상 사이를 뛰는 게임에서 가장 먼 필수 점프를 계산해 줘. 겨우 발끝만 닿지 않고 착지해서 다음 점프까지 이어지게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-jump-envelope/SKILL.md) · `jump-envelope`

## 닫힌 문과 소모 열쇠의 경로

```text
창고 열쇠를 먼저 써도 마지막 문까지 갈 수 있게 해 줘. 창고에 들른 길과 곧장 출구로 간 길을 둘 다 보여 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-gate-reachability/SKILL.md) · `gate-reachability`

## 상자 밀기의 막다른 칸

```text
상자를 구석에 밀어 넣으면 왜 막히는지 알려 줘. 한 수씩 되돌려서 목표까지 가는 방향키 순서도 실제로 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-push-deadlock/SKILL.md) · `push-deadlock`

## 무기 밸런스와 재장전 문턱

```text
훈련장의 두 무기를 비교해 줘. 체력 30과 31인 표적에서 한 발 차이와 재장전 때문에 걸리는 시간이 얼마나 달라지는지 알려 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-combat-clock/SKILL.md) · `combat-clock`

## 상점의 가격과 회복 경로

```text
분식집 게임에서 조리대 강화가 몇 그릇부터 이득인지 보여 줘. 실수로 돈을 다 써도 다시 한 그릇 팔 수 있게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-shop-break-even/SKILL.md) · `shop-break-even`

## 보상 확률과 연속 실패 상한

```text
탐험으로만 얻는 지도를 다섯 번 안에는 꼭 받게 해 줘. 중간에 게임을 껐다 켜거나 보상 내용을 다시 봐도 남은 기회가 맞아야 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-drop-guarantee/SKILL.md) · `drop-guarantee`

## 작은 화면의 조작과 진행 표시

```text
휴대폰에서 점프를 누르면 다음 발판이 손에 가려져. 작은 화면과 가로 모드에서 목표, 일시정지, 두 손 조작을 함께 확인해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-hud-small/SKILL.md) · `hud-small`

## 키보드와 일시정지 복귀

```text
키보드로 정지 메뉴 안의 설정을 열었다 닫으면 선택이 사라져. 취소 키 한 번에 한 화면씩 돌아오면서 게임 시간도 멈춰 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-menu-return/SKILL.md) · `menu-return`

## 동작 줄이기와 피격 정보

```text
화면이 흔들리면 피하기가 힘들어. 흔들림을 꺼도 위험선을 보고 피할 수 있고 맞은 방향은 화살표로 남게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-effect-access/SKILL.md) · `effect-access`

## 느린 장면의 프레임 시간 추적

```text
적이 한꺼번에 나올 때 가끔 멈춰. 같은 구간을 반복해서 불꽃을 줄인 전후의 느린 화면 수와 실제 전투 결과를 함께 비교해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-slow-frames/SKILL.md) · `slow-frames`

## 실제 플레이와 검사 결과 구분

```text
내보낸 별 수집 게임을 열어 시작, 별 한 개 획득, 성공과 실패, 다시 하기를 확인해 줘. 실제로 본 숫자와 시도하지 못한 조작을 구분해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/zuku-play-evidence/SKILL.md) · `play-evidence`
