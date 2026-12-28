# 살 것과 예산

아직 아무것도 사지 않았다. 값은 2026-12-22에 본 것이고, 살 때 재고와 함께 다시 본다. [확인], [가정], [기억] 표시는 [전체 그림](design.md)과 같다.

## 1. 살 것

| 무엇 | 물건 | 까닭 | 값 | 사는 때 |
| --- | --- | --- | --- | --- |
| 카메라 보드 | M5Stack Stamp-S3Bat DIP × 1 | 드론과 같은 눈이라 PC 쪽 카메라 처리를 함께 쓴다. 2.54 mm 핀이 박혀 와 납땜이 없다 | $9.95 (본 때 품절) [기억] | 보드 주문 전. 카메라, WiFi, 펌웨어를 미리 돌린다 ([재기](stages.md#2-주문-전-재기)) |
| 카메라 | M5Stack Stamp-AddOn Cam3660 × 1 | 같다 | $5.50 (M5Stack 판매 글) | 같다 |
| 모터 시험 보드 | OpenRB-150 하나 더 ([ROBOTIS](https://shop-kr.robotis.com/shop/item.php?it_id=902-0183-000)) | 보드 주문 전에 XL430을 재고 펌웨어를 돌린다. 우리 보드가 안 될 때의 예비 길이기도 하다. XL430 케이블이 그대로 꽂힌다. 가진 것은 젠가 돌림판에 쓴다 | 27,500원 + 배송 3,000원 [확인] | 모터를 시험하기 조금 전. 받는 데 4 ~ 10일 |
| 우리 보드 | JLCPCB Standard PCBA, 기판 5장, 조립 2장 | 3 | $136 ~ 189 [가정] | [단계 8](stages.md#1-단계) |
| 배터리 | Coms LC3094 × 1 ([디바이스마트](https://www.devicemart.co.kr/goods/view?no=10826170)) | [0002](decisions/0002-battery.md) | 27,060원 [확인] | 처음 켜기 조금 전. 준비 2 ~ 3일. 사기 전에 판매자에게 둘을 묻는다 ([design 4](design.md#4-확인하지-못한-것)) |
| 충전기 | Coms IB703 × 1 ([디바이스마트](https://www.devicemart.co.kr/goods/view?no=1327767)) | [0002](decisions/0002-battery.md) | 20,020원 + 배송 2,700원 [확인] | 배터리와 함께 |
| 배터리 선 | DC 5.5 × 2.1 소켓 + 맨 선 | 나사 단자에 문다. 보드에 DC jack을 두면 필요 없다 ([design 2.9](design.md#29-커넥터)) | 1천 원쯤 [가정] | 단계 1에서 정한 뒤 |
| ball caster | Pololu 954, 3/4" 플라스틱 공 ([디바이스마트](https://www.devicemart.co.kr/goods/view?no=15230045)) | 높이 23 ~ 30 mm를 같이 오는 받침으로 맞춰 판 밑 26 mm에 든다. #2나 M2 나사로 단다 [기억] | 9,680원 [확인] | 차체를 그릴 때. 준비 1주일 (해외) |
| O-ring | 안지름 80쯤 × 굵기 4 ~ 5 mm, 둘 + 여분. 파는 곳 미정 | 바퀴 타이어. 규격품은 P80(79.6 × 5.7)과 G80(79.4 × 3.1)이라, 바퀴 홈을 살 수 있는 것에 맞춰 그린다 | 개당 1 ~ 2천 원 [가정] | 차체를 그릴 때 |
| shunt | 2.54 mm, 10개 넘게 ([디바이스마트](https://www.devicemart.co.kr/goods/view?no=1077104)) | 점퍼 여섯 자리 + 여분 | 개당 44원 [확인] | 다른 것과 함께 |
| 점퍼선 | 2.54 mm 양쪽 암, 20 cm, 40가닥 ([디바이스마트](https://www.devicemart.co.kr/goods/view?no=1321192)) | J_CAM ↔ S3Bat 여섯 가닥, 재기와 예비 길 | 935원 [확인] | 재기 전 |
| 범퍼 스위치 | 가진 limit switch 둘 | 단자만 있으면 선 달린 것을 산다 (납땜 없음) | 0 또는 수천 원 | |
| horn | 없을 때만 HN11-N101 | [design 1.3](design.md#13-바퀴를-무엇에-다는가-horn이-없으면) | 미확인 | |
| 차체, 나사 | 가진 PLA, 가진 M2·M2.6·M3 | | 0 | |

고르지 않은 것:

- **Waveshare Bus Servo Adapter (A)** ([엘레파츠](https://eleparts.co.kr/goods/view?no=18619565), 8,800원). 서보 단자가 Feetech용(5264)이라 XL430 케이블(JST EH)이 꽂히지 않는다 ([같은 일을 겪은 글](https://github.com/AlexanderKoch-Koch/low_cost_robot/issues/38)). 점퍼선으로 세 가닥을 손으로 이으면 되지만 느슨하고, 순서를 틀리면 서보가 상할 수 있다.
- 다른 배터리는 [0002](decisions/0002-battery.md)에 있다.

## 2. 예산

예산은 20만 ~ 40만 원쯤이고, 값을 낮추는 것보다 프로젝트가 되는 것이 먼저다 ([intent](intent.md)). 셈은 `python docs/design/calc.py`의 5, 환율은 1 USD = 1,333원이다.

| 묶음 | 값 |
| --- | --- |
| 우리 보드 (조립 2장, 배송 넣음) | 18.2만 ~ 25.2만 원 |
| 배터리 | 2.7만 원 |
| 충전기 + 배송 | 2.3만 원 |
| OpenRB-150 + 배송 | 3.05만 원 |
| 카메라 보드 + 카메라 + 배송 | 3.0만 ~ 4.0만 원 |
| caster, O-ring, shunt, 점퍼선, 배터리 선 | 1.5만 ~ 2.5만 원 |
| **합 (조립 2장)** | **31만 ~ 40만 원** |
| 합 (조립 5장) | 38만 ~ 48만 원 |

- 위쪽 값은 나쁜 쪽이 겹칠 때다: SMT 부품 37종, fixture, 비싼 배송.
- 보드 주문의 물건 값이 개인 수입 면세 한도 $150(2차 자료의 검색 요약으로만 봤다)를 넘을 수 있다. 조립 2장은 위쪽 값에서만 넘고 5장은 늘 넘는다. 넘으면 전체에 세금이 붙는다: 부가세 10%로 조립 2장에 많아야 2.5만 원 [가정].

## 3. 우리 보드 (JLCPCB)

- **부품은 JLCPCB 재고에 있는 것만 고른다** ([부품 검색](https://jlcpcb.com/parts)). 부품 번호(C25804 같은 것)를 회로도에 적으면 JLCPCB가 그 부품으로 조립한다. 재고에 없는 것은 [Global Sourcing](https://jlcpcb.com/features/global-sourcing-parts)으로 구할 수 있지만 영업일 9 ~ 15일이 더 든다. 주문 직전에 재고를 다시 본다.
- **기판 5장, 조립 2장(추천).** 기판은 5장부터, 조립은 2장부터다 ([JLCPCB 조건](https://jlcpcb.com/capabilities/pcb-assembly-capabilities), [글](https://jlcpcb.com/blog/reduce-pcb-assembly-cost-prototype)). 하나는 쓰고 하나는 예비다 (처음 켜다가 태우거나, 견줘 볼 때). 조립하지 않은 3장은 footprint를 실물과 대 보는 데 쓴다. 주문할 때 사용자가 정한다.

| | 조립 2장 | 조립 5장 |
| --- | --- | --- |
| 합 (배송 넣음) | $136 ~ 189 (18.2만 ~ 25.2만 원) | $193 ~ 255 (25.7만 ~ 33.9만 원) |
| 배송을 뺀 물건 값 | $126 ~ 164 | $183 ~ 230 |

- 셈에 넣은 것 ([JLCPCB 값](https://jlcpcb.com/help/article/pcb-assembly-price), 2026-10-22 판): setup, stencil, 손 납땜, Confirm Parts Placement, SMT 부품 30 ~ 37종의 feeder 값($1.53씩), 장마다 SMT 300 joint·손 납땜 70 joint·X-ray·포장, 부품 $15 ~ 18/장, 기판 $5 ~ 10, 배송 $10 ~ 25. 위쪽 값에는 fixture $16.42를 넣었다. 부품 종류와 joint 수, 부품·기판·배송 값은 [가정]이다.
- **값의 6할이 준비 값이다.** 조립 2장에서 장수와 상관없는 값이 $84 ~ 111이고, 그 가운데 feeder 값이 $46 ~ 57로 가장 크다. 그래서 3장을 더 조립하는 데는 $56 ~ 65가 든다.
- **값을 줄이려고 보호 부품이나 예비 길을 빼지 않는다** ([0001](decisions/0001-mcu-and-assembly.md)).
- 쿠폰 ([새 고객](https://jlcpcb.com/help/article/new-customer-coupons), 2026-11-10 판): PCB $6, SMT $10, 배송 $10(배송비 $15 넘을 때), 달마다 SMT $6과 $9. 기한이 있으므로 가입은 주문할 때 한다.

확인하지 못한 것: fixture가 드는지, 기판 값과 배송비, 관세율, 쿠폰이 Standard PCBA에 되는지와 함께 쓸 수 있는지, M5Stack의 값과 재고와 한국까지 배송비.
