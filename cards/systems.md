# 저장·전환·데이터 처리

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 재시도나 순서 역전 뒤에 값이 중복되거나 오래된 상태로 돌아가지 않는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
예시 하나를 정상 순서, 중복, 지연 순서로 재생해 줘. 마지막에 반드시 같아야 하는 값부터 대조해 줘.
```

## 정수로 계산하는 점프와 착지

```text
정수로 움직이는 토끼 점프를 만들어 줘. 한 번 누르면 한 번만 뛰고 바닥을 뚫지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-integer-jump/SKILL.md) · `integer-jump`

## 그림 자산과 화면의 연결

```text
내가 그린 고양이와 정원 그림을 게임에 넣어 줘. 그림 파일의 투명한 부분에는 담장이 걸리지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-asset-binding/SKILL.md) · `asset-binding`

## glTF를 실제 게임에 배치하기

```text
내가 만든 glTF 등산객 두 명을 산길에 배치해 줘. 한 명이 먼저 출발해도 다른 한 명은 기다릴 수 있게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-model-loader/SKILL.md) · `model-loader`

## 그림 로딩과 장면 전환 경쟁

```text
배경이 뜨기 전에 재시작하면 인물이 두 명 생겨. 마지막 장면만 살리고 그림 하나가 실패하면 그것만 다시 불러오게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-sprite-lifecycle/SKILL.md) · `sprite-lifecycle`

## 저장 형식 변경과 복구

```text
가방 시스템을 추가한 새 버전에서 옛 저장 기록도 열리게 해 줘. 이미 쓴 열쇠가 돌아오거나 체력이 자동으로 차면 안 돼.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-save-revisions/SKILL.md) · `save-revisions`

## 자동 저장과 이어 하기 순서

```text
자동 저장 도중에 아이템을 줍고 방을 나가면 가끔 아이템이 사라져. 최신 진행이 확인된 뒤에만 저장 완료를 띄워 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-save-order/SKILL.md) · `save-order`

## 저속 기기와 탭 복귀의 시뮬레이션

```text
빠른 화면에서는 배가 더 빨리 움직여. 실제 속도는 같게 맞추고 탭을 떠났다가 돌아오면 그 자리에서 다시 시작하게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-fixed-tick/SKILL.md) · `fixed-tick`

## 시드와 재현 가능한 난수 분리

```text
친구와 같은 출발 번호로 던전을 즐기고 싶어. 내 화면에서 불꽃 효과를 꺼도 방과 보물 배치가 서로 같게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-seed-streams/SKILL.md) · `seed-streams`

## 재시작 시 남는 입력과 타이머 정리

```text
다시 하기를 누를수록 새가 여러 마리씩 생겨. 이전 판의 등장 예약과 입력을 정리하고 새 판에서는 한 마리만 나오게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-scene-ownership/SKILL.md) · `scene-ownership`

## 한 수 전체를 돌리는 실행 취소

```text
블록이 세 번 연속 터져도 한 수 무르기로 점수와 다음 조각이 전부 돌아오게 해 줘. 중간에 취소해도 남은 효과가 없어야 해.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-grid-undo/SKILL.md) · `grid-undo`

## 사용자 수정분을 보존하는 오류 추적

```text
왼쪽을 누르면 고양이 그림만 오른쪽으로 튀어. 어디서 방향이 뒤집히는지 찾아서 내 배경과 조작 설정을 보존하며 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-sparse-debug/SKILL.md) · `sparse-debug`

## 화면 배율과 포인터 좌표 통일

```text
모바일에서 화면을 돌리면 보물 상자 옆을 눌러야 열려. 확대 여백과 카메라 이동을 감안해 상자와 메뉴를 정확히 누르게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-canvas-coordinates/SKILL.md) · `canvas-coordinates`

## 다수 오브젝트의 충돌 후보 줄이기

```text
탄환이 많아지면 느려지는 슈팅 게임이야. 화면을 격자로 나누되 큰 적이나 한 번에 멀리 가는 탄환도 빠뜨리지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-spatial-grid/SKILL.md) · `spatial-grid`

## 재사용 탄환의 상태 초기화

```text
적이 쓰던 탄환을 재사용하면 내 탄환이 갑자기 사라져. 새로 쏠 때 팀과 수명, 맞은 적 목록까지 초기화해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-entity-pool/SKILL.md) · `entity-pool`
