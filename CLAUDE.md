# CLAUDE.md

horicar: GitHub 조직 horilab의 RC카 레포. 집 안을 로봇청소기 정도 속도로 다니는 작은 차를 만들어 카메라로 SLAM을 해 보고, 같은 SLAM을 드론 horibee(`../horibee`, github.com/horilab/horibee)에도 써 본다. 이번에는 회로도와 PCB도 KiCad로 직접 설계한다. 문서는 모두 한국어로 쓴다.

이 레포는 이 레포에서 연 세션이 맡는다 (2026-12-28 사용자).

## 세션을 시작하면

1. 이 레포와 `../horibot`에서 `git pull`을 한다. PC를 바꿔 가며 작업하므로 이 PC의 파일이 옛것일 수 있다.
2. [docs/intent.md](docs/intent.md)를 읽는다. 사용자의 의도다. 설계와 검토는 먼저 이 문서와 맞는지 본다.
3. [docs/status.md](docs/status.md)를 읽고 지금 단계와 다음 할 일을 확인한다. "더 논의할 것"이 남아 있으면 그것부터 사용자와 이야기한다. 그 단계에서 그릴 것은 [docs/stages.md](docs/stages.md), 설계는 [docs/design.md](docs/design.md), KiCad 파일을 다루는 규칙은 [hardware/README.md](hardware/README.md)에 있다.
4. horibot의 [CLAUDE.md](../horibot/CLAUDE.md)를 읽는다. 이 레포도 그 "작업 방식"과 "문서 쓰는 법"을 따르고, 다른 것만 아래에 적는다.

## 이 레포만의 규칙 (사용자, 2026-12-22)

- 회로는 한 번에 다 짜지 않는다. 간단한 것부터 단계별로 키운다. 단계마다 Claude가 그 블록이 하는 일과 까닭을 설명하고, 사용자가 KiCad에 직접 그리고, Claude가 리뷰한다. 사용자가 그 단계를 이해한 뒤에 다음 단계로 간다. 다 이해한 뒤에 업체에 맡긴다. 완성된 코드를 처음부터 보면 이해도 공부도 안 되는 것과 같다 (사용자).
- 회로도와 PCB는 사용자가 KiCad로 직접 설계한다 (직접 만들면서 실력을 쌓는 것이 목표다, [intent](docs/intent.md)). Claude는 설계를 진행하는 동안 리뷰한다: 전원 설계, 디커플링, 풋프린트 선택, 배선 폭과 간격, 제조사 DRC 룰.
- 설계에 문제가 있으면 돌려 말하지 않고 바로 짚는다.
- 설계 판단(왜 이 부품인지, 왜 이 값인지)에는 짧게 이유를 붙인다. 코딩 기본은 설명하지 않는다.
- 데이터시트 수치와 제조사 스펙은 추측하지 않는다. 확인이 필요하면 확인이 필요하다고 말한다.
- 대화는 한국어로 하고 기술 용어는 영어 그대로 쓴다. horibot의 "전문 용어 없이 쉬운 말로"보다 이것이 먼저다.

## 문서 쓰는 법

horibot과 같다 ([conventions.md](../horibot/docs/conventions.md)): 결정, 근거, 사실만 쓰고, 정보는 한 곳에만 쓰고 다른 곳에서는 링크하며, 지금 유효한 것만 둔다. 공개 저장소라서 대화를 옮기거나 개인에 대한 서술을 넣지 않는다: 누가 정했는지와 뜻만 적고, 말 그대로의 기록은 git 밖에 둔다. 커밋에 그런 줄이 들어가면 훅이 막는다 (jenga의 `tools/quotes.py`, PC마다 한 번 `install --repo`로 건다). 결정 기록은 `docs/decisions/NNNN-영어-제목.md`이고 번호는 이 레포에서 0001부터 센다. 문서에서 horibot과 horibee 문서는 GitHub 주소로 링크한다 (`https://github.com/horilab/horibot/blob/main/docs/...`).
