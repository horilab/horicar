# 진행 상황

## 더 논의할 것

- 큰 그림에 horibot도 들어가는지는 horibee [진행 상황](https://github.com/horilab/horibee/blob/main/docs/status.md)의 "더 논의할 것"에서 묻는다.

## 지금 단계: 단계 0을 시작하기 전 (2026-12-22)

드론 [horibee](https://github.com/horilab/horibee)를 먼저 하고 이 레포는 그다음에 잇는다 (사용자, 2026-12-23: 드론은 부품이 다 와 있다). 드론에서 하는 카메라 영상 받기와 SLAM 방법 고르기는 이 차에도 그대로 쓴다.

설계와 레포 구조를 정했다. 회로도는 아직 없다. [단계](stages.md) 0부터 하나씩 그린다.

- 정한 것은 [전체 그림](design.md), [살 것과 예산](bom.md), [0001](decisions/0001-mcu-and-assembly.md)(칩과 조립), [0002](decisions/0002-battery.md)(배터리)에 있다. 아직 아무것도 사지 않았다.
- `hardware/`를 푸시하면 자동 검사가 돈다 ([hardware](../hardware/README.md)). 같은 이미지로 PC에서 KiCad 데모를 돌려 일부러 낸 실수(지운 선, 지운 배선)를 잡는 것을 보았다. GitHub에서 우리 프로젝트로 도는 것은 단계 0에서 처음 본다.
- KiCad 10.0.9를 쓴다. 다른 PC도 10.0 판으로 맞춘다.
- XL430 horn은 있는지 확인이 필요하다 ([design 1.3](design.md#13-바퀴를-무엇에-다는가-horn이-없으면)).

## 할 일

1. **단계 0.** 사용자가 KiCad에서 `hardware/main-board` 프로젝트를 만들고, 전원 단자, 저항, LED로 회로도부터 gerber까지 한 바퀴 돈다.
2. **단계 1 ~ 7.** 단계 1에서 배터리를 잇는 길(소켓 선이냐 DC jack이냐)을 정하고, 바퀴가 멈출 때 컴퓨터 쪽 전압이 어떻게 되는지 시뮬레이션으로 본다.
3. **주문 전 재기.** 카메라 세트를 먼저 사고, 모터를 시험하기 조금 전에 OpenRB-150을 산다 ([살 것](bom.md#1-살-것)).
4. **차체.** 배터리 칸과 플러그 자리, 바퀴와 O-ring, 무게 중심을 형상으로 정한다.
