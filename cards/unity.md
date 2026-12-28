# Unity

[다른 주제](index.md) · [실습](../lessons.md)

**결과를 보고 확인하세요.** 에디터의 값이 빌드와 다르거나 다른 인스턴스에 섞이지 않는가?

결과가 아쉬울 때 이어서 보낼 요청

```text
원본 에셋과 한 판 동안 바뀐 값을 구분하고, 풀에서 꺼낸 두 번째 개체로 같은 동작을 해 줘.
```

## Unity 오브젝트를 재사용해도 초기 상태 보장하기

```text
Unity에서 신호탄을 풀링했더니 두 번째 발사체가 중간에 사라져. 활성화 순서와 이전 대여의 만료 콜백을 확인하고 재사용 테스트를 추가해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unity-csharp-scripting/SKILL.md) · `unity-csharp-scripting`

## Unity Animator와 이동 제어기의 역할 맞추기

```text
Unity에서 달리며 짐을 집으면 발이 미끄러지고 중간에 맞았을 때 짐이 두 개가 돼. 이동 주체와 Animator 전환, 획득 판정을 정리해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unity-animation/SKILL.md) · `unity-animation`

## Unity 빌드 크기 변화의 원인 찾기

```text
같은 플랫폼의 Unity 빌드 두 개에서 용량이 증가한 원인을 찾아 줘. 배포 크기와 메모리 추정을 분리하고 품질을 유지할 수 있는 후보부터 비교해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unity-build-size/SKILL.md) · `unity-build-size`

## Unity 빌드 실패가 성공으로 기록되지 않게 하기

```text
Unity 프로젝트의 기존 웹 빌드 과정을 반복 가능하게 정리해 줘. 시작 씬이 빠지면 실패하고 이전 결과물을 성공으로 오인하지 않게 해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unity-build-pipeline/SKILL.md) · `unity-build-pipeline`

## Unity Input System에서 메뉴 입력이 플레이로 새는 문제 막기

```text
Unity Input System에서 지도를 닫는 패드 버튼이 회피까지 실행해. 액션 맵 전환과 짧은 탭 처리, 재지정 취소를 함께 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unity-input-system/SKILL.md) · `unity-input-system`

## Unity NavMesh에서 도착과 경로 실패 구별하기

```text
Unity에서 배달원이 아래층을 눌러도 위층으로 가고 닫힌 문 앞에서 배송이 완료돼. NavMesh 표본 선택과 도착 판정을 고쳐 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unity-navmesh/SKILL.md) · `unity-navmesh`

## Unity 물리에서 한 번의 접촉이 한 번의 결과를 만들게 하기

```text
Unity에서 빠른 공이 점수판을 통과하거나 이음새에서 득점이 두 번 나와. 투척 충격량과 충돌 방식, 재사용 초기화를 점검해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unity-physics/SKILL.md) · `unity-physics`

## Unity에서 공유할 설정과 한 판의 상태 나누기

```text
내 Unity 프로젝트에서 공용 호루라기 에셋을 유지하면서 각 캐릭터의 충전 횟수와 대기 시간을 분리해 줘. 저장 후 재실행 검증도 포함해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unity-scriptableobjects/SKILL.md) · `unity-scriptableobjects`

## Unity 타일맵에서 보이는 길과 걸을 수 있는 길 맞추기

```text
32픽셀 타일로 만든 Unity 동굴에서 문이 사라져도 길이 막혀. 해당 칸의 좌표, 물리 충돌, 동료 경로 갱신 순서를 점검해 줘.
```

[제작 절차와 검증 방법](https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122802/skills/zuku-unity-tilemap-2d/SKILL.md) · `unity-tilemap-2d`
