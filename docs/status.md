# 진행 상황

## 더 논의할 것

- **큰 그림에 horibot도 들어가나.** 드론(horibee)과 이 차에 SLAM을 써 볼 때 팔([horibot](https://github.com/horilab/horibot))도 같은 지도를 쓰는지 사용자에게 묻는다. 답에 따라 horibee [진행 상황](https://github.com/horilab/horibee/blob/main/docs/status.md)의 할 일 5·6·7·8도 다시 쓴다.
- **우리 보드의 칩과 조립 등급.** ESP32-S3 module은 JLCPCB에서 Standard PCBA로만 조립된다 (부품 페이지, 2026-12-22). 사용자가 고른다.
  - ESP32-S3 + Standard (추천): 예산 합 31만 ~ 43만 원으로 40만 원을 넘을 수 있다. 핀이 넉넉해 예비 길(디버그 UART, 확장 커넥터)이 다 들어가고 카메라 보드와 같은 칩이다. 주문이 한 번이라 예비 길이 중요하다.
  - ESP32-C6 + Economic: 25만 ~ 35만 원. GPIO가 23개라 예비 길을 덜어야 한다.

## 지금 단계: 레포를 만들었다 (2026-12-22)

의도는 [intent.md](intent.md)다.

첫 보드의 처음 안은 ESP32-S3 module을 직접 올리는 것이다 (Claude 안을 사용자가 받아들임, 2026-12-22. 공부가 큰 목적이고 조립을 업체에 맡기므로 MCU 둘레 회로까지 한 판에서 배운다). 시작 단계라 전체 그림(Fable)은 이 안에 묶이지 않고 처음부터 다시 본다 (사용자, 2026-12-22). 우리 보드가 두뇌(WiFi, 바퀴 명령, 센서 읽기)와 몸(battery 보호와 전원, XL430과의 half-duplex 통신, USB-C, boot/reset과 strapping pin, IMU, battery 전압, LED·버튼)을 맡는다. camera는 드론과 같은 S3Bat + Cam3660을 한 벌 더 사서 드론에서처럼 영상만 WiFi로 보내게 하고, camera 회로는 둘째 보드로 미룬다.

Fable 1단계가 물은 갈림길 셋은 Claude 추천을 사용자가 받아들였다 (2026-12-22). 매트는 넘지 않는다 ([intent](intent.md)). 차의 눈은 S3Bat + Cam3660 한 벌 더다: PC 쪽 카메라 처리를 드론과 함께 쓰고, Raspberry Pi + USB 카메라는 전원이 몇 배 든다. 배터리는 PCM(보호 회로) 내장 3S 팩과 전용 충전기다 (예: ROBOTIS LB-012 + LBC-010): 보호는 팩 안의 PCM이, 충전은 전용 충전기가 맡으므로 첫 보드에서 충전 회로를 뺀다. ROBOTIS가 XL430을 쓰는 TurtleBot3에 같은 짝을 쓴다 (Fable 1단계 조사). 3S 만충 12.6 V가 XL430 사양 12.0 V를 넘는 것은 2단계에서 따진다. 떨어질 곳은 없는 것 같아 ([intent](intent.md)) 바닥 센서는 첫 보드에 넣지 않고, 나중에 붙일 여유만 둔다.

전체 그림이 나왔다: `build/fable/overall/design.md`와 그림 넷 (git 밖. Fable이 설계하고 Claude가 셈과 사실을 다시 확인해 고쳤다. 검토는 `review-2.md`, 2026-12-22). 사용자가 위 갈림길을 정하면 정한 것을 이 레포의 문서로 옮기고 단계 0으로 간다.

주문은 맨 끝에 한 번 한다 (사용자, 2026-12-22). 그 대신 주문 전에 도구로 최대한 검증하고(할 일 3의 8단계), 처음 켤 때 보드 위에서 한 단계씩 살릴 수 있게 설계한다: 전원 줄 사이에 꽂고 빼는 점퍼(전원 → 5 V → 3.3 V → MCU), 전압을 잴 test point. 조립은 보통 2장 이상이라 예비 보드가 생긴다 (JLCPCB 조건 확인 필요). Fable 1단계는 전원 연습판을 먼저 주문하기를 권했다: 도구가 못 잡는 실수(실제 부품과 다른 footprint, 조립 방향), 실물 buck의 noise와 열, 한 판의 실수가 전부를 망치는 것 때문이다.

가진 것: 멀티미터, XL430 3핀 케이블 (사용자, 2026-12-22). XL430 horn은 있는지 기억나지 않는다 (기본 구성에 들어 있으면 있을 것, 확인 필요).

KiCad 10.0.9를 깔았다 (사용자, 2026-12-22). 다른 PC도 같은 10.0 판으로 맞춘다: KiCad는 새 판으로 저장한 파일을 옛 판에서 열지 못한다.

## 할 일

1. **레포 구조와 .gitignore (실물 없이).** 하드웨어(KiCad 프로젝트), 펌웨어, 문서, 공용 라이브러리(심볼, 풋프린트)를 나눈 구조와 KiCad에 맞는 .gitignore의 안을 보이고, 허락을 받아 만든다.
2. **차의 짜임 (실물 없이).** 뜻 → 숫자로 된 요구(속도, 크기, 한 번에 다니는 시간, 카메라) → 짜임(바퀴, 전원, 카메라, 와이파이) → 부품 차례로 정한다. 바퀴는 가진 XL430-W250(3개, [horibot hardware.md](https://github.com/horilab/horibot/blob/main/docs/hardware.md#가진-것))을 쓰는 것을 생각하고 있다.
3. **첫 보드를 단계별로 (실물 없이, 주문은 맨 끝).** 첫 보드가 맡을 일은 위 "지금 단계"대로다. 단계마다 Claude 설명 → 사용자가 KiCad에 그림 → Claude 리뷰 → 사용자가 이해하면 다음 단계로 간다 ([CLAUDE.md](../CLAUDE.md)). 단계 안 (Claude, 2026-12-22):
   0. KiCad 한 바퀴: 배터리 커넥터, 저항, LED. 회로도 → 풋프린트 → PCB 배치와 배선 → DRC → 거버까지 돌려 본다. 주문은 하지 않는다.
   1. 전원 입력 보호: fuse, 역전압 보호, 스위치.
   2. 5 V buck converter.
   3. 3.3 V LDO와 decoupling.
   4. ESP32-S3 module의 최소 회로: EN/reset, boot와 strapping pin, USB-C. 여기까지면 펌웨어를 올려 LED를 깜빡이는 보드다.
   5. XL430 half-duplex 통신과 커넥터.
   6. IMU, 배터리 전압 측정, LED와 버튼.
   7. 전체 배치와 배선: 전원 길, ground, buck 배치, antenna keep-out.
   8. 검증과 주문: ERC, JLCPCB 규칙을 넣은 DRC, footprint를 데이터시트와 하나씩 맞대 보기(JLCPCB·LCSC footprint를 그대로 쓰면 더 안전), 전원 회로 SPICE(KiCad 안의 ngspice), 3D로 커넥터 방향과 차체 맞춰 보기, BOM과 CPL, JLCPCB 조립 미리보기에서 부품 방향 확인, 마지막 리뷰 → 한 번 주문.
4. **CI (0단계와 같이).** KiBot + GitHub Actions로 단계마다 회로도 PDF, ERC/DRC 결과, 거버가 나오게 한다. 쓰는 KiBot 판이 KiCad 10을 다루는지 확인이 필요하다.
