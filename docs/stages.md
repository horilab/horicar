# 단계

회로는 간단한 것부터 단계별로 키우고, 다 이해한 뒤 맨 끝에 한 번 주문한다. 단계마다 Claude가 그 블록이 하는 일과 까닭을 설명하고, 사용자가 KiCad에 그리고, Claude가 리뷰한다. 이해한 뒤에 다음 단계로 간다 ([CLAUDE.md](../CLAUDE.md)).

주문이 한 번이라 두 가지로 막는다: 주문 전에 도구로 할 수 있는 검증을 다 하고(3), 처음 켤 때 한 블록씩 살릴 수 있게 점퍼와 test point를 둔다(4, [design 2.10]).

[확인], [가정], [기억] 표시와 출처 이름표(X430, RB 등)는 [전체 그림](design.md)과 같다.

## 1. 단계

| 단계 | 그리는 것 | 배우는 것 |
| --- | --- | --- |
| 0. KiCad 한 바퀴 | J_PWR(나사 단자) + 저항 + LED + test point 하나. 회로도 → footprint → 배치·배선 → DRC → gerber. 프로젝트에 JLCPCB 규칙([design 2.11])과 hierarchical sheet 틀, 줄 이름([design 2.1])을 넣는다. 자동 검사([hardware](../hardware/README.md))를 처음 돌린다 | KiCad의 흐름, symbol과 footprint의 관계, design rule, 줄 이름으로 장을 잇는 법 |
| 1. 전원 입력 | 배터리를 잇는 길([design 2.9])을 정한다. J_PWR, F1(PTC), Q1·Q2 + SW1, test point `VIN`·`VBAT_SW`. ngspice로 거꾸로 물렸을 때와 켤 때의 전류를 본다. **볼 것 둘:** (1) Q1·Q2의 gate–source 전압이 한계 안인지 (배터리 12.6 V가 그대로 걸린다). (2) SW1을 껐을 때 새는 전류가 10 µA 아래인지 (배터리를 꽂아 둔다, [design 2.4]) | fuse의 hold와 trip, P-MOSFET이 스위치가 되는 까닭, gate 전압, 켤 때 몰리는 전류 |
| 2. 5 V buck | JP1, buck IC, inductor, 캐패시터, feedback 저항, test point `5V`. **정할 것:** 켠 채 잊어도 배터리가 상하기 전에 스스로 꺼지는 전압과 그 회로 ([design 2.4]) | buck이 전압을 내리는 원리, datasheet로 부품 값을 세는 법, datasheet의 배치 그림이 중요한 까닭 |
| 3. 3.3 V LDO | JP2, D1·D2, LDO, JP3, decoupling, test point `5V_SYS`·`3V3` | LDO와 dropout, 열 셈, diode로 전원 둘을 합치기, decoupling 캐패시터가 하는 일 |
| 4. ESP32-S3 최소 회로 | module, EN RC + 버튼, BOOT 버튼, strapping pin, USB-C(CC 저항, ESD, 직렬 저항 자리), J_DBG, LED. **볼 것:** KiCad의 ESP32-S3-WROOM-1 footprint에는 바닥 pad(41번)에 0.2 mm 구멍이 12개 있어 우리 최소 드릴 크기 0.4 mm([design 2.11])에 걸린다. 최소를 낮출지 구멍을 키울지 정하고, 작은 구멍이 값을 올리는지 본다 | reset과 boot mode, strapping pin, USB-C가 5 V를 받는 법, ESD 보호 |
| 5. XL430 통신 | 보내기·받기 buffer, pull-up, 직렬 저항, Q3 + JP5, J_DXL_L·R·3, test point `DXL_VDD`·`DXL_DATA`. **볼 것 둘:** (1) DXL_TX_EN이 high인 동안 받기 buffer가 꺼져 DXL_RXD가 떠 있다. DXL_RXD에 3.3 V pull-up을 단다. (2) Q3의 source가 배터리 전압이라 3.3 V GPIO로는 gate를 끌 수 없다. 작은 N-MOSFET이나 NPN으로 gate를 당기고, Q3의 gate–source 한계를 본다 | half-duplex, 3-state buffer, logic level과 입력 high 기준, 높은 쪽 전원을 낮은 전압 신호로 끊는 법 |
| 6. 센서와 연결 | IMU(SPI + INT), VBAT_SENSE·5V_SENSE 나누기, J_BUMP, 상태 LED·버튼, JP4 + J_CAM, J_I2C, J_EXP | SPI와 I2C, 전압 나누기와 ADC, pull-up, 보드끼리 이을 때 직렬 저항을 두는 까닭 |
| 7. 배치와 배선 | 자리 그림([design 2.11])대로 놓고 긋는다: 전원 길과 선 폭, GND 면, buck 배치, antenna 둘레, 구멍, silkscreen, **좌우 변 edge rail과 fiducial 셋**. **볼 것:** J_DXL_L·R의 자리가 윗판 구멍([design 1.6])과 맞는지, 가진 XL430 케이블이 그 길에 닿는지 | 전류가 돌아오는 길, 선 폭 셈, 배치가 noise를 정하는 까닭, 조립 기계가 보드를 잡고 자리를 찾는 법 |
| M. 주문 전 재기 | 그리지 않는다. 2.1의 차례로 카메라 세트를 재고 펌웨어를 모터 없이 미리 돌린다. 단계 8 전이면 언제 해도 된다: buck은 2 A급이라 여유가 커서 앞 단계를 막지 않는다 | 전류를 재는 법, 전류 예산을 읽는 법 |
| 8. 검증과 주문 | 검증 목록(3), BOM·CPL, JLCPCB 미리보기, 마지막 리뷰, 주문 | 주문 파일, 만드는 쪽의 규칙 |
| 9. 처음 켜기 | 4의 순서. 6d까지 되면 모터를 잰다 (2.2) | 한 블록씩 살리는 법 |

단계 0에서 그린 것(J_PWR, LED, test point)은 버리지 않고 본 보드의 한 부분이 된다.

단계에서 정할 것 (전체 그림을 막지 않는다): module의 flash·PSRAM 크기(단계 4, 재고로), buck·LDO·MOSFET·PTC의 부품 번호(단계 1 ~ 3), IMU(단계 6. 후보: ICM-42688-P, LSM6DSR, BMI270, QMI8658A. 3.3 V, SPI, data-ready 핀이 있고 JLCPCB 재고가 있는 것), 상태 LED의 수와 색(단계 6. 지금은 전원 LED 하나와 `LED_STATUS` 하나), edge rail을 누가 그리는지(단계 7), 카메라 기울기와 회전 상한(실제 영상으로).

견줘 볼 공개 회로 (단계마다, 그리고 마지막 리뷰에서):

- [forgevolt/Hexapod](https://github.com/forgevolt/Hexapod/tree/main/hardware) (MIT). 우리 보드와 짜임이 거의 같다: ESP32-S3로 다이나믹셀 XC430 18개를 half-duplex 버스 하나(3 Mbaud)로 돌린다. 배터리 입력 TVS SMCJ15A, buck MPM3610GQV-Z(5 V), LDO LD39200PUR(3.3 V, 2 A), 방향 buffer 74LVC1G125·126, IMU MPU-6050. 회로도 PDF, gerber, LCSC 번호가 든 BOM이 있다.
- [OpenRB-150 회로도](https://emanual.robotis.com/docs/en/parts/controller/openrb-150/) (단계 5). XL430 통신은 이 회로를 따른다 ([design 2.7]).
- [Waveshare Bus Servo Adapter (A) 회로도](https://files.waveshare.com/wiki/Bus-Servo-Adapter-%28A%29/Bus%20Servo%20Adapter%20%28A%29-Sch.pdf) (단계 1 ~ 3, 5). 거꾸로 물림 막기, buck 5 V, LDO 3.3 V, 74LVC1G126·125 half-duplex.
- [ESP32 + XL430을 직접 설계한 보드로 돌린 글](https://www.buildlog.net/blog/2020/01/dynamixel-servos-in-grbl-esp32/) (단계 5). UART의 RS485 half-duplex 방식 + 방향 핀 + 74LS241.

## 2. 재기

[가정]으로 둔 값을 잰 값으로 바꾸고, 문서에 없는 동작을 확인한다. 보드를 바꿀 수 있는 것은 주문 전에, 펌웨어 값만 바꾸는 것은 보드가 온 뒤에 잰다. 가진 것은 가변 전원(0 ~ 30 V, 0 ~ 10 A), 멀티미터, XL430 3개와 케이블이다.

### 2.1 주문 전

**A. XL430** (눈과 자로). 축에 horn이 붙어 있는지 ([design 1.3]), 차에 쓸 ROBOTIS 3핀 케이블 둘(바퀴마다 하나)의 길이 ([design 1.6])를 적는다. 모터를 돌려 보는 것은 보드가 온 뒤다 (2.2, 까닭은 [0003](decisions/0003-wheel-motor.md)).

**B. S3Bat + Cam3660.** 차에 달 세트를 먼저 산다 ([bom](bom.md)). 드론의 카메라는 다른 데 쓰므로 세지 않는다.

1. 가변 전원을 5.0 V, 한계 1.0 A로 맞추고 S3Bat의 5VIN·GND에 잇는다 (배터리는 달지 않는다. 차에서도 달지 않는다).
2. 5 V를 넣으면 저절로 켜지는지 본다. 안 켜지면 버튼을 한 번 눌러 켜지는지, PY_G4_WAKE를 건드리면 켜지는지 본다.
3. Cam3660 VGA 영상을 WiFi로 보내는 예제를 돌리고 멀티미터를 전류 모드로 사이에 넣어 평균을 적는다. 가변 전원의 표시로 가장 큰 값을 본다.
4. 4.6 V로 내려 같은 것을 본다 (선과 점퍼에서 떨어지는 전압을 견디는지).

**C. 펌웨어 미리 돌리기** (S3Bat으로, 모터 없이. 우리 보드와 같은 ESP32-S3다)

1. PC의 조이패드 명령을 WiFi로 받아 바퀴 둘의 속도로 바꾸고, 명령을 끊으면 0이 되는지 본다.
2. XL430에 보낼 packet을 UART로 내보내고, 그 TX를 제 RX에 점퍼선으로 이어 되받은 것이 보낸 것과 같은지 본다.
3. 이 시험은 펌웨어를 보는 것이다. XL430의 답과 우리 보드의 통신 회로는 처음 켤 때 본다 (4).

### 2.2 보드가 온 뒤: XL430

처음 켜는 순서(4)의 6d까지 된 뒤에, 서보를 하나만 꽂고 우리 보드의 펌웨어로 잰다. 가변 전원은 11.1 V, 한계 1.0 A다.

1. 서보를 꽂기 전의 전류를 적는다 (보드 몫).
2. 멈춰 있을 때 전류 (e-manual standby 52 mA와 견준다).
3. Operating Mode를 1(velocity)로 두고 Goal Velocity 36, 93, 185 단위(바퀴 90 mm로 0.04, 0.1, 0.2 m/s)에서 전류를 적는다. 9.9 V, 11.1 V, 12.6 V에서 되풀이한다. 9.9 V에서 185 단위가 실제로 나오는지 Present Velocity로 본다 (무부하 직선의 확인).
4. 부하를 건다: horn에 실을 감아 추(50, 100, 200 g)를 들어 올리며 전류를 적는다. horn 반지름 10.25 mm로 5, 10, 20 mN·m다. 굴러갈 때 어림 7.2 mN·m가 이 안에 든다.
5. Present Position이 한 바퀴를 넘어 계속 쌓이는지 본다 ([design 2.8]).
6. Bus Watchdog(주소 98)에 5(100 ms)를 쓰고 명령을 멈춰 서보가 서는지 본다 ([design 2.13]).
7. (사용자가 하겠다고 할 때만) 멈춤 전류: 한계 1.5 A, 11.1 V에서 horn을 손으로 2 s 안쪽으로 잡는다. e-manual 값 1.3 A와 견준다. Goal PWM(주소 100)을 80%로 묶고 한 번 더 재어 PWM 몫과 전류의 관계를 본다 ([design 2.4]). overload로 꺼지면 전원을 껐다 켠다.

### 2.3 잰 값으로 고치는 것

| 잰 값 | 고치는 것 |
| --- | --- |
| XL430 굴릴 때 전류 | 전류 예산의 평소 값, 다니는 시간 |
| XL430 부하와 전류의 관계 | "밀고 있는데 안 나감"을 아는 문턱 값 ([design 1.7]) |
| S3Bat 평균과 꼭대기 | 5 V 줄 예산. 꼭대기가 0.44 A를 넘으면 buck 등급을 다시 본다 (2 A급이면 1.25 A 합까지는 그대로다) |
| S3Bat이 저절로 켜지는지 | CAM_WAKE 선을 쓰는지, 버튼을 눌러야 하는지 |
| Present Position, Bus Watchdog | 펌웨어의 odometry와 멈춤 방식 |
| PWM 몫과 멈춤 전류 | 배터리 2.6 A 안에 묶는 값 ([design 2.4]) |
| XL430 케이블 길이 | J_DXL_L·R 자리와 윗판 구멍 ([design 1.6]) |

## 3. 주문 전 검증

단계 8에서 하나씩 한다.

1. ERC: 오류 0. 넘어간 경고는 까닭을 적는다. 전원이 커넥터나 MOSFET을 거쳐 들어오는 줄(GND, `VBAT_SW` 같은 것)은 KiCad가 전원을 주는 곳을 몰라 오류를 낸다. 그런 줄마다 `PWR_FLAG`를 하나 붙인다 ([KiCad 설명서](https://docs.kicad.org/10.0/en/eeschema/eeschema.html)의 PWR_FLAG).
2. DRC: JLCPCB 규칙([design 2.11])을 넣고 오류 0. 이어지지 않은 줄 0.
3. footprint를 datasheet와 맞대기: 부품마다 1번 핀 자리, 핀 차례, pad 치수, 핀 사이. JLCPCB·LCSC가 주는 footprint를 먼저 쓴다. 표로 남긴다 (부품, datasheet 쪽, 본 사람).
4. 가진 부품은 실물로: PCB를 종이에 1:1로 뽑아 XL430 케이블 커넥터, USB-C 케이블, 점퍼선, DC 소켓 선(또는 배터리 플러그)을 대 본다.
5. 전원 회로 SPICE(ngspice): 입력 보호(거꾸로 물리기, 켤 때 전류, 껐을 때 전류가 흐르는 길이 없는지), 배터리가 낮을 때 스스로 꺼지기, 전압 나누기와 ADC 앞 RC, EN의 RC. 부품 모델에 datasheet의 한계값(diode의 `id_max`, MOSFET의 `vgs_max` 같은 것)을 적고 회로도에 글로 `.options warn=1`을 넣으면, 그 값을 넘을 때 시뮬레이터가 알린다 (KiCad 10.0.9의 시뮬레이터에서 LED로 확인, 2026-12-28). buck은 제조사 모델이 ngspice에서 도는지 미확인이라, 안 돌면 datasheet의 식으로 센 값과 제조사 예시 회로를 맞대는 것으로 대신한다. 연습 회로에서 본 조심할 것:
   - 한계값을 적지 않은 부품은 한계를 넘어도 알리지 않는다.
   - 부품에 모델 파일을 이으면 심볼 핀과 모델 핀이 번호 순서로 짝지어진다. KiCad의 diode·LED 심볼은 1번이 K인데 SPICE의 diode 모델은 1번이 A라 거꾸로 이어진다. **핀 할당** 탭에서 이름끼리 맞춘다.
   - 회로도에 GND 심볼을 놓는다. 없으면 전압의 기준이 없어 `singular matrix` 경고가 난다.
   - diode 모델에 직렬 저항 `rs`를 적는다. 0이면 전력 한계를 넘었다는 거짓 경고가 난다.
6. 3D: KiCad 3D 보기로 커넥터 방향과 높이를 본다. 보드 꼴(STEP)을 차체 모델에 넣어 구멍, antenna가 나오는 쪽, 윗판 구멍과 J_DXL_L·R, 케이블이 가는 길을 본다.
7. 전원 줄 따라가기: 회로도에서 배터리 +부터 부품마다 지나는 전류와 등급을 표로 적는다 ([design 2.5]와 견준다).
8. 핀 계획([design 2.6])과 회로도의 GPIO를 한 줄씩 맞댄다. strapping pin에 달린 것이 없는지 본다.
9. BOM·CPL: 부품마다 LCSC 번호, 재고, **PCBA Type**(Standard Only인지), SMT 부품 종류 수. 주문 직전에 재고를 다시 본다.
10. JLCPCB 주문 화면: Standard PCBA, 한 면, edge rail과 fiducial을 누가 넣는지와 어느 변인지, antenna가 rail과 겹치지 않는지.
11. JLCPCB 조립 미리보기: 방향이 있는 부품(IC, diode, LED, MOSFET, 극성 있는 캐패시터, 커넥터, module)을 하나씩 본다. "Confirm Parts Placement"($0.45 [확인: JLC-F])를 켠다.
12. 마지막 리뷰: Claude가 회로도 PDF와 gerber를 처음 보는 눈으로 다시 본다.

위험마다 막는 것과 그래도 남는 것:

| 위험 | 막는 것 | 그래도 남는 것 |
| --- | --- | --- |
| footprint가 실제 부품과 다르다 | 목록 3, 4. JLCPCB·LCSC footprint 쓰기. JLCPCB가 조립하므로 그쪽 부품과 그쪽 footprint가 짝이다 | 손에 없는 부품(buck IC, IMU, MOSFET)은 실물로 못 댄다. 표를 잘못 읽으면 그대로 간다 |
| 조립 방향이 틀린다 | 목록 11. silkscreen에 1번 핀과 극성 표시. JLCPCB의 조립 전 검토 | CPL의 회전 값이 footprint마다 달라 미리보기에서 놓칠 수 있다. 예비 보드도 같은 실수를 담는다 |
| 실물 buck의 noise와 열 | datasheet의 예시 회로와 배치를 그대로 따른다. 2 A급을 평소 0.35 A로 쓴다. antenna·IMU에서 멀리. JP1과 `5V` 핀 | 도구로는 미리 알 수 없다. 틀리면 JP1을 빼고 밖의 5 V를 `5V` 핀에 넣어 나머지를 살린다 (차는 굴릴 수 있다. buck은 다음 보드에서 고친다) |
| 한 판의 실수가 전부를 망친다 | 점퍼로 블록을 나눈다 ([design 2.10]). 블록마다 예비 길: JP5(Q3), `5V`·`3V3` 핀(buck, LDO), J_DBG(USB), J_I2C(IMU), J_EXP(핀). 조립 2장 | module 둘레(EN, boot, module footprint)가 틀리면 예비 길이 없다. 그래서 단계 4는 Espressif의 지침과 참고 회로를 한 줄씩 맞댄다. module이 flash·crystal·antenna를 품어 틀릴 곳은 적다 |
| 조립 방식을 잘못 안다 | 목록 9, 10. 부품마다 PCBA Type을 본다 | JLCPCB의 조건과 값은 바뀐다. 주문 직전에 다시 본다 |
| 주문 때 부품 재고가 없다 | 목록 9. 후보를 둘씩 적어 둔다 | 바꾼 부품의 footprint를 다시 맞대야 한다 |

## 4. 처음 켜는 순서 (bring-up)

도구: 가변 전원, 멀티미터. 시작할 때 점퍼는 모두 빼고 SW1은 끈다. 값이 맞지 않으면 다음으로 가지 않는다. "쯤" 값은 [가정]이고 예비 보드와 견줘 본다.

| 차례 | 하는 것 | 재는 것 | 이러면 다음으로 |
| --- | --- | --- | --- |
| 0 | 전원 없이 눈으로 본다: 부품 방향, 납 다리, edge rail을 뗀 자리. 멀티미터(저항)로 `VIN`–`GND`, `5V`–`GND`, `3V3`–`GND` | 저항 | 어느 것도 0 Ω 가까이가 아니다 |
| 1 | 가변 전원 11.1 V, 한계 0.10 A를 J_PWR에 문다 (+와 −를 silkscreen대로). SW1 끔. 가변 전원의 전류 표시가 0이면 멀티미터를 µA 전류 모드로 + 선 사이에 넣어 잰다 (가변 전원 표시로는 이만큼 작은 전류가 보이지 않는다). 재고 나면 멀티미터를 뺀다 | 전류, `VBAT_SW` | 10 µA 아래 ([design 2.4]), 0 V |
| 1b | SW1 켬 | 전류, `VBAT_SW` | 5 mA 아래쯤, 11.1 V에서 0.1 V 안쪽 |
| 1c | (예비 보드로, 하고 싶으면) 전원을 거꾸로 문다, 한계 0.05 A | 전류 | 1 mA 아래 |
| 2 | SW1 끄고 JP1 꽂고 켬 | `5V`, 전류 | 4.85 ~ 5.15 V, 20 mA 아래쯤 |
| 2b | 가변 전원을 9.9 → 12.6 V로 천천히 | `5V` | 내내 4.85 ~ 5.15 V |
| 2c | 가변 전원을 9.9 V에서 천천히 내렸다가 다시 올린다 | `5V`가 꺼지는 전압과 다시 켜지는 전압, 꺼졌을 때 전류 | 단계 2에서 정한 값대로다 |
| 3 | 끄고 JP2 꽂고 켬 (JP3는 아직) | `5V_SYS`, LDO 출력 쪽 JP3 핀 | 4.4 ~ 4.8 V쯤, 3.20 ~ 3.40 V |
| 4 | 끄고 JP3 꽂고 한계를 0.30 A로 올려 켬 | `3V3`, 전류 | 3.20 ~ 3.40 V, 수십 mA쯤. 전원 LED가 켜진다 |
| 4b | USB를 PC에 꽂음 | PC의 장치 목록 | USB JTAG/serial 장치가 보인다. LED를 깜빡이는 펌웨어가 올라간다 |
| 4c | 가변 전원을 끄고 USB만 | `3V3`, `5V`, `VBAT_SW` | 3.3 V, 0 V 가까이, 0 V 가까이 (USB가 거꾸로 넘어가지 않는다) |
| 5 | 가변 전원 다시 켬. 펌웨어로 본다 | 배터리 전압 읽은 값과 멀티미터, IMU의 WHO_AM_I, 버튼, WiFi 붙기 | 전압이 2% 안쪽 (아니면 보정 값을 넣는다), IMU가 답한다 |
| 6 | 서보 없이: JP5 비움, DXL_PWR_EN 꺼짐 | `DXL_VDD`, `DXL_DATA` | 0 V, 5 V쯤 |
| 6b | 펌웨어로 DXL_PWR_EN 켬 | `DXL_VDD` | 배터리 전압 |
| 6c | 끄고 XL430 하나를 꽂음. 한계 1.0 A. 켜고 펌웨어로 ID와 통신 속도를 바꿔 가며 ping | 답, 전류 | 답한다 (출고값은 ID 1 [기억], 57,600 bps). 전류가 52 mA쯤 는다. 답이 없으면 표 아래를 본다 |
| 6d | ID, 통신 속도, 펌웨어 판, Operating Mode를 읽어 적고 느린 속도로 돌려 봄. 끄고 둘째만 꽂아 같은 것을 하고 ID를 첫째와 다르게 바꾼다 | Present Position | 값이 돈 만큼 바뀐다 |
| 6e | 하나만 꽂고 모터를 잰다 (2.2). 끄고 둘 다 꽂고 켬 | 두 서보의 답 | 둘 다 제 ID로 답한다 |
| 7 | 끄고 JP4 꽂고 켬. **카메라 보드를 꽂기 전에** J_CAM을 잰다 | J_CAM 핀마다 | 1번 5 V, 2번 0 V, 나머지 3.3 V 아래 |
| 7b | 끄고 카메라 보드를 잇고 켬 | 전류, 영상, SYNC | 전류가 2.1의 B에서 잰 만큼 는다. PC에 영상이 온다. 우리 보드가 SYNC 모서리를 센다 |
| 8 | 가변 전원 선을 J_PWR에서 풀고 배터리 쪽 선(DC 소켓 선)을 문다. **배터리를 꽂기 전에** 멀티미터로 배터리 플러그의 극성과 전압을 보고, 소켓의 안쪽과 바깥쪽이 J_PWR의 +와 −에 바르게 이어졌는지, 서로 붙지 않았는지 본다. 보드에 DC jack을 두면 jack에서 같은 것을 본다 | 극성, 전압, 이어짐 | 9.0 ~ 12.6 V이고 배터리의 +가 J_PWR +로 간다 |
| 8b | SW1을 끈 채 배터리를 꽂는다. 바퀴를 바닥에서 띄우고 SW1을 켠다 | 배터리 전압 읽은 값 | 멀티미터와 맞는다 |
| 8c | 바퀴를 띄운 채 앞뒤로, 범퍼를 손으로 누름, WiFi를 끊어 봄 | | 범퍼에 서고, 명령이 끊기면 선다 |
| 8d | 바닥에 놓고 느리게 → 0.2 m/s. 10분 굴린 뒤 buck과 LDO를 만져 본다 | 열 | 손을 대고 있을 수 있다 |
| 끝 | SW1을 끈다. 배터리는 꽂아 둔다 | | 1에서 잰 전류가 10 µA 아래일 때만 꽂아 둔다. 아니면 고칠 때까지 플러그를 뺀다 ([design 2.4]) |

**6c에서 서보가 답하지 않으면** 젠가 돌림판의 OpenRB-150을 잠깐 빌려 같은 서보에 말을 걸어 본다 (usb_to_dynamixel 펌웨어 + DYNAMIXEL Wizard 2.0, VIN은 3.7 ~ 12.6 V [확인: RB]). 답하면 우리 보드나 펌웨어 탓이고, 답하지 않으면 서보 탓이다. 돌림판의 펌웨어를 다시 올릴 수 있는지 먼저 보고, 쓴 뒤 되돌린다.

**우리 보드가 끝내 안 되면** 배터리 → OpenRB-150 → XL430으로 돌리고 S3Bat이 두뇌가 된다. 돌림판의 것을 계속 빌릴지 하나 살지는 그때 정한다 ([0003](decisions/0003-wheel-motor.md)). OpenRB-150의 5 V 핀은 150 mA까지라 [확인: RB] S3Bat에 줄 5 V 변환 모듈이 하나 더 든다.

[design 1.3]: design.md#13-바퀴를-무엇에-다는가-horn이-없으면
[design 1.6]: design.md#16-차체의-큰-꼴과-붙이는-법
[design 1.7]: design.md#17-매트-가장자리
[design 2.1]: design.md#21-보드-나누기와-블록
[design 2.4]: design.md#24-배터리-다니는-시간-충전
[design 2.5]: design.md#25-fuse와-변환기-등급
[design 2.6]: design.md#26-mcu-module과-핀-계획
[design 2.7]: design.md#27-신호-전압
[design 2.8]: design.md#28-영상과-바퀴imu-값의-시각-맞추기-선이-필요하다
[design 2.9]: design.md#29-커넥터
[design 2.10]: design.md#210-점퍼와-test-point-처음-켤-때-한-단계씩
[design 2.11]: design.md#211-보드-크기-층-jlcpcb-조건
[design 2.13]: design.md#213-명령이-끊기면-선다
