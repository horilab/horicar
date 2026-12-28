# 진행 상황

## 더 논의할 것

- 큰 그림에 horibot도 들어가는지는 horibee [진행 상황](https://github.com/horilab/horibee/blob/main/docs/status.md)의 "더 논의할 것"에서 묻는다.

## 지금 단계: KiCad 연습을 마쳤고, 다음은 단계 0 (2026-12-28)

본 보드를 그리기 전에 작은 연습 회로로 회로도부터 gerber까지 한 바퀴를 돌고, 시뮬레이션도 해 보았다 (사용자, 2026-12-28). 프로젝트는 `hardware/practice`에 두고 주문하지 않는다 ([hardware](../hardware/README.md)).

- 회로: 나사 단자 `J1` → 저항 `R1`(1k) → LED `D1` → `J1`. 기판은 약 33 × 37 mm이고 배선은 앞면에만 있다.
- ERC와 DRC(회로도와 같은지까지) 위반 0, 안 이은 곳 0이다.
- gerber와 drill은 `hardware/practice/build/gerber`에 뽑아 거버 뷰어로 보았다. git에는 넣지 않는다.
- 시뮬레이션: `J1`을 5 V 전원으로, `D1`을 한계 20 mA인 연습용 모델(`led.lib`, datasheet 값이 아니다)로 놓았다. `R1`이 1k일 때 3.18 mA이고, 100 Ω으로 줄이면 29.3 mA가 되어 시뮬레이터가 한계를 넘었다고 알렸다. 방법과 조심할 것은 [주문 전 검증](stages.md#3-주문-전-검증)의 5에 있다.

실물을 만드는 것은 드론 [horibee](https://github.com/horilab/horibee)가 먼저다 (사용자, 2026-12-23: 드론은 부품이 다 와 있다). 드론에서 하는 카메라 영상 받기와 SLAM 방법 고르기는 이 차에도 그대로 쓴다.

설계와 레포 구조를 정했다. 본 보드의 회로도는 아직 없다. [단계](stages.md) 0부터 하나씩 그린다.

- 정한 것은 [전체 그림](design.md), [살 것과 예산](bom.md), [0001](decisions/0001-mcu-and-assembly.md)(칩과 조립), [0002](decisions/0002-battery.md)(배터리), [0003](decisions/0003-wheel-motor.md)(바퀴 모터)에 있다. 아직 아무것도 사지 않았다.
- `hardware/`를 푸시하면 자동 검사가 돈다 ([hardware](../hardware/README.md)). 같은 이미지로 PC에서 KiCad 데모를 돌려 일부러 낸 실수(지운 선, 지운 배선)를 잡는 것을 보았다. GitHub에서 우리 프로젝트로 도는 것은 단계 0에서 처음 본다.
- KiCad 10.0.9를 쓴다. 다른 PC도 10.0 판으로 맞춘다.
- XL430 horn은 있는지 확인이 필요하다 ([design 1.3](design.md#13-바퀴를-무엇에-다는가-horn이-없으면)).

## 할 일

1. **단계 0.** 사용자가 KiCad에서 `hardware/main-board` 프로젝트를 만들고, 전원 단자, 저항, LED로 회로도부터 gerber까지 한 바퀴 돈다. 연습과 다른 것은 JLCPCB 규칙, 줄 이름, 회로도 장 나누기, 자동 검사다.
2. **단계 1 ~ 7.** 단계 1에서 배터리를 잇는 길(소켓 선이냐 DC jack이냐)을 정하고, 바퀴가 멈출 때 컴퓨터 쪽 전압이 어떻게 되는지 시뮬레이션으로 본다.
3. **주문 전 재기.** 카메라 세트를 사서 재고, 펌웨어를 모터 없이 미리 돌린다 ([순서](stages.md#21-주문-전)). 모터는 보드가 온 뒤에 잰다.
4. **차체.** 배터리 칸과 플러그 자리, 밖에서 충전기를 꽂는 자리, 바퀴와 O-ring, 무게 중심을 형상으로 정한다.
