# Roblox

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 한 플레이어의 상태 변화가 다른 플레이어에게 잘못 반영되지 않는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
두 가상 플레이어에서 시작 값과 결과를 따로 보여 줘. 중요한 변경은 서버가 확인한 뒤 한 번만 반영하도록 해 줘.
```

## Luau 모듈에서 플레이어별 채집 가방 만들기

```text
Roblox Luau에서 채집 가방이 모든 플레이어에게 공유돼. 모듈의 설정과 개별 상태를 나누고 남은 용량만 수납하는 사례를 검증해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-roblox-luau/SKILL.md) · `roblox-luau`

## Roblox 캐릭터가 바뀔 때 장비와 상태 이어 주기

```text
Roblox에서 부활 직후 이전 캐릭터의 달리기 효과가 겹쳐. 장비 선택은 유지하면서 캐릭터별 연결과 애니메이션을 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-roblox-characters/SKILL.md) · `roblox-characters`

## 저장 실패를 새 게임으로 착각하지 않게 만들기

```text
Roblox 도감에서 저장 오류가 난 뒤 빈 기록으로 덮어쓰는 문제를 막아 줘. 읽기 실패와 신규 플레이어를 구분하고 두 세션의 발견 목록을 합쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-roblox-datastores/SKILL.md) · `roblox-datastores`

## Roblox 협동 레버를 여러 플레이어가 함께 조작하기

```text
Roblox 협동 레버가 지연 때문에 두 번 뒤집혀. RemoteEvent 요청 형식, 서버 판정, 늦게 입장한 플레이어의 상태 복원을 설계해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-roblox-networking/SKILL.md) · `roblox-networking`

## Roblox 화물 승강기의 떨림 줄이기

```text
Roblox 화물 승강기가 사람이 올라서면 흔들려. 부품 연결, 이동축, 힘과 소유권을 차례로 확인하고 시험할 하중별 조건을 써 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-roblox-physics/SKILL.md) · `roblox-physics`

## 수집 게임의 첫 강화가 실제로 시간을 줄이는지 계산하기

```text
조개 수집 시뮬레이터에서 첫 강화가 느리게 느껴져. 판매 횟수와 잔액을 1분 단위로 비교하고 가방 확장과 속도 강화 중 무엇이 유리한지 계산해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-roblox-simulator-economy/SKILL.md) · `roblox-simulator-economy`

## Roblox Studio에서 협동 퍼즐을 재현하는 작업 순서

```text
Roblox Studio에서 두 사람이 밟으면 열리는 문을 확인하고 싶어. 실제 장소를 건드리지 않고 퇴장·재입장까지 재현할 순서를 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-roblox-studio-workflow/SKILL.md) · `roblox-studio-workflow`

## Roblox 인벤토리를 터치와 패드로 조작하기

```text
Roblox 가방 UI가 휴대폰에서 마지막 줄이 잘려. 폭에 맞춰 열을 계산하고 패드 선택 복귀와 사용 실패 상태도 처리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-roblox-ui/SKILL.md) · `roblox-ui`
