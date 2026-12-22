# 진행 상황

## 더 논의할 것

- **큰 그림에 horibot도 들어가나.** 드론(horibee)과 이 차에 SLAM을 써 볼 때 팔([horibot](https://github.com/horilab/horibot))도 같은 지도를 쓰는지 사용자에게 묻는다. 답에 따라 horibee [진행 상황](https://github.com/horilab/horibee/blob/main/docs/status.md)의 할 일 5·6·7·8도 다시 쓴다.
- **바퀴.** Claude 안: XL430 바퀴 둘 + 볼 caster 하나(differential drive). 제자리에서 돌고, 바퀴가 미끄러지지 않아 wheel odometry가 SLAM을 돕고, motor가 둘이라 가장 단순하다. omni wheel 셋은 odometry가 나빠지고, 자동차식 steering은 제자리에서 못 돈다.

## 지금 단계: 레포를 만들었다 (2026-12-22)

의도는 [intent.md](intent.md)다.

첫 보드의 처음 안은 ESP32-S3 module을 직접 올리는 것이다 (Claude 안을 사용자가 받아들임, 2026-12-22. 공부가 큰 목적이고 조립을 업체에 맡기므로 MCU 둘레 회로까지 한 판에서 배운다). 시작 단계라 전체 그림(Fable)은 이 안에 묶이지 않고 처음부터 다시 본다 (사용자, 2026-12-22). 우리 보드가 두뇌(WiFi, 바퀴 명령, 센서 읽기)와 몸(battery 보호와 전원, XL430과의 half-duplex 통신, USB-C, boot/reset과 strapping pin, IMU, battery 전압, LED·버튼)을 맡는다. camera는 S3Bat + Cam3660을 사서 드론에서처럼 영상만 WiFi로 보내게 하고, camera 회로는 둘째 보드로 미룬다.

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
   8. 검사(ERC/DRC, 업체 규칙), BOM과 CPL, 마지막 리뷰 → 주문.
4. **CI (0단계와 같이).** KiBot + GitHub Actions로 단계마다 회로도 PDF, ERC/DRC 결과, 거버가 나오게 한다. 쓰는 KiBot 판이 KiCad 10을 다루는지 확인이 필요하다.
