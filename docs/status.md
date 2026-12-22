# 진행 상황

## 더 논의할 것

- **큰 그림에 horibot도 들어가나.** 드론(horibee)과 이 차에 SLAM을 써 볼 때 팔([horibot](https://github.com/horilab/horibot))도 같은 지도를 쓰는지 사용자에게 묻는다. 답에 따라 horibee [진행 상황](https://github.com/horilab/horibee/blob/main/docs/status.md)의 할 일 5·6·7·8도 다시 쓴다.

## 지금 단계: 레포를 만들었다 (2026-12-22)

의도는 [intent.md](intent.md)다. KiCad 10.0.9를 깔았다 (사용자, 2026-12-22). 다른 PC도 같은 10.0 판으로 맞춘다: KiCad는 새 판으로 저장한 파일을 옛 판에서 열지 못한다.

## 할 일

1. **레포 구조와 .gitignore (실물 없이).** 하드웨어(KiCad 프로젝트), 펌웨어, 문서, 공용 라이브러리(심볼, 풋프린트)를 나눈 구조와 KiCad에 맞는 .gitignore의 안을 보이고, 허락을 받아 만든다.
2. **차의 짜임과 첫 보드 (실물 없이).** 뜻 → 숫자로 된 요구(속도, 크기, 한 번에 다니는 시간, 카메라) → 짜임(바퀴, 두뇌, 전원, 카메라, 와이파이) → 부품 차례로 정한다. 첫 보드(무슨 보드, 차에서 하는 일, 제조 업체·층수·SMT 조립)는 이 짜임에서 나온다. 바퀴는 가진 XL430-W250(3개, [horibot hardware.md](https://github.com/horilab/horibot/blob/main/docs/hardware.md#가진-것))을 쓰는 것을 생각하고 있다.
3. **CI (첫 KiCad 프로젝트가 생긴 뒤).** KiBot + GitHub Actions로 커밋마다 거버, BOM, 회로도 PDF, ERC/DRC 결과를 낸다. 쓰는 KiBot 판이 KiCad 10을 다루는지 확인이 필요하다.
