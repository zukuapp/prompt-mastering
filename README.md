# ZUKU Prompt Mastering

**첫 요청부터 결과를 고치는 다음 문장까지.** 게임을 만들거나, 자료를 확인하거나, 여러 사람의 일을 정리할 때 복사해 쓸 수 있는 한국어 예시 모음입니다.

[실습 28편](lessons.md) · [게임 요청 380개](cards/index.md) · [결과 평가법](guide.md) · [스킬 모음](https://github.com/zukuapp/zuku-agent-skills) · [ZUKU 플러그인](https://github.com/zukuapp/zuku-game-maker)

새 실습 [게임 파일을 만들고 내가 받은 버전으로 확인하기](lessons/tools/game-cli.md)에서 별을 모으는 게임을 만들고 수정해 보세요.

## 1분 안에 시작하기

아래 문단을 복사해서 쓰고, 두 대괄호를 내 상황으로 바꿔 주세요. 시작할 때는 한 가지만 고르세요.

```text
[휴대폰으로 처음 플레이하는 사람]이 [점프 한 번으로 첫 지붕에 착지]할 수 있게 해 줘.
현재 동작을 먼저 확인해 줘. 바꿀 부분 하나와 그대로 둘 부분을 정해 줘.
완성되면 성공하는 입력과 실패하는 입력을 하나씩 알려 줘.
실제로 실행하지 못한 경우에는 직접 해 볼 방법을 적어 줘. 공개나 결제는 하지 마.
```

같은 요청으로도 화면과 실행 환경에 따라 다른 결과가 나올 수 있어요. 답이 마음에 들지 않으면 실제 화면에서 본 일을 한 줄 더해 보세요. [거리가 안 맞는 점프를 수치로 고치는 예시](guide.md)를 준비했습니다.

## 무엇을 해 볼까요?

| 상황 | 바로 열기 |
| --- | --- |
| 게임을 처음부터 만들어 보고 싶어요 | [픽셀 우편 달리기](lessons/games/pixel-post-run.md) · [3D 등대 탐험](lessons/games/salt-lighthouse.md) · [달팽이 공방](lessons/games/snail-stamp-shop.md) |
| 게임 규칙에 긴장감을 넣고 싶어요 | [관측소 생존](lessons/games/frost-observatory.md) · [무음 리듬](lessons/games/silent-orbit.md) · [퍼즐과 경영](cards/genre.md) |
| 글이나 회의 메모가 너무 길어요 | [공지 다듬기](lessons/writing/edit-a-notice.md) · [회의에서 할 일 뽑기](lessons/writing/extract-meeting-actions.md) · [인용 검토](lessons/writing/check-claims-and-quotes.md) |
| 블록이나 게임 코드가 예상과 달라요 | [블록 26개](cards/block.md) · [첫 실패 찾기](lessons/engineering/game-integration-checks.md) · [상태 복구](lessons/engineering/server-state-recovery.md) |
| 에셋이나 도구를 설계하고 싶어요 | [그림 맞추기](lessons/tools/art-direction.md) · [효과음과 무음](lessons/tools/sound-and-silence.md) · [진행 메시지](lessons/tools/conversation-messages.md) · [작업 나누기](lessons/tools/agent-collaboration.md) |

## 컴퓨터에서 검색하기

문서만 쓸 때는 설치가 필요 없습니다. 검색이나 문장 조립은 Python 3.10 이상에서 하고, 명령은 압축을 푼 폴더 안에서 실행합니다. Windows에서는 `python3` 대신 `py -3`을 사용해도 됩니다.

```sh
python3 prompt.py topics
python3 prompt.py find 점프
python3 prompt.py find --topic blender
python3 prompt.py read pixel-post-run
python3 prompt.py read play-measure-jumps
python3 prompt.py make play-measure-jumps --context "벽 앞에서 착지가 끊겨요" --limit "속도 유지" --check "점프 한 번에 첫 칸에 도착"
python3 prompt.py next play-measure-jumps
```

- `find`에서 `lesson`은 단계별 실습, `card`는 짧은 요청입니다. 앞에 나온 영문 이름을 `read` 뒤에 붙여 보세요.
- `make`는 짧은 요청에 현재 상황, 제약과 확인 기준을 붙입니다. `--goal`로 원래 목표를 바꾸고 `--skill`로 따로 설치한 ZUKU 스킬 이름을 넣을 수 있습니다. `next`는 해당 분야에서 결과가 어긋났을 때 보내는 문장입니다.
- 이 명령은 글을 만들어 화면에 출력합니다. 외부로 전송하거나 모델을 실행하지 않습니다. 셸 기록에 남을 수 있는 개인정보와 비밀은 입력하지 마세요.
- 예시는 연습용입니다. 자료를 올리기 전에 사용 권한을 확인하고, 실행·외부 공유·유료 기능 여부는 사용 중인 서비스에서 직접 확인하세요.

## How to use

Open [the lessons](lessons.md) for worked examples in Korean or [the topic directory](cards/index.md) for 380 standalone requests. The optional Python tool prints text locally. No account, external package or subscription is required to browse this collection. Engine-specific examples assume a compatible environment.

[출처와 이용 범위](NOTICE) · [Apache-2.0](LICENSE) · [기여 방법](CONTRIBUTING.md) · [릴리스 기록](CHANGELOG.md)
