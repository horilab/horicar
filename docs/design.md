# 전체 그림

차의 짜임과 전기 설계에서 여러 단계에 걸치는 결정만 담는다. 회로도와 PCB는 단계마다 [hardware/](../hardware/)에 그린다. 만드는 순서와 검증은 [stages.md](stages.md), 살 것과 예산은 [bom.md](bom.md)에 있다.

- 숫자는 [calc.py](design/calc.py)에서 나온다 (`python docs/design/calc.py`, 표준 라이브러리만). 그림은 [draw.py](design/draw.py)가 쓴다.
- 표시: **[확인]** 은 원문을 열어 본 것이고 출처는 맨 끝 [출처](#5-출처)의 이름표다. **[가정]** 은 재거나 확인해야 하는 값이다. **[기억]** 은 원문을 열어 보지 않고 적은 것이다. [가정]과 [기억]은 [확인하지 못한 것](#4-확인하지-못한-것)에 모았다.

## 0. 한눈에

| 무엇 | 정한 것 | 까닭 한 줄 |
| --- | --- | --- |
| 바퀴 짜임 | differential drive. XL430-W250 둘 + 앞 ball caster 하나 + 뒤 skid | 제자리에서 돌 수 있고 부품이 적다. caster는 무게 중심 쪽(앞)에 둔다 |
| 바퀴 | 지름 90 mm, 바퀴 사이 150 mm. PLA 바퀴 + O-ring, horn에 M2 나사 넷 | 배터리가 9.0 V까지 내려가도 0.2 m/s가 나온다 (무부하의 90%) |
| 속도 | 직진 0.2 m/s, 회전 상한 30°/s (처음 값, 펌웨어에서 바꾼다) | 카메라 하나짜리 SLAM은 회전에 약하다 |
| 크기 | 길이 176, 폭 164, 높이 200 mm쯤, 650 g쯤 [가정] | 요구 20 cm × 20 cm 안 |
| 카메라 | 렌즈 높이 180 mm, 앞을 보고 위로 10° (0 / 10 / 20° 자리) | 바닥보다 가구와 벽이 화면에 많이 들어온다 |
| 차체 | 판 둘(바닥 판, 윗판)을 기둥 다섯으로 쌓는다. 카메라 기둥은 따로 | 배터리·서보는 아래, 보드는 위. 부품마다 다시 뽑기 쉽다 |
| 보드 | 우리 보드 한 장 (ESP32-S3-WROOM-1) + 산 카메라 보드 (S3Bat + Cam3660) | 주문이 한 번이라 한 장에 모으고 점퍼로 나눈다 |
| 전원 | 배터리(DC 5.5 × 2.1 플러그) → 나사 단자 → PTC fuse → P-MOSFET(역전압 + 스위치) → 바퀴 전원 / 5 V buck → 3.3 V LDO | 바퀴는 배터리 전압 그대로, 나머지는 5 V에서 |
| 배터리 | Coms LC3094 (18650 셋, 11.1 V 2600 mAh, 보호 회로 내장) + 충전기 IB703 ([0002](decisions/0002-battery.md)). 보드 밖에서 충전하고, 쓸 때만 꽂는다 | 평소 4.4 h쯤 간다 (요구 0.5 h). 2.6 A까지만 내므로 모터 출력을 묶는다 (2.4) |
| 등급 | fuse hold 3 A쯤, buck 2 A급, LDO 0.6 A급 | 전류 예산: 배터리 평소 0.48 A, 최대 3.73 A. 5 V 줄 최대 1.25 A |
| 신호 | XL430 DATA는 5 V: buffer 둘로 3.3 V ↔ 5 V. 나머지는 3.3 V | e-manual이 level shifter를 요구한다 |
| 시각 맞추기 | 카메라 보드 → 우리 보드로 SYNC 선 하나 + UART 한 쌍 | WiFi만으로는 10 ms쯤 어긋난다 = 30°/s에서 3.7 px |
| 기판 | 80 × 70 mm, 2층, 1.6 mm, 부품은 윗면만. 좌우 변에 edge rail, fiducial 셋 | ESP32-S3 module은 JLCPCB Standard PCBA로만 조립된다. Standard는 한 장 70 × 70 mm부터다 |
| 주문 | 맨 끝에 한 번. 기판 5장 가운데 2장 조립(추천, 하나는 예비) | 5장 조립은 예산을 넘을 수 있다 ([bom](bom.md)) |
| 예산 | 조립 2장이면 합 31만 ~ 40만 원 [가정 많음] | 예산 20만 ~ 40만 원 안이다 ([bom](bom.md)) |
| MCU | ESP32-S3 + JLCPCB Standard PCBA ([0001](decisions/0001-mcu-and-assembly.md)) | 카메라 보드와 같은 칩이고, 예비 길까지 핀이 된다 |

## 1. 차의 짜임

### 1.1 배치

![위에서 본 그림](design/layout-top.svg)

![옆에서 본 그림](design/layout-side.svg)

좌표: x는 앞, y는 왼쪽, z는 위. 원점은 바퀴 축 가운데 밑의 바닥. 치수는 mm.

| 부품 | 자리 | 비고 |
| --- | --- | --- |
| 바퀴 둘 | 축 x = 0, y = ±75, 지름 90 (축 높이 45), 폭 10 | |
| XL430 둘 | x −35.25 ~ +11.25, y ±(31 ~ 65), z 30.75 ~ 59.25 | 몸통이 축에서 뒤로 간다. horn 축이 몸통 끝에서 11.25 [확인: X430D] |
| 바닥 판 | x −62 ~ +86, 폭 132, z 26 ~ 30 | 바닥 틈 26 |
| 윗판 | x −75 ~ +70, 폭 120, z 62 ~ 65 | 기둥 다섯: (−56, ±55), (28, ±55), (62, +52) |
| 윗판 구멍 둘 | x −25 ~ −3, y ±(26 ~ 42) (22 × 16) | 서보 플러그와 선이 올라온다 (1.6) |
| 배터리 | x 16 ~ 76, y ±37.5, z 30.5 ~ 49.5 (75 × 60 × 19 [확인: LC]) | 자리는 어림이다. 차체 형상을 그릴 때 기둥 자리와 함께 정한다 |
| 배터리 플러그를 받는 소켓 | x 50 ~ 66, y −60 ~ −50, 윗판 위 (z 65부터) | 자리는 어림이다. 보드에 DC jack을 바로 두면 없어진다 (2.9) |
| ball caster | x = 72, y = 0, 공 지름 19쯤 | 바닥 판 밑 |
| 뒤 skid | x = −60, 바닥에서 3 뜸 | 평소에는 닿지 않는다 |
| 우리 보드 | x −70 ~ +10, y ±35, 밑면 z = 77 | 윗판 위 12 mm 받침. antenna가 뒤 변 밖으로 6 나온다 (x = −76까지) |
| 카메라 | 렌즈 x = 72, z = 180, 위로 10° | 기둥은 윗판 앞쪽에 나사로 |
| 범퍼 | x 88 ~ 100, 폭 164, z 8 ~ 50 | 가진 limit switch 둘 |
| 무게 중심 | x = +18.6, z = 47.5 [가정: 출력 부품 무게와 배터리 자리가 어림] | 650 g |

부품 형상(나사 구멍, 두께)은 다음 일이다. 형상을 그린 뒤 무게와 무게 중심을 다시 센다.

### 1.2 바퀴 지름: 90 mm

- XL430-W250의 무부하 속도는 9.0 V 47, 11.1 V 57, 12.0 V 61 rev/min이다 [확인: X430]. 세 점이 한 직선(4.67 rev/min/V)에 놓인다.
- 0.2 m/s에 필요한 회전수와 무부하 대비 몫 (calc.py 1):

| 지름 | 필요 rev/min | 9.0 V | 9.9 V | 11.1 V | 12.6 V |
| --- | --- | --- | --- | --- | --- |
| 66 (TurtleBot3 바퀴) | 57.9 | 123% | 113% | 102% | 91% |
| 80 | 47.7 | 102% | 93% | 84% | 75% |
| **90** | 42.4 | 90% | 83% | 75% | 67% |
| 100 | 38.2 | 81% | 75% | 67% | 60% |

  100%를 넘으면 그 전압에서 0.2 m/s가 나오지 않는다. 12.6 V 칸은 표 밖으로 직선을 늘린 값이다 [가정].
- **90으로 정한 까닭.** 배터리가 다 닳는 9.0 V에서도 0.2 m/s가 무부하의 90%다. 66은 11.1 V에서도 모자란다. 100은 여유는 더 있지만 차가 높아지고 같은 토크에서 미는 힘이 준다. 문턱이 없으므로 ([intent](intent.md)) 문턱 때문에 키울 까닭은 없다.
- 힘은 남는다. 굴러가는 데 드는 토크는 바퀴마다 7.2 mN·m [가정: 구름 저항 계수 0.05]이고 멈춤 토크는 9.0 V에서 1.0 N·m다 [확인: X430]. 바퀴가 헛돌기 시작하는 힘(마찰 계수 0.6 [가정])에서도 바퀴마다 0.064 N·m로 멈춤 토크의 6%다. 그래서 속도는 무부하 값 가까이 나온다.
- 분해능: 4096 pulse/rev [확인: X430] → 0.069 mm/pulse, 방향 0.026°/pulse. velocity 1 단위(0.229 rev/min [확인: X430]) = 1.08 mm/s, 0.2 m/s = 185 단위.
- 바퀴 사이 150 mm: 서보 둘의 깊이(34 × 2)와 horn, 폭 20 cm 요구 사이에서 정했다. 범퍼까지 넣은 폭이 164다.

### 1.3 바퀴를 무엇에 다는가, horn이 없으면

- 바퀴는 XL430의 horn에 단다. horn에는 M2 나사산 구멍 넷이 P.C.D 16 mm에 있고 깊이는 최대 3.5 mm다 [확인: X430D]. 바퀴 가운데 판에 구멍 넷을 내고 가진 M2 볼트로 죈다. 나사가 horn에 3.5 mm보다 깊이 들어가지 않게 길이를 고른다 (예: 가운데 판 3 mm + M2 × 6).
- horn(HN11-N101)은 XL430-W250 기본 구성에 들어 있고 조립된 채로 온다고 판매 쪽 글에 있다 [기억: 검색 요약으로만 봄]. **볼 것:** 서보 축에 지름 20.5 mm 둥근 판이 붙어 있으면 그것이 horn이다.
- horn이 없으면 ROBOTIS HN11-N101 horn을 서보 수만큼 산다 (값 미확인).
- 바퀴는 PLA로 뽑고 테두리 홈에 O-ring(안지름 80쯤, 굵기 4 ~ 5 mm)을 끼워 타이어로 쓴다. PLA만으로는 마룻바닥에서 미끄러진다 [가정]. 정확한 O-ring 치수는 바퀴 형상을 그릴 때 정한다.
- 대신 살 수 있는 것: TurtleBot3 바퀴와 타이어 묶음 (지름 66, M2 나사로 horn에 단다 [기억: 검색 요약]). 그러면 속도가 11.1 V에서 0.196 m/s, 9.9 V에서 0.177 m/s까지만 나온다 (무부하). 프린터가 돌아오기 전에 차를 굴려야 할 때의 길이다.

### 1.4 caster는 앞에, skid는 뒤에

- 무게 중심이 축 앞 18.6 mm다 (배터리 182 g이 앞에 있다). 그래서 차는 두 바퀴와 **앞** caster로 선다. caster가 26%(168 g), 바퀴가 하나에 241 g을 받는다.
- 까닭: 바퀴에 무게가 많이 실려야 헛돌지 않고(odometry), 부딪히는 쪽이 앞이라 앞이 받쳐져 있어야 한다.
- 뒤 skid는 바닥에서 3 mm 떠 있고, 세게 앞으로 가속할 때 뒤로 넘어가는 것만 막는다. 뒤로 들리는 가속 한계가 3.9 m/s²이고 바퀴가 낼 수 있는 가속이 4.4 m/s² [가정: 마찰 0.6]라 skid가 없으면 넘어갈 수 있다. 펌웨어 가속 상한은 0.5 m/s²로 둔다 (0 → 0.2 m/s에 0.4 s).
- 급히 설 때 앞으로 숙이는 한계는 11.0 m/s²로 바퀴 접지력보다 커서 앞으로는 넘어가지 않는다.

### 1.5 카메라 높이와 방향, 회전 속도 상한

- Cam3660: OV3660, 초점 2.97 mm, 화각 "60°", 최대 30 fps, 초점 20 cm ~ ∞ [확인: CAM]. 센서를 1/5", 화소 1.4 µm로 보면 [가정] 가로 51.5°, 세로 39.8°, 대각 62.2°라 문서의 60°는 대각으로 읽었다. 실제 화각은 camera calibration에서 나온다.
- **높이 180 mm, 위로 10°.** 까닭: 집 바닥은 무늬가 적고 특징점은 가구와 벽에 있다. 위로 10°면 바닥은 1.03 m 앞부터 보이고 2 m 앞에서 높이 1.33 m까지 보인다 (0°는 0.50 m부터, 0.90 m까지. 20°는 바닥이 보이지 않는다). 가구 밑에 들어가지 않으므로 ([intent](intent.md)) 높이를 막는 것은 기둥의 떨림뿐이다. 카메라 보드가 5.2 g [확인: horibee design]이라 무게 중심은 거의 그대로다.
- 기둥에 0 / 10 / 20° 자리를 내어 실제 영상으로 고른다. 기둥은 따로 뽑는 부품이라 높이도 다시 뽑아 바꿀 수 있다.
- **회전 상한 30°/s (처음 값).** VGA 15 fps [확인: horibee design]에서 프레임 사이 2.0°(화면 폭의 3.9%)다. 노출 20 ms [가정]면 흐림 7.5 px, rolling shutter 읽기 50 ms [가정]면 기울어짐 18.6 px다. 60°/s면 각각 두 배다. 실제 영상으로 SLAM이 버티는 값을 찾아 올리거나 내린다.
- 30°/s는 바퀴 속도 ±39 mm/s다. 0.2 m/s로 가면서 돌 때 반지름은 0.38 m부터다. 제자리 90°에 3 s가 걸린다.
- 경로를 짜는 쪽의 규칙 둘: 제자리 회전은 parallax가 0이라 카메라 하나로는 거리를 셀 수 없다. 되도록 원호로 돈다. 제자리에서 돌 때 차가 쓸고 가는 반지름은 앞 범퍼 모서리까지 129 mm다 (지름 26 cm).
- 직진 0.2 m/s에서 프레임 사이 이동은 13 mm다.
- Cam3660의 쇠 받침은 S3Bat의 FPC antenna에서 떨어뜨려야 한다 [확인: CAM]. 카메라 받침 형상에서 지킨다.

### 1.6 차체의 큰 꼴과 붙이는 법

- **판 둘을 쌓는다.** 바닥 판(z 26 ~ 30)에 서보, 배터리, caster, skid, 범퍼가 붙고, 윗판(z 62 ~ 65)에 보드와 카메라 기둥이 붙는다. 까닭: 무거운 것은 아래, 손이 가는 것(스위치, USB, 점퍼)은 위. 판 하나로는 20 cm 안에 다 놓이지 않는다. 판마다 따로 뽑으니 고칠 때 그 판만 다시 뽑는다.
- horibot 설계 원칙을 따른다: 기본 공구만, 납땜·압착 없이, 볼트는 너트 홈으로, 서보는 끼워 맞춤이 아니라 나사로 [확인: horibot design.md].
- XL430: 바닥 판 위 받침에 얹고 몸통 옆·밑 구멍(Ø2.1, 깊이 4.0 [확인: X430D])에 나사로 죈다. 기본 구성에 M2.6 × 5 TAP 나사가 든다고 한다 [기억: 검색 요약]. 어느 구멍을 쓸지는 부품 형상에서 정한다.
- **XL430 선.** 눕힌 서보에서 커넥터는 윗면과 아랫면에 있다 (horn 쪽 끝에서 25 mm쯤, horn 반대쪽 가장자리 [확인: X430D를 눈으로 읽음]). 윗면 것을 쓴다. 서보 윗면(z 59.25)과 윗판 밑(z 62) 사이가 2.75 mm뿐이라, 커넥터 위의 윗판에 구멍(22 × 16 mm, x −25 ~ −3, y ±(26 ~ 42))을 낸다. EH 플러그(10 × 4 mm쯤 [기억])와 손끝이 들어가는 크기다. 선은 구멍으로 올라와 보드 좌우 변 옆을 지나 위에서 J_DXL_L, J_DXL_R에 꽂힌다. 구멍이 보드 변 바로 밑에 걸치므로 보드를 12 mm 받침으로 띄워 플러그와 선이 휠 자리를 준다. 가진 케이블 길이는 모른다 (기본 구성품은 180 mm [기억]). 이 길은 60 mm쯤이면 닿는다.
- caster: 바닥 판 밑 홈에 나사로. 홈 깊이로 높이를 맞춘다 (caster를 고른 뒤).
- 배터리: 바닥 판 위 칸에 눕히고 찍찍이 타이(가진 것)로 묶는다. 쓸 때마다 플러그를 꽂고 빼고, 충전할 때 쉽게 꺼낼 수 있는 칸으로 한다 (2.4).
- **배터리 플러그를 받는 소켓**: 윗판의 오른쪽 앞 모서리 위에 받침을 내어 고정한다. 꽂고 빼는 힘이 보드와 나사 단자에 걸리지 않게 차체가 받는다. J_PWR와 가까워 선도 짧다. 배터리 선이 10 cm [확인: LC]라 그 안에서 닿게 한다. 보드에 DC jack을 바로 두는 안도 있다 (2.9).
- 보드: 윗판의 12 mm 받침 넷에 M3 (구멍 자리는 2.11).
- 카메라 기둥: 윗판 앞쪽에 M3 둘 이상. S3Bat은 받침에 끼우고 작은 덮개로 누른다 (S3Bat에 나사 구멍이 있는지 미확인).

### 1.7 매트 가장자리

매트(높이 4 cm쯤)는 넘지 않는다 ([intent](intent.md)). 처리는 네 겹이다.

1. **범퍼.** 범퍼가 z 8 ~ 50이라 4 cm 매트 가장자리가 바퀴보다 먼저 범퍼에 닿는다. 스위치가 눌리면 펌웨어가 PC를 기다리지 않고 바로 서고 3 cm쯤 물러난 뒤 PC에 알린다.
2. **IMU 기울기.** 앞이 들려 기울기가 8°쯤을 넘으면 선다 (범퍼가 놓친 얇은 것에 올라탈 때).
3. **바퀴 부하.** XL430의 Present Load나 속도 오차가 한동안 크면 선다 (밀고 있는데 안 나갈 때). 값은 [주문 전 재기](stages.md#2-주문-전-재기)에서 잡는다.
4. **지도.** PC가 매트 구역을 지도에 금지 구역으로 둔다 (SLAM 쪽 일).

범퍼 스위치는 가진 기계식 limit switch 둘을 쓴다. 선이 달린 것인지, 납땜할 단자만 있는지는 미확인이다 (4).

## 2. 전기 전체 그림

### 2.1 보드 나누기와 블록

![전기 블록 그림](design/electrical-blocks.svg)

그림에서 선의 색은 전압이다: 빨강은 배터리 전압, 주황은 5 V, 초록은 3.3 V, 가는 파랑은 신호. 점이 있는 곳만 이어져 있고, 둥글게 넘어가는 선은 엇갈릴 뿐이다.

- **우리 보드 한 장**이 두뇌(WiFi, 바퀴 명령, 센서 읽기)와 몸(전원, XL430 통신, USB, IMU)을 맡는다. **카메라 보드는 산 것**(S3Bat + Cam3660)이고 5 V와 선 넷만 받는다. 까닭:
  - MCU는 ESP32-S3 module이다 (C6와 견준 것은 [0001](decisions/0001-mcu-and-assembly.md)). 카메라 보드(S3Bat)와 같은 칩이고, WiFi와 USB가 칩 안에 있고, module이 flash·crystal·antenna를 품어 RF 배선을 그리지 않는다 [확인: WR].
  - 전원 보드를 따로 떼지 않는다. 주문이 한 번이므로 보드를 나눠도 따로 먼저 켜 볼 수 없다. 나누는 이득(한 블록씩 켜 보기)은 점퍼로 얻는다 (2.10).
  - 우리 보드도 WiFi로 PC와 직접 말한다. 카메라 보드를 거치면 영상 보내는 CPU가 명령까지 맡아 늦어진다. 두 보드 사이 UART는 예비 길이다.
- **사람이 몰기** ([intent](intent.md)). 조이패드(가진 8BitDo Ultimate 2C)는 PC에 유선으로 꽂는다. PC가 읽어 속도 명령을 WiFi로 우리 보드에 보낸다. 스스로 다닐 때 PC가 보내는 것과 같은 명령이라 보드는 바뀌지 않는다. 첫 주행과 첫 지도 만들기는 이렇게 사람이 몬다.
- **스마트폰으로 몰기.** 우리 보드가 조종 화면을 웹페이지로 낸다. 영상은 PC가 켜져 있으면 PC가 받아 폰에도 보내고, 꺼져 있으면 폰이 카메라 보드에서 바로 받는다 (안). 집 WiFi가 없는 곳에서는 보드가 WiFi(SoftAP)를 만든다. PC와 조이패드를 먼저 만들고 스마트폰은 그다음이다. 보드는 그대로이고 펌웨어만 더한다.
- 조이패드를 보드에 바로 붙이지는 않는다: ESP32-S3는 Bluetooth Classic이 없고 BLE만 되는데 8BitDo 패드는 Classic으로 적혀 있다 [확인: BP. Ultimate 2C는 표에 없다].
- 회로도는 KiCad의 hierarchical sheet로 단계마다 한 장씩 그리고, 줄(net) 이름을 지금 정한다: `VIN`(fuse 앞), `VBAT_SW`(스위치 뒤), `DXL_VDD`, `5V`, `5V_SYS`, `3V3`, `GND`. 단계가 넘어가도 이름이 같으면 장끼리 이어진다.

### 2.2 전원 흐름

```
배터리 (DC 5.5 × 2.1 플러그) ─ 소켓 선 ─┐
가변 전원 (처음 켤 때) ─────────────────┴─ J_PWR (나사 단자, 둘 가운데 하나만 문다)
J_PWR ── VIN ── F1 (PTC) ── Q1·Q2 (P-MOSFET 둘) ── VBAT_SW
                             └ SW1 (작은 slide switch)가 gate를 연다
VBAT_SW ─┬─ Q3 (DXL_PWR_EN) ∥ JP5 ── DXL_VDD ── J_DXL_L·R·3 (바퀴)
         ├─ 전압 나누기 ── ADC (VBAT_SENSE)
         └─ JP1 ── 5 V buck ── 5V ─┬─ JP4 ── J_CAM (카메라 보드 5VIN)
                                   ├─ DXL buffer, J_EXP
                                   └─ JP2 ── D1 ─┐
                              USB VBUS ── D2 ────┴─ 5V_SYS ── 3.3 V LDO ── JP3 ── 3V3
3V3: ESP32-S3 module, IMU, 받기 buffer, J_I2C, LED
```

- **전원 입력은 나사 단자 하나(J_PWR)다.** 배터리 선도 가변 전원 선도 여기에 문다. 단자가 하나라 둘을 한꺼번에 이을 수 없다 (2.9).
- **F1: 저절로 돌아오는 PTC fuse.** 끊어지는 fuse는 갈려면 납땜해야 한다.
- **Q1·Q2: P-MOSFET 둘을 마주 붙인다.** 하나는 거꾸로 문 전원을 막고(나사 단자는 극성을 손으로 맞춘다), 하나는 스위치다. 작은 slide switch(SW1)는 gate만 움직이므로 큰 전류가 스위치를 지나지 않는다 (보드용 작은 스위치는 수백 mA급이다 [기억]). gate에 RC를 달아 천천히 켜서 켤 때 캐패시터로 몰리는 전류를 줄인다. 캐패시터는 모두 스위치 뒤에 두고, 배터리는 스위치를 끈 채로 꽂는다 (꽂을 때 불꽃이 튀지 않는다).
- **Q3: 바퀴 전원 스위치.** 켜질 때는 꺼져 있고(pull-down) 펌웨어가 켠다. ROBOTIS의 OpenRB-150과 OpenCR도 이렇게 한다 [확인: RB, CR]. 까닭: 켤 때 바퀴가 움찔하지 않고, 펌웨어가 바퀴 전원을 끊을 수 있고, 처음 켤 때 바퀴 없이 나머지를 먼저 본다. JP5를 꽂으면 Q3를 건너뛴다 (Q3 회로가 틀렸을 때의 예비 길).
- **바퀴는 배터리 전압을 그대로 받는다.** XL430 입력은 6.5 ~ 12.0 V, 권장 11.1 V다 [확인: X430]. 3S 만충 12.6 V는 이 범위를 0.6 V 넘는다. 그래도 그대로 쓰기로 한 까닭: ROBOTIS가 TurtleBot3 Burger에서 XL430-W250과 같은 11.1 V 1800 mAh LiPo를 쓰고 [확인: TB3], 서보의 Max Voltage Limit 기본값이 14.0 V다 [확인: X430]. 전압을 낮추는 부품을 넣으면 큰 전류가 지나는 부품이 하나 더 는다. 남는 위험: 만충 직후 얼마 동안 사양 표의 범위 밖이다.
- **5 V는 buck으로** 만든다 (배터리 9.0 ~ 12.6 V → 5 V). LDO로 내리면 절반 넘게 열이 된다.
- **3.3 V는 5 V에서 LDO로** 만든다. LDO 앞에서 USB VBUS와 5 V를 diode 둘로 합친다 (`5V_SYS`). 까닭: 배터리 없이 USB만 꽂아도 펌웨어를 올릴 수 있고, 둘 다 꽂아도 PC 포트로 전류가 거꾸로 가지 않는다. USB는 3.3 V 쪽만 먹인다 (카메라와 바퀴는 USB로 켜지 않는다: PC 포트 보호).
- diode 뒤가 4.55 V쯤이라 LDO의 dropout이 1.25 V보다 작아야 한다. AMS1117(dropout 1.1 ~ 1.3 V [기억])은 빠듯해서 쓰지 않는다.

### 2.3 전류 예산

값은 calc.py 4. [가정]은 [주문 전 재기](stages.md#2-주문-전-재기)에서 잰 값으로 바꾼다.

| 줄 | 쓰는 것 | 평소 | 최대 | 근거 |
| --- | --- | --- | --- | --- |
| DXL_VDD | XL430 하나 | 0.15 A [가정] | 1.47 A | standby 52 mA, 멈춤 9.0 V 1.0 A / 11.1 V 1.3 A / 12.0 V 1.4 A [확인: X430]. 최대는 12.6 V로 늘린 값 [가정] |
| DXL_VDD | 둘 | 0.30 A | 2.94 A | 둘 다 멈춤 |
| 5V | 카메라 보드 (J_CAM) | 0.20 A [가정] | 0.44 A | 최대는 S3Bat 회로도의 3V3 "600 mA MAX" [확인: S3B-S]를 5 V 쪽으로 옮긴 셈 (효율 0.9 [가정]) |
| 5V | 3.3 V LDO로 | 0.15 A [가정] | 0.60 A | module: RX 95 mA, TX 꼭대기 355 mA, 공급 0.5 A 이상 [확인: WR] |
| 5V | DXL buffer, pull-up | 0.005 A [가정] | 0.01 A | |
| 5V | 나중 센서 몫 (J_EXP) | 0 | 0.20 A | 정한 여유 |
| **5V 합** | | **0.35 A** | **1.25 A** | |
| buck 입력 | | 0.18 A (11.1 V) | 0.79 A (9.0 V) | 효율 0.90 / 0.88 [가정] |
| **배터리** | | **0.48 A (5.3 W)** | **3.73 A** | 최대 = 둘 다 멈춤 + 전자 부품 최대. 바퀴 하나만 멈추면 2.41 A |

견줌: TurtleBot3 Burger(Raspberry Pi + LiDAR)가 19.98 Wh로 2 h 30 m, 곧 8.0 W다 [확인: TB3]. 우리 차의 평소 5.3 W는 Pi와 LiDAR가 없는 만큼 작다.

### 2.4 배터리, 다니는 시간, 충전

배터리는 Coms LC3094, 충전기는 Coms IB703이다. 견준 것과 까닭은 [0002](decisions/0002-battery.md)에 있다.

- LC3094: 11.1 V 2600 mAh(28.9 Wh), 75 × 60 × 19 mm, 포장까지 182 g, 선 10 cm. DC 5.5 × 2.1 플러그(내보내기)와 소켓(충전)이 T자로 달렸고 둘을 한꺼번에 쓰지 못한다 [확인: LC].
- **다니는 시간** (80%만 쓴다고 보고 23.1 Wh): 평소 5.3 W에 4.4 h. 무겁게 잡은 12.2 W(바퀴 0.4 A씩, 5 V 0.6 A)에 1.9 h. 요구 0.5 h를 못 채우려면 평균 46 W를 넘어야 하는데, 두 바퀴가 내내 멈춰 있어도 33 W다.
- **내는 전류는 2.6 A까지다** [확인: LC]. 바퀴 하나 멈춤 2.41 A는 그 안이고, 둘 다 멈추고 5 V 줄도 최대인 3.73 A는 넘는다. 그래서 펌웨어가 모터 출력을 묶는다. 속도 모드에서도 Goal PWM(주소 100)이 모터 출력의 위 한계이고 달리는 중에 바꿀 수 있다 [확인: X430]. 묶는 값은 배터리 전압에 따라 정한다 (calc.py 4):

  | 배터리 전압 | 0.2 m/s에 드는 PWM 몫 (무부하) | 둘 다 멈춰도 2.6 A를 넘지 않는 위 한계 |
  | --- | --- | --- |
  | 9.0 V | 90% | 91 ~ 95% |
  | 9.9 V | 83% | 84 ~ 92% |
  | 11.1 V | 75% | 77 ~ 88% |
  | 12.6 V | 67% | 69 ~ 83% |

  위 한계의 앞 수는 배터리 전류가 PWM 몫에 비례한다고 나쁘게 본 것이고, 뒤 수는 이상적인 PWM 구동처럼 제곱에 비례한다고 본 것이다 [가정]. 나쁘게 보면 여유가 1 ~ 2%뿐이라 실제 관계를 [주문 전 재기](stages.md#2-주문-전-재기)에서 잰다.
- 배터리의 보호 회로는 전지마다 4.0 A에서 끊는다 [확인: LC]. 3.73 A에서는 끊지 않으므로 여기에 기대지 않는다. 바퀴가 막힌 채 밀고 있으면 펌웨어가 세우고 (1.7의 3), 그래도 오래가면 XL430이 overload로 스스로 꺼진다 (Shutdown 기본값 [확인: X430]).
- **쓸 때만 꽂는다.** SW1을 끄는 것으로 끝내지 않는다. 같은 3S 리튬 팩을 파는 ROBOTIS의 주의 글이 그렇게 적는다: "충전지를 사용하지 않을 시 충전지를 제어기에 연결해 두면 안됩니다", "충전지가 제어기에 연결된 상태에서 충전하면 안됩니다", "오랫동안 사용하지 않을 시에도 50% 이상 충전된 상태로 보관합니다" [확인: RSHOP]. 쓰는 차례는: 배터리 플러그를 꽂는다 → SW1을 켠다 → 쓴다 → SW1을 끈다 → 플러그를 뺀다.
- **충전은 보드 밖에서** 한다. 차에서 뺀 플러그 옆의 충전 소켓에 IB703(DC 12.6 V 2 A)을 꽂는다. 다른 어댑터로는 충전하지 않는다 ([0002](decisions/0002-battery.md)).
- 펌웨어의 배터리 값 (바꿀 수 있다): 10.5 V(셀당 3.5 V)에서 알리고, 9.9 V(셀당 3.3 V)에서 서서 끄라고 알린다. 9.9 V에서도 0.2 m/s는 무부하의 83%다.
- 배터리 전압은 전압 나누기(예: 100 kΩ / 22 kΩ → 12.6 V가 2.27 V)와 0.1 µF로 ADC1 핀에 넣는다 [확인: HDG가 ADC1과 0.1 µF를 권한다]. 처음 켤 때 멀티미터 값과 맞춰 보정한다.

### 2.5 fuse와 변환기 등급

| 부품 | 등급 | 까닭 |
| --- | --- | --- |
| F1 (PTC) | hold 3 A쯤, trip 6 A쯤, 16 V 넘는 것 | 바퀴 하나 멈춤 2.41 A에서 끊기지 않는다. 배터리로 쓸 때 합선은 배터리의 보호 회로(4.0 A)가 먼저 끊고, F1은 보호 회로가 없는 가변 전원(10 A까지)으로 켤 때와 보호 회로가 듣지 않을 때를 맡는다. 둘 다 멈춘 3.73 A가 오래가면 끊길 수 있는데 그것은 고장 상태다. 그 전에 XL430이 overload로 스스로 꺼진다 (Shutdown 기본값 [확인: X430]) |
| Q1, Q2, Q3 (P-MOSFET) | 30 V 넘고, gate 4.5 V에서 켜진 저항 20 mΩ 안쪽, gate–source 한계 ±20 V | 3.73 A에서 하나에 0.28 W. SOT-23급 작은 것(50 mΩ쯤 [기억])은 0.7 W로 뜨겁다. gate에 배터리 전압(12.6 V)이 그대로 걸린다 |
| 5 V buck | 입력 최대 24 V 넘고, 2 A급 | 최대 1.25 A가 62%. 입력은 전원을 꽂을 때 튀는 전압을 보고 넉넉히 [기억: 세라믹 캐패시터에 전원을 꽂으면 두 배 가까이 튈 수 있다]. 후보: TPS54202 계열 (4.5 ~ 28 V, 2 A, SOT-23-6 [기억: 검색 요약]) |
| 3.3 V LDO | 0.6 A 넘고, dropout 0.5 V 안쪽, 열을 뺄 수 있는 package | 평소 0.19 W, TX 꼭대기 0.46 W. SOT-23-5보다 SOT-223이나 SOT-89 쪽 |
| 선 폭 (1 oz, 10 K 오름 어림) | 배터리 줄 1.9 mm 넘게, 바퀴 전원 1.4 mm 넘게, 5 V 0.5 mm 넘게 | IPC-2221 식 (calc.py 6). 단계 7에서 KiCad 계산기로 다시 센다 |

부품 번호는 단계에서 JLCPCB 재고를 보고 고른다. 여기서는 등급만 정한다.

### 2.6 MCU module과 핀 계획

- **기본: ESP32-S3-WROOM-1** (18 × 25.5 × 3.1 mm, PCB antenna, dual-core 240 MHz, GPIO 36개 [확인: WR]).
- **이 module은 JLCPCB에서 "Standard Only"다** (N16R8 = C2913202, Extended, X-ray 검사 필요 [확인: JLC-P]). 다른 S3 module도 그렇다 ([0001](decisions/0001-mcu-and-assembly.md)). 그래서 조립은 Standard PCBA이고 보드 크기와 값이 거기에 맞춰진다 (2.11, [bom](bom.md)).
- flash·PSRAM 크기는 단계 4에서 재고로 고른다. 이 보드는 영상을 다루지 않아 PSRAM이 없어도 되지만, 2026-12-22 재고는 N16R8만 넉넉했다 (N4·N8·N8R8은 0 ~ 8개). 핀 계획이 GPIO35 ~ 37을 쓰지 않으므로 octal PSRAM 판(R8)이 그대로 맞는다 [확인: WR]. R16V 판은 GPIO47·48이 1.8 V라 고르지 않는다 [확인: WR].
- 펌웨어 올리기와 log는 칩 안의 USB-Serial-JTAG(GPIO19·20)으로 한다. USB-UART 칩이 없어도 된다. UART0(GPIO43·44)는 핀 줄 J_DBG로 빼 둔다 (USB가 틀렸을 때의 예비 길).

| GPIO | 줄 이름 | 쓰임 | 비고 |
| --- | --- | --- | --- |
| EN | EN | reset 버튼, RC 10 kΩ / 1 µF | [확인: HDG] |
| 0 | BOOT | boot 버튼 | strapping (안에 pull-up) [확인: HDG] |
| 1 | VBAT_SENSE | 배터리 전압 | ADC1_CH0 |
| 2 | 5V_SENSE | 5 V 줄 전압 (배터리로 켜졌는지 USB만인지) | ADC1_CH1 |
| 3 | (비움) | test pad만 | strapping (JTAG 고르기) |
| 4 ~ 7 | EXP0 ~ EXP3 | J_EXP: 나중 센서 (바닥 센서 등) | ADC1_CH3 ~ 6 |
| 8, 9 | I2C_SDA, I2C_SCL | J_I2C (Qwiic) | pull-up을 보드에 둔다 |
| 10, 11, 12, 13 | IMU_CS, MOSI, SCK, MISO | IMU (SPI) | FSPI 자리 [확인: WR] |
| 14 | IMU_INT | IMU data-ready | |
| 15, 16 | BUMP_L, BUMP_R | 범퍼 스위치 (누르면 GND) | pull-up |
| 17, 18 | DXL_TXD, DXL_RXD | XL430 UART | UART1 기본 자리 [확인: WR] |
| 19, 20 | USB_D−, USB_D+ | USB-C | |
| 21 | DXL_TX_EN | half-duplex 방향 | pull-down (켜질 때 받기) |
| 35, 36, 37 | (비움) | | octal PSRAM 판에서 못 쓴다 |
| 38 | DXL_PWR_EN | Q3 켜기 | pull-down (켜질 때 꺼짐) |
| 39 | CAM_SYNC | 카메라 보드 → 우리 보드, frame마다 | 입력 |
| 40, 41 | CAM_RX, CAM_TX | 카메라 보드와 UART | |
| 42 | CAM_WAKE | 카메라 보드 깨우기 (예비) | S3Bat의 PY_G4_WAKE로 |
| 43, 44 | U0TXD, U0RXD | J_DBG | TX에 직렬 499 Ω [확인: HDG] |
| 45, 46 | (비움) | | strapping [확인: HDG] |
| 47 | LED_STATUS | 상태 LED | |
| 48 | USER_BTN | 버튼 | |

- 쓰는 GPIO는 30개다 (EN은 빼고 셈).
- strapping pin(0, 3, 45, 46)에는 BOOT 버튼 말고 아무것도 달지 않는다 [확인: HDG].
- 켜질 때 GPIO1 ~ 20에 짧은 신호가 튄다 [확인: HDG]. 그래서 힘을 움직이는 출력 둘(DXL_TX_EN, DXL_PWR_EN)은 튀지 않는 핀(21, 38)에 두고 pull-down을 단다.
- 나중 것은 J_EXP 넷과 I2C, 빈 DXL 자리로 받는다 (2.12).

### 2.7 신호 전압

| 신호 | 전압 | 처리 |
| --- | --- | --- |
| XL430 DATA | 5 V logic, half-duplex, 8N1 [확인: X430] | 아래 |
| IMU | 3.3 V | SPI 직결 |
| 카메라 보드와 SYNC, UART, WAKE | 양쪽 3.3 V (같은 ESP32-S3) | 줄마다 직렬 저항 (330 Ω ~ 1 kΩ): 한쪽만 켜져 있을 때 신호선으로 전원이 넘어가는 것을 줄인다 |
| 범퍼, 버튼 | 3.3 V pull-up, 누르면 GND | |
| USB | D+·D−에 직렬 저항 자리 (0 ~ 33 Ω), ESD 보호, CC에 5.1 kΩ 둘 | [확인: HDG가 직렬 저항 자리와 ESD를 권한다]. CC 5.1 kΩ은 [기억] |
| 배터리 전압 | 나눠서 3.3 V 아래 | 2.4 |

**XL430 DATA.** e-manual은 "5 V나 5 V tolerant MCU가 아니면 level shifter를 쓰라"고 한다 [확인: X430]. ESP32-S3는 3.3 V다. ROBOTIS OpenRB-150(3.3 V MCU)의 회로 [확인: RB-S]를 따른다.

- 보내기: 3-state buffer(…126)를 **5 V로** 먹이고 출력을 DATA에 잇는다. enable = DXL_TX_EN.
- 받기: 3-state buffer(…125)를 **3.3 V로** 먹이고 입력을 DATA에 잇는다. 입력이 5 V를 견디는 계열(LVC)을 쓴다. enable은 DXL_TX_EN의 반대라 보내는 동안 제 말을 듣지 않는다.
- DATA는 10 kΩ으로 5 V에 pull-up하고, 직렬 47 Ω을 둔다.
- OpenRB-150과 다른 곳 하나: 보내기 buffer를 74LVC1G126 대신 **74AHCT1G126**으로 한다. 5 V로 먹인 LVC는 입력 high 기준이 3.5 V쯤(0.7 × VCC)이라 3.3 V 신호가 사양에 못 미치고, AHCT는 2.0 V다 [기억: 단계 5에서 datasheet와 맞댄다]. ROBOTIS 보드는 LVC로 돌아가지만 사양 안으로 넣는 쪽을 골랐다.
- 방향 바꾸기는 MCU가 DXL_TX_EN으로 한다 (UART의 RS485 방식에서 RTS가 이 일을 한다 [기억]). OpenRB-150의 자동 방향 회로(one-shot)는 넣지 않는다: 부품이 늘고 배울 것이 흐려진다.
- 통신 속도는 출고값 57,600 bps에서 1 Mbps로 올린다 (XL430은 4.5 Mbps까지 [확인: X430]). Return Delay Time 출고값 500 µs [확인: X430]도 줄인다.
- "전원이 들어온 채로 DYNAMIXEL 케이블을 꽂거나 빼지 말 것" [확인: X430]. Q3로 끄고 꽂는다.

### 2.8 영상과 바퀴·IMU 값의 시각 맞추기: 선이 필요하다

- 까닭: 카메라 하나로는 크기(scale)를 알 수 없고 바퀴 값이 그것을 준다 (VINS on Wheels [확인: VINS]). 그러려면 "이 frame을 찍은 때의 바퀴 값"을 알아야 한다. 두 보드는 시계가 다르고 WiFi는 도착 시각이 흔들린다.
- 셈: 30°/s로 돌 때 시각이 10 ms 어긋나면 화면에서 3.7 px, 1 ms면 0.37 px다. WiFi 도착 시각만으로는 10 ms 안팎이 흔들린다 [가정].
- **정한 것:** 카메라 보드가 frame마다 `CAM_SYNC` 선을 뒤집는다. 우리 보드는 그 모서리의 시각을 제 시계로 잡는다 (바퀴 값과 IMU 값에 찍는 것과 같은 시계). 우리 보드가 PC에 (frame 번호, 그 시각)을 바퀴·IMU 값과 함께 보낸다. 카메라 보드는 영상에 frame 번호만 붙인다. PC는 번호로 짝을 맞춘다.
- UART 한 쌍(`CAM_RX`, `CAM_TX`)은 frame 번호를 맞추고 처음 시작을 알리는 데 쓴다. 우리 보드의 WiFi가 틀렸을 때 카메라 보드를 거쳐 PC와 말하는 예비 길이기도 하다.
- 카메라 보드 쪽 핀: J5의 G8, G9, G10이 카메라가 쓰지 않는 핀이다 [확인: horibee design, CAM]. G8·G9는 UART, G10은 SYNC.
- frame의 어느 순간(노출 시작인지 끝인지)에 선이 뒤집히는지, 펌웨어가 얼마나 늦게 뒤집는지는 재야 안다. 방법: 우리 보드의 LED를 정해진 시각에 켜고 카메라가 그 LED를 찍게 해 어긋남을 잰다 (펌웨어 단계의 일).
- 바퀴 값은 XL430의 Present Position(4096 pulse/rev)을 두 서보에서 한꺼번에 읽는다 (Sync Read). velocity mode에서 Present Position이 한 바퀴를 넘어 계속 쌓이는지는 [주문 전 재기](stages.md#2-주문-전-재기)에서 본다. 쌓이지 않으면 펌웨어가 넘어감을 센다.

### 2.9 커넥터

납땜과 압착을 피하므로 ([intent](intent.md)) 모두 다 만든 선이나 나사 단자로 잇는다.

| 이름 | 종류 | 핀 | 자리 | 선 |
| --- | --- | --- | --- | --- |
| J_PWR | 나사 단자 2P (5.08 mm) | +, − | 앞 오른쪽 | 평소: DC 5.5 × 2.1 소켓이 달린 선. 처음 켤 때: 가진 18 AWG 선과 바나나 플러그로 가변 전원에 |
| J_DXL_L, J_DXL_R | JST B3B-EH-A [확인: X430]. JLCPCB C160259, through-hole, "Economic and Standard" [확인: JLC-P] | 1 GND, 2 VDD, 3 DATA | 왼쪽 변, 오른쪽 변 | 가진 XL430 3핀 케이블 |
| J_DXL3 | 같은 것 | 같다 | 보드 안쪽 | 빈 자리 |
| J_CAM | 핀 줄 1 × 6 (2.54 mm) | 5V, GND, SYNC, RX, TX, WAKE | 앞 변 | 양쪽 암 점퍼선 (2.54 mm). S3Bat DIP은 2.54 mm 핀이 박혀 온다 [확인: horibee bom] |
| J_USB | USB-C (USB 2.0) | | 뒤 변 | USB-C 케이블 |
| J_DBG | 핀 줄 1 × 4 | GND, TX, RX, 3V3 | module 앞 | 예비 |
| J_I2C | JST-SH 4P 1.0 mm (Qwiic 차례) | GND, 3V3, SDA, SCL | 뒤 오른쪽 | Qwiic 선 |
| J_EXP | 핀 줄 2 × 4 | 5V, 3V3, GND × 2, EXP0 ~ 3 | 뒤쪽 | 점퍼선 |
| J_BUMP | 핀 줄 1 × 4 | L, GND, R, GND | 앞 변 | 스위치 선 |

**배터리를 잇는 길은 단계 1에서 정한다.** 배터리 쪽은 DC 5.5 × 2.1 플러그다 (2.4).

| 길 | 좋은 점 | 나쁜 점 |
| --- | --- | --- |
| **A. 나사 단자 + DC 소켓 선, 소켓은 차체에 고정 (지금 그림)** | 나사 단자는 흔한 부품이라 footprint가 틀릴 여지가 작다. 가변 전원도 같은 단자에 물어 전원 입력이 하나다. 꽂고 빼는 힘을 차체가 받는다 | 선을 나사로 무는 일이 있다. 극성을 손으로 맞춘다 (틀려도 Q1이 막는다). 선과 소켓의 전류 등급을 봐야 한다 |
| B. 보드에 DC jack + 나사 단자 (가변 전원용) | 배터리를 보드에 바로 꽂는다. 선과 받침이 없다 | 꽂고 빼는 힘이 보드에 걸린다. jack의 전류 등급과 footprint를 봐야 한다. 전원 입력이 둘이라 한꺼번에 이으면 안 된다 |

- 처음 켤 때는 가변 전원 선을 물고, 다 본 뒤 배터리로 바꾼다. 둘을 함께 잇지 않는다.
- 배터리 플러그의 극성은 미확인이다 (4). 잇기 전에 멀티미터로 본다.
- silkscreen에 +와 −를 크게 쓴다.

**바퀴는 커넥터 하나에 서보 하나, 좌우 변에 하나씩.**

- XL430은 뒤로 이어 달 수 있지만(daisy chain) 그러면 커넥터 한 핀에 두 서보의 전류(최대 2.94 A)가 지난다. JST EH는 핀당 3 A급이다 [기억].
- J_DXL_L은 왼쪽 변, J_DXL_R은 오른쪽 변에 둔다. 서보의 선이 윗판 구멍으로 올라와 바로 옆 변에 꽂힌다 (1.6). 둘을 한 변에 모으면 반대쪽 서보의 선이 보드 밑이나 위를 가로질러야 한다. 나누면 `DXL_VDD`와 `DXL_DATA`가 보드를 가로지르는데, 그것은 보드 위의 선이라 묶어 둘 것이 없다.
- XL430 케이블 방향: 커넥터가 한 방향으로만 들어간다. footprint의 1번 핀(GND) 자리를 서보의 커넥터와 맞대 본다 ([주문 전 검증](stages.md#3-주문-전-검증)).

**J_CAM의 핀 차례.** 5 V 옆은 GND다. 한 칸 밀려 꽂아도 5 V가 3.3 V 신호 핀에 바로 닿지 않는다. silkscreen에 핀 이름을 쓴다. S3Bat 쪽은 5VIN 옆이 3V3라 [확인: horibee design] 꽂기 전에 멀티미터로 본다 ([처음 켜는 순서](stages.md#4-처음-켜는-순서-bring-up)).

### 2.10 점퍼와 test point (처음 켤 때 한 단계씩)

| 점퍼 | 사이 | 지나는 최대 전류 | 평소 |
| --- | --- | --- | --- |
| JP1 | VBAT_SW → buck 입력 | 0.79 A | 꽂음 |
| JP2 | 5V → D1 (LDO 쪽) | 0.60 A | 꽂음 |
| JP3 | LDO 출력 → 3V3 | 0.60 A | 꽂음 |
| JP4 | 5V → J_CAM | 0.44 A | 꽂음 |
| JP5 (2 × 2, shunt 둘) | VBAT_SW → DXL_VDD (Q3 건너뛰기) | 2.94 A | **비움** |

- 점퍼는 2.54 mm 핀 줄 + shunt(손으로 꽂는 뚜껑)다. JLCPCB가 through-hole 부품을 조립하고(Economic과 Standard 모두 [확인: JLC-A]) 2.54 mm 핀 줄이 부품 목록에 있다 [확인: JLC-P]. shunt는 조립해 주지 않으므로 따로 산다 ([bom](bom.md)).
- 가장 큰 전류가 지나는 배터리 줄(F1, Q1, Q2)에는 점퍼를 두지 않는다. shunt는 3 A급이다 [기억].
- 점퍼 자리는 전류를 재는 자리이기도 하다. shunt를 빼고 멀티미터를 전류 모드로 사이에 넣는다.
- 점퍼는 예비 길이기도 하다. buck이 틀리면 JP1을 빼고 5V 핀에 밖의 5 V를 넣는다. LDO가 틀리면 JP3를 빼고 3V3 핀에 밖의 3.3 V를 넣는다.
- test point는 핀으로 낸다 (멀티미터 탐침을 대기 쉽다): `GND`(둘 넘게, 보드 양 끝), `VIN`, `VBAT_SW`, `5V`, `5V_SYS`, `3V3`, `DXL_VDD`, `DXL_DATA`. 탐침이 옆 핀과 닿지 않게 전원 핀 사이를 한 칸씩 비운다.

### 2.11 보드 크기, 층, JLCPCB 조건

![보드 자리 그림](design/board-floorplan.svg)

- **80 × 70 mm, 2층, 1.6 mm, 부품은 윗면만.** 까닭: Standard PCBA는 한 장이 70 × 70 mm부터다 [확인: JLC-A]. 80 × 70은 윗판(120 × 145) 뒤쪽 절반에 놓인다. Standard는 두 면 조립도 받지만 한 면만 쓴다 (두 면이면 setup과 stencil 값이 두 배다 [확인: JLC-F]). 2층이면 아랫면을 거의 통째로 GND로 둘 수 있고 이 보드의 신호(UART 1 Mbps, SPI, USB full speed)는 그것으로 충분하다.
- **edge rail과 fiducial.** Standard PCBA에는 둘 다 "Necessary"다 [확인: JLC-A]. rail은 **좌우 변**(80 mm 변)에 5 mm씩 대고 조립 뒤 떼어 낸다. fiducial은 셋을 둔다. rail을 JLCPCB가 넣어 주는지 우리가 그려야 하는지, 어느 변에 대는지는 주문 화면에서 본다 (4). 단계 7에서 정한다.
- **module은 뒤 왼쪽 모서리**에 두고 antenna(6 mm)가 **뒤 변** 밖으로 나오게 한다. Espressif는 module의 antenna를 base board 밖에 두고 feed point를 보드 가장자리 가까이 두라고 한다 [확인: HDG-L]. 뒤 변에는 rail이 없어 antenna가 rail과 겹치지 않는다 (좌우 변 밖으로 내면 겹친다).
- antenna 둘레 15 mm에는 module 말고 쇠붙이(나사, 커넥터)와 선을 두지 않는다. Espressif의 15 mm는 제품 껍데기와의 거리에 대한 권고다 [확인: HDG-L]. 여기서는 그 값을 나사와 선에도 적용했다. 윗판은 PLA라 antenna 밑에 쇠가 없다.
- 구멍: M3 넷. 보드 좌표(u: 뒤 → 앞 0 ~ 80, v: 오른쪽 → 왼쪽 0 ~ 70)로 (4, 4), (76, 4), (76, 66), (34, 66). 뒤 왼쪽 모서리에는 module이 있어 구멍을 (34, 66)으로 옮겼다.
- **전원은 앞 오른쪽에 모은다** (J_PWR, F1, Q1·Q2, buck). 배터리 플러그를 받는 소켓이 바로 앞 오른쪽 윗판 위에, 배터리가 그 밑에 있고, antenna와 IMU에서 가장 멀다.
- 뒤 변에는 손이 가는 것: USB-C, SW1, LED. USB-C는 antenna에서 20 mm 떨어진 자리에 둔다.
- 좌우 변에 J_DXL_L과 J_DXL_R (u 50 ~ 60: 서보 플러그가 올라오는 윗판 구멍 바로 옆), 그 사이 가운데에 DXL buffer와 Q3. 앞 변에 J_CAM (카메라 기둥 쪽).
- rail을 떼는 좌우 변에는 변 밖으로 나오는 부품을 두지 않는다 (J_DXL은 곧게 선 커넥터라 보드 안에 있다).
- IMU는 보드 가운데쯤, buck의 inductor에서 멀리.
- 그림은 배치의 안이다. 단계 7에서 footprint의 실제 크기로 굳힌다.

JLCPCB 조건 [확인: JLC-C, JLC-A, JLC-F]:

| 항목 | JLCPCB | 우리가 쓸 값 |
| --- | --- | --- |
| 선 폭 / 사이 (2층, 1 oz) | 0.10 / 0.10 mm부터 | 0.2 / 0.2 mm 넘게 |
| via 구멍 / 지름 | 0.15 / 0.25 mm부터 | 0.4 / 0.8 mm |
| 구리 ~ 보드 가장자리 | 0.2 mm부터 | 0.3 mm 넘게 |
| silkscreen 글자 | 높이 1.0 mm, 선 0.15 mm부터 | 그대로 |
| Standard PCBA | 한 장 70 × 70 ~ 460 × 500 mm, 2장부터, 한 면·두 면, edge rail과 fiducial 필요, 4일 넘게, 가장 작은 부품 01005 | 80 × 70, 한 면, 0603 넘는 부품으로 (눈으로 보기 쉽다) |
| Standard 값 | setup $25.56 (한 면), stencil $8.21, **SMT 부품 한 종류마다 $1.53 (Basic·Extended 가리지 않음)**, SMT $0.0016/joint, 손 납땜 $0.0164/joint + $3.58, X-ray $1.64/개, 포장 장마다 $0.50쯤, Confirm Parts Placement $0.45, fixture가 들면 둘에 $16.42 | 부품 종류를 줄인다 (가까운 값의 저항·캐패시터를 같은 값으로) |

한계보다 넉넉한 값을 쓰는 까닭: 값이 같고, 눈으로 보기 쉽고, 만들 때 틀어질 여지가 준다.

### 2.12 나중 센서를 위한 여유

- **J_EXP:** ADC가 되는 GPIO 넷(4 ~ 7) + 5 V + 3.3 V + GND. 바닥 센서(반사형 적외선 센서가 보통 analog 출력이다)를 넷까지 받는다. 바닥 판 앞쪽에 센서를 달 구멍 자리를 남긴다 (부품 형상에서).
- **J_I2C (Qwiic):** 거리 센서(ToF) 같은 I2C 부품. IMU가 틀렸을 때 밖의 IMU 보드를 꽂는 예비 길이기도 하다.
- **J_DXL3:** 셋째 DYNAMIXEL (가진 XL430 하나가 남는다).
- **J_BUMP:** 범퍼 스위치 둘 (첫 보드부터 쓴다).
- 5 V 줄에 0.2 A를 남겨 두었다 (2.3).
- 바닥 센서는 첫 보드에 넣지 않는다 (다니는 범위에 떨어질 곳이 없는 것 같다, [intent](intent.md)).

### 2.13 명령이 끊기면 선다

WiFi가 mesh AP를 갈아탈 때 끊길 수 있다. 세 겹으로 막는다.

1. 우리 보드 펌웨어: PC 명령이 0.5 s쯤 없으면 속도 0.
2. XL430의 Bus Watchdog(주소 98, 20 ms 단위 [확인: X430]): 우리 보드가 멈춰 말이 끊기면 서보가 스스로 선다.
3. Q3: 켜질 때 바퀴 전원이 꺼져 있고 펌웨어가 준비된 뒤에 켠다.

## 3. 정한 것이 기대는 가정

틀리면 설계가 바뀌는 것만 적는다.

| 가정 | 틀리면 |
| --- | --- |
| XL430 무부하 속도가 9.0 ~ 12.6 V에서 직선 | 낮은 전압에서 0.2 m/s가 안 나오면 속도를 낮추거나 바퀴를 키운다 |
| S3Bat이 배터리 없이 5VIN만으로 돈다 | 카메라 보드에 작은 배터리를 달거나 전원 길을 바꾼다 |
| S3Bat의 G8·G9·G10이 비어 있다 | SYNC와 UART 핀을 바꾼다 (J_CAM은 그대로) |
| JLCPCB가 2.54 mm 핀 줄과 나사 단자를 조립한다 (JST EH는 확인했다) | 조립하지 않는 것이 있으면 그 부품만 손으로 납땜해야 한다 (납땜을 피하는 것과 부딪힌다. 주문 전에 부품마다 확인한다) |
| edge rail을 좌우 변에 댈 수 있고, antenna가 뒤 변 밖으로 나와도 조립된다 | module을 보드 안으로 6 mm 들이고 antenna 밑의 기판을 파낸다 [확인: HDG-L이 이 길도 적는다] |
| 서보 플러그와 선이 윗판 구멍과 12 mm 받침 사이로 지나간다 | 받침을 더 높이거나 구멍을 키운다 (차체만 바뀐다) |
| Goal PWM으로 묶으면 둘 다 멈춰도 배터리 전류가 2.6 A 안이다 | 8 A까지 내는 팩으로 바꾼다 ([0002](decisions/0002-battery.md)) |
| DC 소켓 선이 2.6 A를 견디고 나사 단자에 물린다 | 보드에 DC jack을 둔다 (2.9) |
| PLA 바퀴 + O-ring이 미끄러지지 않는다 | TurtleBot3 바퀴를 산다 (속도가 내려간다) |

## 4. 확인하지 못한 것

**배터리와 충전기**
- LC3094: 플러그의 극성, 셋을 묶은 팩의 인증(전지의 KC만 확인했다), 보호 회로가 끊은 뒤 되살리는 법.
- PWM 몫과 배터리 전류의 관계 (2.4의 표는 셈이다).
- DC 소켓 선이나 DC jack의 전류 등급과 파는 물건.

**XL430**
- 굴릴 때 전류, 켤 때 몰리는 전류 (재야 한다).
- 12.6 V에서의 무부하 속도와 멈춤 전류 (직선을 늘린 값이다).
- velocity mode에서 Present Position이 여러 바퀴로 쌓이는지. Bus Watchdog이 되는 펌웨어 판.
- 가진 XL430에 horn(HN11-N101)이 붙어 있는지 (기본 구성이라는 것은 검색 요약으로만 봤다). 가진 서보의 ID·속도 설정. 가진 케이블의 길이.
- 커넥터 자리(horn 쪽 끝에서 25 mm쯤)는 도면을 눈으로 읽은 값이다. 도면에 치수가 없다. EH 플러그의 크기도 기억이다.
- TurtleBot3 바퀴의 지름 66 mm와 M2 나사 (검색 요약).
- JST EH의 핀당 전류.

**카메라 보드**
- WiFi로 영상을 보낼 때 5VIN 전류 (문서에는 4.2 V에서 27 mA쯤만 있다). 5 V를 넣으면 저절로 켜지는지. 배터리 없이 도는지. PY_G4_WAKE가 하는 일.
- OV3660의 화소 크기와 실제 화각, 노출 시간, rolling shutter 읽는 시간 (모두 가정으로 셈했다).
- S3Bat에 나사 구멍이 있는지. 영상을 몇 곳에 한꺼번에 보낼 수 있는지.
- frame과 SYNC 선 사이의 늦음.

**우리 보드의 부품**
- buck, LDO, P-MOSFET, PTC, IMU, USB-C, 나사 단자, slide switch, buffer의 LCSC 번호, 재고, PCBA Type. TPS54202가 JLCPCB에 있다는 것은 검색 요약으로만 봤다.
- 74AHCT1G126과 74LVC1G126의 입력 high 기준 (기억으로 적었다).
- AMS1117의 dropout, 작은 slide switch와 shunt의 전류 등급, SOT-23 P-MOSFET의 저항 (기억).
- 전원을 꽂을 때 입력 전압이 얼마나 튀는지 (기억: 세라믹 캐패시터 입력의 overshoot). 스위치 뒤에 캐패시터를 두는 것으로 줄였지만 재지 않았다.
- ESP32-S3의 ADC 범위(3.1 V쯤), USB 장치 이름 (기억).
- ESP32-S3 module의 antenna feed point가 어느 쪽인지 (Espressif 그림의 제목은 "feed point on the right"다. 뒤 왼쪽 모서리에 두면 feed point가 왼쪽 변 가까이에 온다고 읽었다. 단계 7에서 그림과 맞댄다).
- buck IC의 SPICE 모델이 ngspice에서 도는지.

**JLCPCB와 도구**
- Standard PCBA에서 edge rail과 fiducial을 누가 넣는지, 어느 변에 대는지, rail 폭, 보드 밖으로 나오는 부품(antenna)에 대한 규칙. 조건 표에는 "Necessary"만 있다.
- JLCPCB footprint를 KiCad 10으로 가져오는 도구가 되는지.

**차체**
- 출력 부품 무게 (모두 어림이라 650 g과 무게 중심이 바뀐다).
- 마찰 계수 0.6, 구름 저항 계수 0.05.
- 가진 limit switch가 선 달린 것인지. ball caster와 O-ring의 실제 치수.
- WiFi가 mesh AP를 갈아탈 때 얼마나 끊기는지. WiFi로 보낸 값의 도착 시각이 얼마나 흔들리는지.

## 5. 출처

| 이름표 | 무엇 |
| --- | --- |
| X430 | ROBOTIS e-manual, XL430-W250: https://emanual.robotis.com/docs/en/dxl/x/xl430-w250/ |
| X430D | ROBOTIS XL-430 도면 (위 e-manual의 Drawings 링크에서 받은 PDF, 24-Mar-18) |
| TB3 | ROBOTIS e-manual, TurtleBot3 Features: https://emanual.robotis.com/docs/en/platform/turtlebot3/features/ |
| RB | ROBOTIS e-manual, OpenRB-150: https://emanual.robotis.com/docs/en/parts/controller/openrb-150/ |
| RB-S | OpenRB-150 회로도 BCM17-A01-E002 rev B (위 e-manual의 링크에서 받은 PDF) |
| CR | ROBOTIS e-manual, OpenCR 1.0: https://emanual.robotis.com/docs/en/parts/controller/opencr10/ |
| RSHOP | ROBOTIS 국내 샵, 3S 리튬 팩 LB-012의 주의 글: https://shop-kr.robotis.com/shop/item.php?it_id=903-0210-000 |
| S3B | M5Stack Stamp-S3Bat 문서: https://docs.m5stack.com/en/core/Stamp-S3Bat |
| S3B-S | Stamp-S3Bat 회로도 S015-SCH: https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1222/S015-SCH_Stamp-S3BAT.pdf |
| CAM | M5Stack Stamp-AddOn Cam3660 문서: https://docs.m5stack.com/en/stamp/Stamp-AddOn_Cam3660 |
| WR | Espressif ESP32-S3-WROOM-1 datasheet v1.8: https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf |
| HDG | Espressif hardware design guidelines, ESP32-S3 schematic checklist: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html |
| HDG-L | 같은 지침, ESP32-S3 PCB layout design (module을 base board에 놓는 법): https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html |
| JLC-C | JLCPCB PCB capabilities: https://jlcpcb.com/capabilities/pcb-capabilities |
| JLC-A | JLCPCB PCB assembly capabilities (Economic과 Standard의 조건 표): https://jlcpcb.com/capabilities/pcb-assembly-capabilities |
| JLC-F | JLCPCB assembly price (2026-10-22 판): https://jlcpcb.com/help/article/pcb-assembly-price |
| JLC-P | JLCPCB 부품 페이지: https://jlcpcb.com/partdetail/C2913202 (S3-WROOM-1-N16R8), https://jlcpcb.com/partdetail/C160259 (B3B-EH-A), 2.54 mm 핀 줄 |
| VINS | Wu, Guo, Georgiou, Roumeliotis, "VINS on Wheels", ICRA 2017, doi:10.1109/ICRA.2017.7989603 |
| BP | Bluepad32가 받는 게임패드 표: https://github.com/ricardoquesada/bluepad32/blob/main/docs/supported_gamepads.md |
| LC | Coms LC3094 판매 글 (디바이스마트): https://www.devicemart.co.kr/goods/view?no=10826170 |
| horibee, horibot 문서 | [horibee design](https://github.com/horilab/horibee/blob/main/docs/design.md), [horibee bom](https://github.com/horilab/horibee/blob/main/docs/bom.md), [horibot design](https://github.com/horilab/horibot/blob/main/docs/design.md), [horibot hardware](https://github.com/horilab/horibot/blob/main/docs/hardware.md) |
