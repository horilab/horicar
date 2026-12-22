# horicar

집 안을 로봇청소기 정도 속도로 다니는 작은 RC카. 카메라를 달아 SLAM을 해 보고, 같은 SLAM을 드론 [horibee](https://github.com/horilab/horibee)에도 써 본다. 이번에는 회로도와 PCB도 KiCad로 직접 설계한다. GitHub 조직 horilab의 레포다.

지금 단계와 다음 할 일은 [진행 상황](docs/status.md)에 있다.

## 문서

| 문서 | 내용 |
|---|---|
| [intent.md](docs/intent.md) | 사용자의 의도 |
| [status.md](docs/status.md) | 지금 단계, 할 일 |
| [design.md](docs/design.md) | 전체 그림: 차의 짜임, 전기 설계 |
| [stages.md](docs/stages.md) | 보드를 키우는 단계, 주문 전 재기와 검증, 처음 켜는 순서 |
| [bom.md](docs/bom.md) | 살 것과 예산 |
| [decisions/](docs/decisions/) | 결정 기록 |

## 폴더

| 폴더 | 내용 |
|---|---|
| [docs/](docs/) | 문서. `docs/design/`에는 셈과 그림을 만드는 스크립트가 있다 |
| [hardware/](hardware/) | KiCad 프로젝트와 부품 라이브러리 |
| `firmware/` | 보드에 올리는 프로그램 (시작할 때 만든다) |
| `chassis/` | 3D 프린트로 뽑는 차체 (시작할 때 만든다) |
| `pc/` | PC 프로그램: 조이패드, SLAM (시작할 때 만든다) |
| [.github/](.github/) | 푸시하면 회로 검사와 PDF를 만드는 설정 |

문서·코드·테스트·git 규칙은 horibot의 [conventions.md](https://github.com/horilab/horibot/blob/main/docs/conventions.md)를 따른다. 이 레포만의 것은 [CLAUDE.md](CLAUDE.md)에 있다.

## 라이선스

[MIT](LICENSE)
