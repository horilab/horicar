# 0001. 우리 보드의 칩은 ESP32-S3, 조립은 JLCPCB Standard PCBA

- 상태: 채택
- 날짜: 2026-12-22

## 배경

- 우리 보드에는 MCU module을 직접 올린다. 보드를 직접 설계하며 배우는 것이 목적이고 조립은 업체에 맡긴다 ([intent](../intent.md)).
- 주문은 맨 끝에 한 번 한다 ([stages](../stages.md)). 한 곳이 틀려도 돌아갈 예비 길(디버그 UART, 확장 커넥터, 점퍼)을 보드에 두어야 한다.
- JLCPCB 조립은 Economic과 Standard 두 등급이다. ESP32-S3 module은 본 것 다섯(WROOM-1의 N4, N8, N8R8, N16R8과 MINI-1-N8)이 모두 "Standard Only"다. ESP32-C6-WROOM-1-N8은 두 등급 다 된다 (부품 페이지 [C2913202](https://jlcpcb.com/partdetail/C2913202), [C5366877](https://jlcpcb.com/partdetail/C5366877) 등, 2026-12-22 확인).

## 검토한 대안

| | **ESP32-S3-WROOM-1 + Standard** | ESP32-C6-WROOM-1 + Economic |
|---|---|---|
| 우리 보드 값 (기판 5장, 조립 2장, 배송 넣음. 어림) | 18만 ~ 25만 원 | 12만 ~ 18만 원 |
| 차 전체 값 (어림) | 31만 ~ 40만 원 | 25만 ~ 32만 원 |
| 조립 조건 ([capabilities](https://jlcpcb.com/capabilities/pcb-assembly-capabilities)) | 한 장 70 × 70 mm부터, edge rail과 fiducial 필요, 4일 넘게 | 한 장 10 × 10 mm부터, 1 ~ 3일 |
| GPIO | 36개. 핀 계획 30개가 들어간다 | 23개, 그 가운데 strapping 5개 ([datasheet](https://documentation.espressif.com/esp32-c6-wroom-1_wroom-1u_datasheet_en.pdf)). 예비 길을 덜어야 들어간다: J_DBG, J_EXP 절반, CAM_WAKE, 버튼, 5V_SENSE를 빼고 IMU를 I2C로 |
| CPU | dual-core 240 MHz | single-core 160 MHz |
| 카메라 보드(S3Bat)와 | 같은 칩 | 다른 칩 |

값은 [JLCPCB 가격표](https://jlcpcb.com/help/article/pcb-assembly-price)(2026-10-22 판)와 1 USD = 1,333원으로 셌다. 부품 종류 수(30 ~ 37종), 부품값, 배송비는 어림이다.

## 결정

- MCU는 ESP32-S3-WROOM-1이다. flash와 PSRAM 크기는 칩을 그리는 단계 4에서 재고를 보고 고른다 (2026-12-22에는 N16R8만 넉넉했다: 2,623개).
- 조립은 Standard PCBA, 한 면이다. 보드는 한 장 70 × 70 mm보다 크게 하고 edge rail과 fiducial을 둔다.
- 값을 줄이려고 보호 부품이나 예비 길을 빼지 않는다. 이미 쓴 값의 저항·캐패시터로 똑같이 되는 자리에서만 같은 값을 쓴다.

## 근거

- **예비 길.** C6는 핀이 모자라 예비 길을 덜어야 한다. 다시 주문하면 적어도 12만 원이 들어, C6로 아끼는 6만 ~ 8만 원보다 크다.
- **같은 칩.** 카메라 보드와 칩이 같아 boot, USB, strapping pin을 한 번만 배운다.
- **값보다 프로젝트가 되는 것이 먼저다** ([intent](../intent.md)).

## 영향

- 단계 0 ~ 3(KiCad 한 바퀴와 전원)은 어느 칩이든 같다. 단계 4에 들어가기 전에 재고와 값을 다시 본다.
- 차 전체 값이 나쁜 쪽이 겹치면 예산의 끝인 40만 원쯤이다 ([bom](../bom.md#2-예산)). 보드 주문이 면세 한도 $150를 넘으면 세금이 더 붙는다 (한도는 검색 요약으로만 봤다).
