"""horicar 전체 그림의 셈. ../design.md, ../stages.md, ../bom.md의 숫자가 여기서 나온다.

돌리기: python docs/design/calc.py   (표준 라이브러리만 쓴다)
출처가 있는 값은 [출처], 어림·가정은 [가정]으로 적었다.
"""

from math import atan, degrees, pi, radians, tan

# ---------------------------------------------------------------- 1. 바퀴와 속도
# XL430-W250 무부하 속도 [e-manual]: 9.0 V 47, 11.1 V 57, 12.0 V 61 rev/min
RPM_PTS = {9.0: 47.0, 11.1: 57.0, 12.0: 61.0}
SLOPE = (61.0 - 47.0) / (12.0 - 9.0)  # rev/min per V, 세 점이 거의 한 직선


def no_load_rpm(v: float) -> float:
    """세 점을 잇는 직선. 9.0~12.0 V 밖(12.6 V)은 늘린 값이다 [가정]."""
    return 47.0 + (v - 9.0) * SLOPE


V_TARGET = 0.20  # m/s [요구]
print("== 1. 바퀴 지름과 속도 ==")
print(f"무부하 직선: {SLOPE:.2f} rev/min/V, 11.1 V 맞춤값 {no_load_rpm(11.1):.1f} (표 57)")
for d_mm in (66, 80, 90, 100):
    circ = pi * d_mm / 1000
    need = V_TARGET * 60 / circ
    row = [f"D={d_mm:3d} mm  0.2 m/s에 {need:5.1f} rev/min |"]
    for v in (9.0, 9.9, 11.1, 12.0, 12.6):
        n0 = no_load_rpm(v)
        row.append(f"{v:>4} V: 무부하 {n0 * circ / 60:.3f} m/s, 몫 {need / n0 * 100:4.0f}% |")
    print(" ".join(row))

D = 0.090  # 고른 바퀴 지름 [m]
TRACK = 0.150  # 바퀴 가운데 사이 [m]
CIRC = pi * D
print(f"\n고른 값: D = {D * 1000:.0f} mm, 바퀴 사이 = {TRACK * 1000:.0f} mm, 둘레 {CIRC * 1000:.1f} mm")
print(f"encoder 4096 pulse/rev [e-manual] -> {CIRC * 1000 / 4096:.3f} mm/pulse, "
      f"방향 {degrees(CIRC / 4096 / TRACK):.3f} deg/pulse")
unit = 0.229  # rev/min per velocity unit [e-manual]
print(f"velocity 1 unit = {unit} rev/min -> {unit * CIRC / 60 * 1000:.2f} mm/s, "
      f"0.2 m/s = {V_TARGET / (unit * CIRC / 60):.0f} unit")

# 힘: 멈춤 토크 9.0 V 1.0 N.m [e-manual], 차 무게는 아래 3에서
print(f"바퀴 하나의 멈춤 힘 (9.0 V, 1.0 N.m): {1.0 / (D / 2):.0f} N")

# ---------------------------------------------------------------- 2. 카메라와 회전 속도
# Cam3660: 초점 2.97 mm, '화각 60°' [M5Stack]. OV3660 1/5", 2048x1536, 화소 1.4 um [가정: 센서 자료를 열지 않았다]
F = 2.97
PIX = 1.4e-3
W, H = 2048 * PIX, 1536 * PIX
hfov = 2 * degrees(atan(W / 2 / F))
vfov = 2 * degrees(atan(H / 2 / F))
dfov = 2 * degrees(atan((W**2 + H**2) ** 0.5 / 2 / F))
print("\n== 2. 카메라 ==")
print(f"센서 {W:.3f} x {H:.3f} mm, HFOV {hfov:.1f}, VFOV {vfov:.1f}, DFOV {dfov:.1f} deg (문서의 60은 대각으로 본다)")
CAM_Z = 0.180  # 렌즈 높이 [m]
for tilt in (0, 10, 20):
    low = vfov / 2 - tilt  # 수평 아래로 보는 각
    floor = CAM_Z / tan(radians(low)) if low > 0 else float("inf")
    top2m = CAM_Z + 2.0 * tan(radians(vfov / 2 + tilt))
    print(f"기울기 +{tilt:2d} deg: 바닥이 {floor:.2f} m 앞부터 보임, 2 m 앞에서 높이 {top2m:.2f} m까지 보임")

FPS = 15.0  # VGA 평균 15 fps쯤 [horibee design, M5Stack 예제 기록]
PX_PER_DEG = 640 / hfov
T_EXP = 0.020  # 노출 [가정: 실내 20 ms]
T_READ = 0.050  # rolling shutter 읽는 시간 [가정: 50 ms]
print(f"VGA에서 {PX_PER_DEG:.1f} px/deg")
for w in (15, 30, 60, 90):
    print(f"회전 {w:2d} deg/s: 프레임 사이 {w / FPS:4.1f} deg ({w / FPS / hfov * 100:4.1f}% 폭), "
          f"흐림 {w * T_EXP * PX_PER_DEG:4.1f} px, rolling shutter 기울어짐 {w * T_READ * PX_PER_DEG:4.1f} px, "
          f"시각 1 ms 어긋남 = {w * 0.001 * PX_PER_DEG:.2f} px, 10 ms = {w * 0.010 * PX_PER_DEG:.1f} px")
W_MAX = 30.0
print(f"고른 처음 값: 회전 상한 {W_MAX:.0f} deg/s = 바퀴 {radians(W_MAX) * TRACK / 2 * 1000:.0f} mm/s "
      f"= {radians(W_MAX) * TRACK / 2 / (unit * CIRC / 60):.0f} unit")
print(f"직진 0.2 m/s, {FPS:.0f} fps: 프레임 사이 {V_TARGET / FPS * 1000:.0f} mm")

# ---------------------------------------------------------------- 3. 무게와 무게 중심
# (이름, 무게 g, x mm 앞+, z mm) x=0은 바퀴 축, z=0은 바닥. 출력 부품 무게는 어림 [가정]
PARTS = [
    ("XL430 x2 [57.2 g씩, e-manual]", 114.4, -12.0, 45.0),
    ("바퀴 x2 (PLA + O-ring) [가정]", 48.0, 0.0, 45.0),
    ("배터리 Coms LC3095 [포장까지 182 g, 판매처. 자리는 어림]", 182.0, 46.0, 40.0),
    ("바닥 판과 받침 [가정]", 110.0, 12.0, 32.0),
    ("윗판 [가정]", 40.0, -2.5, 64.0),
    ("기둥 다섯 [가정]", 10.0, 0.0, 47.0),
    ("우리 보드 [가정]", 30.0, -30.0, 79.0),
    ("카메라 기둥 [가정]", 25.0, 60.0, 125.0),
    ("S3Bat DIP + Cam3660 [4.5 + 0.7 g, M5Stack]", 5.2, 72.0, 180.0),
    ("범퍼와 스위치 [가정]", 20.0, 92.0, 30.0),
    ("ball caster [가정]", 15.0, 72.0, 13.0),
    ("나사, 선 [가정]", 50.0, 0.0, 50.0),
]
CASTER_X = 72.0
m = sum(p[1] for p in PARTS)
xc = sum(p[1] * p[2] for p in PARTS) / m
zc = sum(p[1] * p[3] for p in PARTS) / m
print("\n== 3. 무게 ==")
print(f"합 {m:.0f} g, 무게 중심 x = {xc:+.1f} mm (축 앞), z = {zc:.1f} mm")
f_caster = xc / CASTER_X
print(f"caster(x = {CASTER_X:.0f}) 몫 {f_caster * 100:.0f}% = {m * f_caster:.0f} g, 바퀴 하나 {m * (1 - f_caster) / 2:.0f} g")
G = 9.81
print(f"뒤로 들리는 가속 한계 {G * xc / zc:.1f} m/s^2 (앞으로 가속할 때), "
      f"앞으로 숙이는 감속 한계 {G * (CASTER_X - xc) / zc:.1f} m/s^2")
mu = 0.6  # [가정]
trac = mu * m / 1000 * G * (1 - f_caster)
print(f"바퀴 접지력 (mu {mu} 가정) {trac:.1f} N -> 가속 {trac / (m / 1000):.1f} m/s^2까지, "
      f"그때 바퀴 토크 {trac / 2 * D / 2:.3f} N.m씩 (멈춤 1.0 N.m의 {trac / 2 * D / 2 / 1.0 * 100:.0f}%)")
roll = 0.05 * m / 1000 * G  # 구름 저항 계수 0.05 [가정]
print(f"구름 저항 (계수 0.05 가정) {roll:.2f} N -> 바퀴 토크 {roll / 2 * D / 2 * 1000:.1f} mN.m씩")

# ---------------------------------------------------------------- 4. 전류 예산과 다니는 시간
print("\n== 4. 전류 ==")
I_DXL_STBY = 0.052  # A, standby [e-manual]
I_DXL_RUN = 0.15  # A, 평지에서 굴릴 때 [가정: 재야 한다]
I_DXL_STALL_12 = 1.4  # A at 12.0 V [e-manual]
I_DXL_STALL_MAX = I_DXL_STALL_12 * 12.6 / 12.0  # 12.6 V로 늘린 값 [가정]
# 5 V 줄
I_CAM_TYP = 0.20  # A at 5 V [가정: 재야 한다]
I_CAM_MAX = 3.3 * 0.6 / 0.9 / 5.0  # 3V3_L2 '600 mA MAX' [S3Bat 회로도], 변환 효율 0.9 [가정]
I_3V3_TYP = 0.15  # A [가정]. module RX 95 mA [datasheet] + CPU + IMU + LED
I_3V3_MAX = 0.60  # A, LDO 등급. module TX 꼭대기 355 mA, 공급 0.5 A 이상 [datasheet]
I_5V_MISC_TYP, I_5V_MISC_MAX = 0.005, 0.010  # DXL buffer, pull-up [가정]
I_5V_EXP_MAX = 0.20  # 나중 센서 몫 [정함]
i5_typ = I_CAM_TYP + I_3V3_TYP + I_5V_MISC_TYP
i5_max = I_CAM_MAX + I_3V3_MAX + I_5V_MISC_MAX + I_5V_EXP_MAX
print(f"카메라 보드 5VIN 최대 {I_CAM_MAX:.2f} A (셈)")
print(f"5 V 줄: 평소 {i5_typ:.2f} A, 최대 {i5_max:.2f} A")
ETA_TYP, ETA_MAX = 0.90, 0.88  # buck 효율 [가정]
p5_typ, p5_max = 5.0 * i5_typ / ETA_TYP, 5.0 * i5_max / ETA_MAX
print(f"buck 입력: 평소 {p5_typ:.1f} W = {p5_typ / 11.1:.2f} A (11.1 V), 최대 {p5_max:.1f} W = {p5_max / 9.0:.2f} A (9.0 V)")
ib_typ = 2 * I_DXL_RUN + p5_typ / 11.1
ib_max = 2 * I_DXL_STALL_MAX + p5_max / 9.0
ib_one = I_DXL_STALL_MAX + I_DXL_RUN + p5_max / 9.0
print(f"배터리: 평소 {ib_typ:.2f} A ({ib_typ * 11.1:.1f} W), 바퀴 하나 멈춤 {ib_one:.2f} A, "
      f"둘 다 멈춤 + 전자 최대 {ib_max:.2f} A")
E = 11.1 * 2.6 * 0.8  # Wh, Coms LC3095 11.1 V 2.6 Ah = 28.9 Wh [판매처], 80%만 쓴다 [정함]
p_typ = ib_typ * 11.1
p_heavy = 11.1 * 2 * 0.40 + 5.0 * 0.60 / ETA_TYP  # 바퀴 0.4 A씩, 5 V 0.6 A [가정: 무거운 쪽]
print(f"다니는 시간: 평소 {E / p_typ:.1f} h, 무거운 쪽({p_heavy:.1f} W) {E / p_heavy:.1f} h (요구 0.5 h)")
# 배터리를 꽂아 둔 채 스위치만 껐을 때. 배터리의 보호 회로가 쓰는 몫과 자체 방전은 모른다
for leak in (1e-3, 100e-6, 10e-6):
    days = 2.6 / leak / 24
    print(f"껐을 때 {leak * 1e6:.0f} uA가 새면 2600 mAh가 {days:,.0f}일 = {days / 365:.1f}년에 다 빈다")
# 배터리가 2.6 A까지만 낸다 [판매처]. Goal PWM(100)으로 모터 출력을 묶어 둘 다 멈춰도 넘지 않게 한다 [e-manual: 속도 모드에서도 묶는다]
I_BAT_MAX = 2.6
print(f"모터 출력 묶기: 둘 다 멈추고 5 V 줄도 최대일 때 배터리가 {I_BAT_MAX} A를 넘지 않는 PWM 몫")
for v in (9.0, 9.9, 11.1, 12.6):
    i_stall = 1.0 + (v - 9.0) * (I_DXL_STALL_12 - 1.0) / (12.0 - 9.0)  # 9.0 V 1.0 A, 12.0 V 1.4 A [e-manual]
    need = V_TARGET * 60 / CIRC / no_load_rpm(v)  # 0.2 m/s에 드는 몫 (무부하)
    d_safe = (I_BAT_MAX - p5_max / v) / (2 * i_stall)  # 배터리 전류가 PWM 몫에 비례한다고 나쁘게 볼 때
    d_ideal = d_safe**0.5  # 이상적인 PWM 구동이면 제곱에 비례한다 [가정]
    print(f"  {v:>4} V: 0.2 m/s에 {need * 100:.0f}%, 묶는 위 한계 {d_safe * 100:.0f}% (나쁘게) ~ {d_ideal * 100:.0f}% (이상적)")
print(f"견줌: TurtleBot3 Burger 19.98 Wh / 2.5 h = {19.98 / 2.5:.1f} W [ROBOTIS]")
print(f"LDO 열: (5.0 - 0.4 - 3.3) x {I_3V3_TYP} = {(5.0 - 0.4 - 3.3) * I_3V3_TYP:.2f} W 평소, "
      f"x 0.355 = {(5.0 - 0.4 - 3.3) * 0.355:.2f} W (TX 꼭대기)")
# 배터리 전압 재기: 12.6 V -> ADC
r_top, r_bot = 100.0, 22.0
print(f"전압 나누기 예 {r_top:.0f}k / {r_bot:.0f}k: 12.6 V -> {12.6 * r_bot / (r_top + r_bot):.2f} V, "
      f"9.0 V -> {9.0 * r_bot / (r_top + r_bot):.2f} V")

# ---------------------------------------------------------------- 5. 예산
KRW = 1333  # 1 USD [open.er-api.com, 2026-12-22]
print(f"\n== 5. 예산 (환율 1 USD = {KRW:,}원) ==")

# SMT 부품 종류 수: ../design.md의 블록에서 센다 (Standard PCBA는 Basic·Extended 가리지 않고 종류마다 feeder 값) [가정: 어림]
SMT_TYPES = {
    "전원 입력": ["PTC", "P-MOSFET (Q1·Q2·Q3)", "gate 저항 100k", "100 nF", "zener", "slide switch", "N-MOSFET (Q3 gate)", "10k"],
    "5 V buck": ["buck IC", "inductor", "입력 캐패시터", "출력 캐패시터", "feedback 저항 위", "feedback 저항 아래"],
    "3.3 V LDO": ["LDO", "Schottky (D1·D2)", "10 uF", "1 uF"],
    "MCU": ["module", "버튼 (EN·BOOT·USER)", "USB-C", "ESD", "5.1k", "USB 직렬 저항", "LED 전원", "LED 상태", "LED 저항", "499 ohm"],
    "XL430 통신": ["126 buffer", "125 buffer", "47 ohm"],
    "센서와 연결": ["IMU", "22k", "330 ohm", "4.7k", "JST-SH", "TVS"],
}
n_types_hi = sum(len(v) for v in SMT_TYPES.values())
n_types_lo = n_types_hi - 7  # 값이 가까운 저항·캐패시터를 합치고 TVS·zener를 뺄 때 [가정]
print(f"SMT 부품 종류: {n_types_lo} ~ {n_types_hi}종")
JOINT_SMT, JOINT_HAND = 300, 70  # 장마다 [가정]
AREA_CM2 = 8.0 * 7.0


def jlc_standard(n_asm: int, n_types: int, part_usd: float, pcb: float, ship: float, fixture: bool) -> float:
    """Standard PCBA 한 면 [JLCPCB assembly price, 2026-10-22 판]."""
    fees = 25.56 + 8.21 + 3.58 + 0.45  # setup, stencil, hand-soldering labor, confirm parts placement
    fees += 1.53 * n_types  # feeder loading: basic and extended
    fees += 16.42 if fixture else 0.0  # fixture 2개 (필요한지 미확인)
    per = max(0.48, JOINT_SMT * 0.0016) + JOINT_HAND * 0.0164 + 1.64 + 0.50 + 0.00003 * AREA_CM2  # SMT, 손, X-ray, 포장
    return fees + n_asm * (per + part_usd) + pcb + ship


def jlc_economic(n_asm: int, n_ext: int, part_usd: float, pcb: float, ship: float, xray: bool) -> float:
    """Economic PCBA [같은 글]. ESP32-C6 module일 때의 견줌용."""
    fees = 8.18 + 1.53 + 3.58 + 0.45 + 3.07 * n_ext
    per = JOINT_SMT * 0.0016 + JOINT_HAND * 0.0164 + (1.64 if xray else 0.0)
    return fees + n_asm * (per + part_usd) + pcb + ship


S3 = {n: (jlc_standard(n, n_types_lo, 15.0, 5.0, 10.0, False), jlc_standard(n, n_types_hi, 18.0, 10.0, 25.0, True)) for n in (2, 5)}
C6 = {n: (jlc_economic(n, 12, 12.0, 4.0, 10.0, False), jlc_economic(n, 16, 15.0, 8.0, 25.0, True)) for n in (2, 5)}
for name, d, ship in (("S3 + Standard", S3, (10.0, 25.0)), ("C6 + Economic", C6, (10.0, 25.0))):
    for n in (2, 5):
        lo, hi = d[n]
        print(f"{name}, 조립 {n}장: ${lo:.0f} ~ ${hi:.0f} = {lo * KRW / 1e4:.1f} ~ {hi * KRW / 1e4:.1f}만 원 "
              f"(배송 뺀 물건 값 ${lo - ship[0]:.0f} ~ ${hi - ship[1]:.0f})")
print(f"S3 + Standard에서 C6 + Economic을 뺀 값 (조립 2장): ${S3[2][0] - C6[2][0]:.0f} ~ ${S3[2][1] - C6[2][1]:.0f} "
      f"= {(S3[2][0] - C6[2][0]) * KRW / 1e4:.1f} ~ {(S3[2][1] - C6[2][1]) * KRW / 1e4:.1f}만 원")
print(f"S3 + Standard에서 3장을 더 조립하는 값: ${S3[5][0] - S3[2][0]:.0f} ~ ${S3[5][1] - S3[2][1]:.0f}")
others = {
    "배터리 Coms LC3095 [디바이스마트 27,060원]": (27060, 27060),
    "충전기 Coms IB703 [디바이스마트 20,020원] + 배송 2,700원": (22720, 22720),
    "OpenRB-150 하나 더 [ROBOTIS 27,500원] + 배송 3,000원": (30500, 30500),
    "카메라 S3Bat DIP $9.95 + Cam3660 $5.50 + 배송 [배송 미확인]": (30000, 40000),
    "ball caster, O-ring, shunt, 점퍼선, DC 소켓 선, 나사 [값 미확인]": (15000, 25000),
}
olo = sum(v[0] for v in others.values())
ohi = sum(v[1] for v in others.values())
for k, v in others.items():
    print(f"  {k}: {v[0] / 1e4:.1f} ~ {v[1] / 1e4:.1f}만 원")
for name, d in (("S3 + Standard", S3), ("C6 + Economic", C6)):
    for n in (2, 5):
        print(f"합 ({name}, 조립 {n}장): {(d[n][0] * KRW + olo) / 1e4:.0f} ~ {(d[n][1] * KRW + ohi) / 1e4:.0f}만 원")
vat = 0.10 * S3[2][1] * KRW
print(f"물건 값이 면세 한도를 넘을 때 부가세 10% [가정]: 많아야 {vat / 1e4:.1f}만 원 (S3 + Standard, 조립 2장)")

# ---------------------------------------------------------------- 6. 그 밖의 작은 셈
print("\n== 6. 작은 셈 ==")
w_rad = radians(W_MAX)
print(f"회전 상한 {W_MAX:.0f} deg/s에서: 0.2 m/s로 돌 때 반지름 {V_TARGET / w_rad:.2f} m부터, 제자리 90도에 {90 / W_MAX:.0f} s")
print(f"제자리에서 돌 때 쓸고 가는 반지름: 앞 범퍼 모서리 (100, 82) -> {(100**2 + 82**2) ** 0.5:.0f} mm")
print(f"쓸 수 있는 에너지 {E:.1f} Wh -> 0.5 h를 못 채우려면 평균 {E / 0.5:.0f} W를 넘어야 한다 "
      f"(둘 다 멈춤 {2 * I_DXL_STALL_MAX * 11.1:.0f} W)")


def trace_mm(i_a: float, dt: float = 10.0, oz: float = 1.0) -> float:
    """IPC-2221 바깥층 식 I = 0.048 dT^0.44 A^0.725 (A는 mil^2). 어림용이다."""
    area = (i_a / (0.048 * dt**0.44)) ** (1 / 0.725)
    return area / (1.378 * oz) * 0.0254


for name, i in (("배터리 줄 (둘 다 멈춤)", ib_max), ("바퀴 전원 (둘 다 멈춤)", 2 * I_DXL_STALL_MAX), ("5 V 줄 최대", i5_max), ("3.3 V 줄 최대", I_3V3_MAX)):
    print(f"선 폭 어림 (1 oz, 10 K 오름) {name} {i:.2f} A: {trace_mm(i):.2f} mm")
print(f"LDO 입력 여유: 5.0 - diode 0.45 = {5.0 - 0.45:.2f} V -> dropout이 {5.0 - 0.45 - 3.3:.2f} V보다 작아야 한다")
lsb = 3.1 / 4096 * (r_top + r_bot) / r_bot
print(f"배터리 전압 눈금: 12 bit, 3.1 V 범위 [가정] -> {lsb * 1000:.1f} mV/LSB")
