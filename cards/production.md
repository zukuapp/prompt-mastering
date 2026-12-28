# 인공지능·프로토타입·출시

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 가장 불확실한 가정을 적은 작업으로 확인하는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
반나절 만에 포기 여부를 결정할 수 있는 실험으로 줄여 줘. 예상과 측정, 중단 조건을 구분해 줘.
```

## 점수로 고른 목표를 행동 트리로 끝까지 실행하기

```text
구조대 NPC가 창고와 부상자 사이에서 계속 왕복해. 후보 필터와 유틸리티 점수, 행동 트리의 예약 해제를 설계하고 점수 차가 작을 때 바뀌지 않도록 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-ai-behavior-trees-utility-ai/SKILL.md) · `ai-behavior-trees-utility-ai`

## NPC가 좁은 길에서 멈추는 원인 추적하기

```text
동료 NPC 두 명이 좁은 문에서 멈춰. 감지부터 실제 이동까지 문제 구간을 나누고 교행과 문이 다시 열렸을 때의 복구를 설계해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-game-ai/SKILL.md) · `game-ai`

## 게임 화면에서 읽히는 채집물 스프라이트 세트 만들기

```text
32픽셀 숲 게임용 채집물 세 가지를 독창적인 실루엣으로 기획해 줘. 네 프레임의 접지점과 아틀라스 배치, 플레이 화면에서 확인할 항목까지 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-create-game-assets/SKILL.md) · `create-game-assets`

## 분기 대화에서 선택과 보상 기록 맞추기

```text
분실물 보관소 대화에서 저장 후 돌아오면 보상이 두 번 나와. 사건 ID와 분기 조건을 정리하고 표가 없는 경우와 이미 받은 경우까지 검증해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-dialogue-systems/SKILL.md) · `dialogue-systems`

## 게임 성능을 평균 프레임 수 너머에서 읽기

```text
나무가 많은 구역에서만 게임이 끊겨. 같은 경로로 CPU와 GPU 원인을 나누고 60프레임 목표에 맞춰 전후 비교할 지표를 정해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-performance-optimization/SKILL.md) · `performance-optimization`

## 화면 크기에 맞춰 두께가 일정한 원형 표시 만들기

```text
게임 셰이더의 원형 표시가 와이드 화면에서 타원이 돼. UV에서 실제 픽셀 거리로 바꾸는 수식과 마스크 검증 순서를 알려 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-shader-programming/SKILL.md) · `shader-programming`

## 1인칭 표적 게임의 조준선과 발사 판정 맞추기

```text
1인칭 빛 표적 게임에서 조준점은 표적 위에 있는데 난간 뒤에서도 점수가 올라. 카메라와 발사기 기준 충돌을 나눠 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-fps-shooter/SKILL.md) · `fps-shooter`

## 한 판을 재현할 수 있는 게임 설계 문서 쓰기

```text
기름 한 병씩 옮겨 등대를 켜는 게임을 한 장짜리 구현 문서로 정리해 줘. 마지막 순간 판정과 재시작 조건까지 테스트할 수 있게 써 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-game-docs/SKILL.md) · `game-docs`

## 게임 잼에서 제출 가능한 한 판 지키기

```text
12시간 게임 잼 주제가 반대편이야. 두 사람이 끝낼 수 있는 조작 하나를 고르고 첫 실행본이 늦을 때 줄일 범위와 마감 검증을 짜 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-game-jam/SKILL.md) · `game-jam`

## 한 가지 질문에 답하는 게임 프로토타입 설계

```text
점프가 버튼을 떼는 순간 나가는 방식과 짧은 예고 뒤 나가는 방식을 비교하고 싶어. 같은 방에서 검증할 최소 프로토타입과 기록표를 설계해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-prototype-fast/SKILL.md) · `prototype-fast`

## itch.io 제출 후보를 새 폴더에서 검증하기

```text
itch.io용 브라우저 게임 ZIP을 점검해 줘. 압축 구조와 상대 경로를 확인하고 조작 안내와 공개 전 시험표를 작성해 줘. 업로드는 하지 마.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-itch-publish/SKILL.md) · `itch-publish`

## Steam 출시 후보의 설치와 업데이트를 따로 검증하기

```text
Steam용 PC 게임의 새 저장 형식이 기존 플레이어에게 안전한지 검토해 줘. 신규 설치와 업데이트 시험을 나누고 공개 전 확인 목록을 만들어 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-steam-publish/SKILL.md) · `steam-publish`

## 막힌 행동에서 출발해 게임 개발 스킬 고르기

```text
Phaser 수집 게임에서 재시작 뒤 코인 한 개가 두 번 집혀. 어떤 개발 스킬을 먼저 쓰고 어떤 관찰이 나오면 다음 스킬로 넘어갈지 정해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-router/SKILL.md) · `router`
