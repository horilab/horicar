# hardware

우리 보드의 KiCad 프로젝트와 부품 라이브러리다. 무엇을 왜 그리는지는 [전체 그림](../docs/design.md), 그리는 순서는 [단계](../docs/stages.md)에 있다.

| 폴더, 파일 | 내용 |
|---|---|
| `main-board/` | 우리 보드의 KiCad 프로젝트. 단계 0에서 만든다. 프로젝트는 하나이고, 단계마다 회로도 한 장(hierarchical sheet)을 더한다 |
| [lib/](lib/) | KiCad에 없어서 우리가 넣는 심볼, 풋프린트, 3D 모델 |
| [kibot.yaml](kibot.yaml) | 자동 검사 설정 |

## 규칙

- KiCad 10.0.x로만 저장한다. 새 판으로 저장하면 옛 판에서 열지 못한다.
- `lib/`의 라이브러리 경로는 `${KIPRJMOD}/../lib/`로 시작하게 적는다. 다른 PC와 GitHub Actions에서도 열린다.
- JLCPCB 부품 번호는 심볼의 `LCSC` field에 적는다 (예: `C25804`). 이 field가 없는 부품은 JLCPCB용 BOM에 나오지 않는다.
- 줄 이름은 [design 2.1](../docs/design.md#21-보드-나누기와-블록), 선 폭과 간격 같은 규칙 값은 [design 2.11](../docs/design.md#211-보드-크기-층-jlcpcb-조건)을 따른다.

## 자동 검사

`hardware/`를 고쳐 푸시하면 GitHub Actions가 검사하고 파일을 만든다 ([hardware.yml](../.github/workflows/hardware.yml)). GitHub의 Actions 탭에서 그 실행을 열면 아래쪽 Artifacts에 `main-board`가 있다.

| 결과 | 파일 |
|---|---|
| 회로도 PDF | `main-board-schematic.pdf` |
| 모든 부품 목록 (`LCSC` 번호가 빠진 것도 보인다) | `main-board-bom.html` |
| ERC와 DRC 결과 | `checks/` |
| JLCPCB에 넣는 gerber, drill, BOM, CPL | `JLCPCB/` |

- ERC나 DRC에 오류가 있으면 실행이 빨간색으로 끝난다. 파일은 그대로 나온다.
- PCB는 부품을 하나라도 놓은 뒤부터 본다.
- ERC 결과의 좌표는 100분의 1로 나온다 (KiCad 10.0.4). 부품 이름으로 찾는다.

푸시하기 전에 같은 검사를 PC에서 돌리려면 (Docker, 레포 맨 위에서):

```powershell
docker run --rm -v "${PWD}:/w" -w /w ghcr.io/inti-cmnb/kicad10_auto:1.9.1 kibot -c hardware/kibot.yaml -e hardware/main-board/main-board.kicad_sch -d build/kibot -s drc -i
```
