# 진행 상황

## 더 논의할 것

- **큰 그림에 horibot도 들어가나.** 드론(horibee)과 이 차에 SLAM을 써 볼 때 팔([horibot](https://github.com/horilab/horibot))도 같은 지도를 쓰는지 사용자에게 묻는다. 답에 따라 horibee [진행 상황](https://github.com/horilab/horibee/blob/main/docs/status.md)의 할 일 5·6·7·8도 다시 쓴다.
- **바퀴.** Claude 안: XL430 바퀴 둘 + 볼 caster 하나(differential drive). 제자리에서 돌고, 바퀴가 미끄러지지 않아 wheel odometry가 SLAM을 돕고, motor가 둘이라 가장 단순하다. omni wheel 셋은 odometry가 나빠지고, 자동차식 steering은 제자리에서 못 돈다.

## 지금 단계: 레포를 만들었다 (2026-12-22)

의도는 [intent.md](intent.md)다.

첫 보드는 ESP32-S3 module을 직접 올리는 안으로 한다 (사용자, 2026-12-22. 공부가 큰 목적이고 조립을 업체에 맡기므로 MCU 둘레 회로까지 한 판에서 배운다). 우리 보드가 두뇌(WiFi, 바퀴 명령, 센서 읽기)와 몸(battery 보호와 전원, XL430과의 half-duplex 통신, USB-C, boot/reset과 strapping pin, IMU, battery 전압, LED·버튼)을 맡는다. camera는 S3Bat + Cam3660을 사서 드론에서처럼 영상만 WiFi로 보내게 하고, camera 회로는 둘째 보드로 미룬다.

KiCad 10.0.9를 깔았다 (사용자, 2026-12-22). 다른 PC도 같은 10.0 판으로 맞춘다: KiCad는 새 판으로 저장한 파일을 옛 판에서 열지 못한다.

## 할 일

1. **레포 구조와 .gitignore (실물 없이).** 하드웨어(KiCad 프로젝트), 펌웨어, 문서, 공용 라이브러리(심볼, 풋프린트)를 나눈 구조와 KiCad에 맞는 .gitignore의 안을 보이고, 허락을 받아 만든다.
2. **차의 짜임과 첫 보드 (실물 없이).** 뜻 → 숫자로 된 요구(속도, 크기, 한 번에 다니는 시간, 카메라) → 짜임(바퀴, 두뇌, 전원, 카메라, 와이파이) → 부품 차례로 정한다. 첫 보드가 맡을 일은 위 "지금 단계"대로이고, 부품과 제조(업체, 층수)는 이 짜임에서 정한다. 바퀴는 가진 XL430-W250(3개, [horibot hardware.md](https://github.com/horilab/horibot/blob/main/docs/hardware.md#가진-것))을 쓰는 것을 생각하고 있다.
3. **CI (첫 KiCad 프로젝트가 생긴 뒤).** KiBot + GitHub Actions로 커밋마다 거버, BOM, 회로도 PDF, ERC/DRC 결과를 낸다. 쓰는 KiBot 판이 KiCad 10을 다루는지 확인이 필요하다.
