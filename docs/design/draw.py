"""전체 그림(../design.md)의 그림 넷을 SVG로 쓴다.

돌리기: python docs/design/draw.py   (표준 라이브러리만 쓴다. 이 파일 옆에 SVG를 쓴다)
치수는 mm이고 ../design.md의 "차의 짜임"과 같은 값이다. x는 앞, y는 왼쪽, z는 위, 원점은 바퀴 축 가운데 밑의 바닥.
"""

from math import cos, radians, sin, tan
from pathlib import Path

OUT = Path(__file__).parent
FONT = "font-family='Malgun Gothic, Apple SD Gothic Neo, Noto Sans KR, sans-serif'"

# ------------------------------------------------------------------ 치수 (../design.md와 같다)
WHEEL_D = 90.0
TRACK = 150.0
WHEEL_W = 10.0
SERVO_X = (-35.25, 11.25)  # 축에서 뒤로 35.25, 앞으로 11.25 (XL430 도면: 46.5, horn 축이 끝에서 11.25)
SERVO_Y = (31.0, 65.0)  # 깊이 34
SERVO_Z = (30.75, 59.25)  # 폭 28.5, 축 높이 45
BASE_X = (-62.0, 86.0)
BASE_HALF_W = 66.0
BASE_Z = (26.0, 30.0)
DECK_X = (-75.0, 70.0)
DECK_HALF_W = 60.0
DECK_Z = (62.0, 65.0)
BAT_X = (16.0, 76.0)  # Coms LC3094 75 x 60 x 19를 눕힌 자리. 어림이고 차체 형상을 그릴 때 정한다
BAT_HALF_Y = 37.5
BAT_Z = (30.5, 49.5)
CASTER_X = 72.0
CASTER_R = 9.5
SKID_X = -60.0
PCB_X = (-70.0, 10.0)
PCB_HALF_Y = 35.0
PCB_Z = (77.0, 78.6)  # 윗판 위 12 mm 받침
MOD_X = (-76.0, -50.5)  # module 25.5 mm (antenna까지)
ANT_X = (-76.0, -70.0)  # antenna가 보드 뒤 변 밖으로 6 mm
ANT_Y = (15.0, 33.0)  # module 폭 18 mm, 보드 왼쪽 변에서 2 mm 안
HOLE_X = (-25.0, -3.0)  # 서보 플러그가 올라오는 윗판 구멍
HOLE_Y = (26.0, 42.0)
PLUG_X, PLUG_Y = (50.0, 66.0), (-60.0, -50.0)  # 배터리의 DC 5.5 x 2.1 플러그를 받는 소켓 자리 (윗판 위)
MAST_X = (45.0, 68.0)
CAM_X, CAM_Z, CAM_TILT = 72.0, 180.0, 10.0
HFOV, VFOV = 51.5, 39.8
BUMP_X = (88.0, 100.0)
BUMP_HALF_W = 82.0
BUMP_Z = (8.0, 50.0)
COG_X, COG_Z = 18.6, 47.5  # calc.py 3
POSTS = ((-56.0, 55.0), (-56.0, -55.0), (28.0, 55.0), (28.0, -55.0), (62.0, 52.0))  # 윗판 기둥 (x, y)


class Svg:
    def __init__(self, w: float, h: float) -> None:
        self.w, self.h = w, h
        self.items: list[str] = []

    def add(self, s: str) -> None:
        self.items.append(s)

    def rect(self, x, y, w, h, fill="none", stroke="#222", sw=1.2, dash="", rx=0, op=1.0) -> None:
        d = f" stroke-dasharray='{dash}'" if dash else ""
        self.add(f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' rx='{rx}' fill='{fill}' "
                 f"stroke='{stroke}' stroke-width='{sw}' fill-opacity='{op}'{d}/>")

    def circle(self, x, y, r, fill="none", stroke="#222", sw=1.2, dash="") -> None:
        d = f" stroke-dasharray='{dash}'" if dash else ""
        self.add(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'{d}/>")

    def line(self, x1, y1, x2, y2, stroke="#222", sw=1.0, dash="", arrow=False) -> None:
        d = f" stroke-dasharray='{dash}'" if dash else ""
        a = " marker-end='url(#arr)'" if arrow else ""
        self.add(f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{stroke}' stroke-width='{sw}'{d}{a}/>")

    def poly(self, pts, fill="none", stroke="#222", sw=1.0, op=1.0, dash="") -> None:
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        d = f" stroke-dasharray='{dash}'" if dash else ""
        self.add(f"<polygon points='{p}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' fill-opacity='{op}'{d}/>")

    def path(self, pts, stroke="#222", sw=1.2, arrow=False, dash="") -> None:
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        d = f" stroke-dasharray='{dash}'" if dash else ""
        a = " marker-end='url(#arr)'" if arrow else ""
        self.add(f"<polyline points='{p}' fill='none' stroke='{stroke}' stroke-width='{sw}'{d}{a}/>")

    def text(self, x, y, s, size=12, anchor="start", fill="#111", bold=False) -> None:
        b = " font-weight='bold'" if bold else ""
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        self.add(f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' text-anchor='{anchor}' fill='{fill}' {FONT}{b}>{s}</text>")

    def tag(self, x, y, n: int) -> None:
        self.circle(x, y, 9, fill="#fff", stroke="#c0392b", sw=1.4)
        self.text(x, y + 4, str(n), 11, "middle", "#c0392b", True)

    def save(self, name: str) -> None:
        head = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {self.w:.0f} {self.h:.0f}' "
                f"width='{self.w:.0f}' height='{self.h:.0f}'>\n"
                "<defs><marker id='arr' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' "
                "orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='context-stroke'/></marker></defs>\n"
                f"<rect width='{self.w:.0f}' height='{self.h:.0f}' fill='#ffffff'/>\n")
        (OUT / name).write_text(head + "\n".join(self.items) + "\n</svg>\n", encoding="utf-8")
        print("wrote", name)


def legend(s: Svg, x: float, y: float, rows: list[str]) -> None:
    for i, r in enumerate(rows, 1):
        s.tag(x, y + i * 24 - 4, i)
        s.text(x + 16, y + i * 24, r, 12)


# ====================================================================== 위에서 본 그림
def top_view() -> None:
    K = 3.0  # px/mm
    ox, oy = 380.0, 330.0  # 원점(축 가운데)의 px
    s = Svg(1260, 640)

    def X(x):  # 앞이 오른쪽
        return ox + x * K

    def Y(y):  # 왼쪽이 위
        return oy - y * K

    def box(x0, x1, y0, y1, **kw):
        s.rect(X(x0), Y(y1), (x1 - x0) * K, (y1 - y0) * K, **kw)

    s.text(20, 28, "horicar 배치: 위에서 본 그림 (앞이 오른쪽, 치수 mm)", 16, bold=True)
    # 카메라 화각
    r = 80.0
    a = radians(HFOV / 2)
    s.poly([(X(CAM_X), Y(0)), (X(CAM_X + r * cos(a)), Y(r * sin(a))), (X(CAM_X + r * cos(a)), Y(-r * sin(a)))],
           fill="#f7dc6f", stroke="#b7950b", sw=0.8, op=0.35)
    s.text(X(CAM_X + 34), Y(8), f"HFOV {HFOV}°", 11, fill="#7d6608")
    # 바닥 판
    box(BASE_X[0], BASE_X[1], -BASE_HALF_W, BASE_HALF_W, fill="#eaf2f8", stroke="#1f618d", sw=1.6, rx=14)
    # 윗판 (점선)
    box(DECK_X[0], DECK_X[1], -DECK_HALF_W, DECK_HALF_W, stroke="#7d3c98", sw=1.4, dash="7 4", rx=10)
    # 배터리
    box(BAT_X[0], BAT_X[1], -BAT_HALF_Y, BAT_HALF_Y, fill="#fad7a0", stroke="#af601a")
    for px, py in POSTS:
        s.circle(X(px), Y(py), 3 * K, fill="#ebdef0", stroke="#7d3c98", sw=1.0)
    # 서보와 바퀴
    for sgn in (1, -1):
        y0, y1 = sorted((sgn * SERVO_Y[0], sgn * SERVO_Y[1]))
        box(SERVO_X[0], SERVO_X[1], y0, y1, fill="#d5d8dc", stroke="#2c3e50")
        yh0, yh1 = sorted((sgn * SERVO_Y[1], sgn * (TRACK / 2 - WHEEL_W / 2)))
        box(-10.25, 10.25, yh0, yh1, fill="#aab7b8", stroke="#2c3e50", sw=0.8)  # horn 지름 20.5
        yw0, yw1 = sorted((sgn * (TRACK / 2 - WHEEL_W / 2), sgn * (TRACK / 2 + WHEEL_W / 2)))
        box(-WHEEL_D / 2, WHEEL_D / 2, yw0, yw1, fill="#566573", stroke="#17202a", rx=3)
    # caster, skid
    s.circle(X(CASTER_X), Y(0), CASTER_R * K, stroke="#117a65", sw=1.6, dash="5 3")
    s.circle(X(SKID_X), Y(0), 5 * K, stroke="#117a65", sw=1.4, dash="5 3")
    # 보드와 antenna
    box(PCB_X[0], PCB_X[1], -PCB_HALF_Y, PCB_HALF_Y, fill="#a9dfbf", stroke="#1e8449", sw=1.6, op=0.85)
    box(MOD_X[0], MOD_X[1], ANT_Y[0], ANT_Y[1], fill="#d6eaf8", stroke="#2874a6", sw=1.0)
    box(ANT_X[0], ANT_X[1], ANT_Y[0], ANT_Y[1], fill="#f5b7b1", stroke="#a93226", sw=1.0)
    for sgn in (1, -1):
        y0, y1 = sorted((sgn * HOLE_Y[0], sgn * HOLE_Y[1]))
        box(HOLE_X[0], HOLE_X[1], y0, y1, fill="#ffffff", stroke="#2874a6", sw=1.2, dash="4 3", op=0.7)
    box(PLUG_X[0], PLUG_X[1], PLUG_Y[0], PLUG_Y[1], fill="#f1948a", stroke="#922b21", sw=1.0)
    # 카메라 기둥과 카메라
    box(MAST_X[0], MAST_X[1], -14, 14, fill="#d7bde2", stroke="#6c3483")
    box(CAM_X - 4, CAM_X + 2, -15, 15, fill="#1c2833", stroke="#1c2833")
    # 범퍼
    box(BUMP_X[0], BUMP_X[1], -BUMP_HALF_W, BUMP_HALF_W, fill="#f9e79f", stroke="#9a7d0a", rx=12)
    # 무게 중심
    s.circle(X(COG_X), Y(0), 6, fill="#c0392b", stroke="#641e16")
    # 축선
    s.line(X(0), Y(-92), X(0), Y(92), stroke="#888", sw=0.8, dash="10 3 2 3")
    s.line(X(-90), Y(0), X(112), Y(0), stroke="#888", sw=0.8, dash="10 3 2 3")
    # 치수
    yb = Y(-96)
    s.line(X(ANT_X[0]), yb, X(BUMP_X[1]), yb, arrow=True)
    s.line(X(BUMP_X[1]), yb, X(ANT_X[0]), yb, arrow=True)
    s.text(X(12), yb + 16, f"길이 {BUMP_X[1] - ANT_X[0]:.0f} (요구 200 안)", 12, "middle")
    xl = X(-88)
    s.line(xl, Y(-BUMP_HALF_W), xl, Y(BUMP_HALF_W), arrow=True)
    s.line(xl, Y(BUMP_HALF_W), xl, Y(-BUMP_HALF_W), arrow=True)
    s.text(xl - 6, Y(0) - 6, f"폭 {2 * BUMP_HALF_W:.0f}", 12, "end")
    s.text(xl - 6, Y(0) + 10, "(요구 200 안)", 11, "end")
    s.line(X(-52), Y(-TRACK / 2), X(-52), Y(TRACK / 2), stroke="#555", sw=0.8, arrow=True)
    s.line(X(-52), Y(TRACK / 2), X(-52), Y(-TRACK / 2), stroke="#555", sw=0.8, arrow=True)
    s.text(X(-55), Y(-72), f"바퀴 사이 {TRACK:.0f}", 11, "end", "#333")
    # 번호
    s.tag(X(30), Y(TRACK / 2 + 14), 1)
    s.tag(X(-12), Y(48), 2)
    s.tag(X(64), Y(-30), 3)
    s.line(X(CASTER_X), Y(-CASTER_R), X(CASTER_X), Y(-19), stroke="#c0392b", sw=0.8)
    s.tag(X(CASTER_X), Y(-22), 4)
    s.tag(X(SKID_X), Y(0) + 24, 5)
    s.tag(X(-30), Y(-12), 6)
    s.tag(X(-73), Y(40), 7)
    s.tag(X(58), Y(-74), 11)
    s.tag(X(-14), Y(-34), 12)
    s.tag(X(54), Y(8), 8)
    s.tag(X(94), Y(60), 9)
    s.tag(X(COG_X), Y(0) - 18, 10)
    legend(s, 860, 50, [
        f"바퀴 지름 {WHEEL_D:.0f}, 폭 {WHEEL_W:.0f} (PLA 바퀴 + O-ring). 둘",
        "XL430-W250 둘. horn에 바퀴를 M2 나사 넷으로 단다",
        "배터리 Coms LC3094 (75 x 60 x 19). 자리는 어림",
        f"ball caster (앞 x = {CASTER_X:.0f}, 바닥 판 밑)",
        f"뒤 skid (x = {SKID_X:.0f}, 바닥에서 3 뜸)",
        "우리 보드 80 x 70 (윗판 위 12 띄움, 뒤쪽)",
        "ESP32-S3 module의 antenna (보드 뒤 변 밖으로 6)",
        f"카메라 기둥, S3Bat + Cam3660 (렌즈 x = {CAM_X:.0f})",
        "범퍼 (가진 limit switch 둘)",
        f"무게 중심 (셈: 축 앞 {COG_X}, 높이 {COG_Z})",
        "배터리 플러그를 받는 소켓 자리 (윗판 위. 단계 1에서 다시 본다)",
        "윗판 구멍 22 x 16 둘 (서보 플러그와 선이 올라온다)",
    ])
    s.rect(852, 378, 16, 10, fill="#eaf2f8", stroke="#1f618d", sw=1.6)
    s.text(876, 388, f"바닥 판 (x {BASE_X[0]:.0f} ~ {BASE_X[1]:.0f}, 폭 {2 * BASE_HALF_W:.0f})", 12)
    s.rect(852, 402, 16, 10, stroke="#7d3c98", sw=1.4, dash="5 3")
    s.text(876, 412, f"윗판 (x {DECK_X[0]:.0f} ~ {DECK_X[1]:.0f}, 폭 {2 * DECK_HALF_W:.0f}, 점선)", 12)
    s.circle(860, 431, 6, fill="#ebdef0", stroke="#7d3c98", sw=1.0)
    s.text(876, 436, "윗판 기둥 다섯 (자리는 배터리 칸과 함께 다시 정한다)", 12)
    s.text(852, 462, "제자리에서 돌 때 쓸고 가는 반지름 129 (앞 범퍼 모서리까지)", 12)
    s.text(852, 492, "배치와 큰 치수만 정했다. 부품 형상(나사 구멍, 두께)은 다음 일이다.", 11, fill="#555")
    s.text(852, 510, "출력 부품 무게는 어림이라 무게 중심은 형상을 그린 뒤 다시 센다.", 11, fill="#555")
    s.save("layout-top.svg")


# ====================================================================== 옆에서 본 그림
def side_view() -> None:
    K = 3.0
    ox, oz = 300.0, 770.0
    s = Svg(1260, 840)

    def X(x):
        return ox + x * K

    def Z(z):
        return oz - z * K

    def box(x0, x1, z0, z1, **kw):
        s.rect(X(x0), Z(z1), (x1 - x0) * K, (z1 - z0) * K, **kw)

    s.text(20, 28, "horicar 배치: 왼쪽 옆에서 본 그림 (앞이 오른쪽, 치수 mm)", 16, bold=True)
    # 화각
    r = 110.0
    lo, hi = radians(CAM_TILT - VFOV / 2), radians(CAM_TILT + VFOV / 2)
    s.poly([(X(CAM_X), Z(CAM_Z)), (X(CAM_X + r * cos(hi)), Z(CAM_Z + r * sin(hi))),
            (X(CAM_X + r * cos(lo)), Z(CAM_Z + r * sin(lo)))], fill="#f7dc6f", stroke="#b7950b", sw=0.8, op=0.3)
    s.line(X(CAM_X), Z(CAM_Z), X(CAM_X + r * cos(radians(CAM_TILT))), Z(CAM_Z + r * sin(radians(CAM_TILT))),
           stroke="#b7950b", sw=0.8, dash="6 3")
    s.text(X(CAM_X + 50), Z(CAM_Z + 17), f"위로 {CAM_TILT:.0f}°, VFOV {VFOV}°", 11, fill="#7d6608")
    # 바닥
    s.line(X(-95), Z(0), X(250), Z(0), sw=2)
    # 매트
    box(104, 190, 0, 40, fill="#d5f5e3", stroke="#1e8449")
    s.text(X(147), Z(16), "매트 40 (넘지 않는다)", 11, "middle", "#145a32")
    # 서보 (바퀴 뒤)
    box(SERVO_X[0], SERVO_X[1], SERVO_Z[0], SERVO_Z[1], fill="#d5d8dc", stroke="#2c3e50")
    # 바닥 판, 배터리, 윗판, 기둥
    box(BASE_X[0], BASE_X[1], BASE_Z[0], BASE_Z[1], fill="#eaf2f8", stroke="#1f618d", sw=1.6)
    box(BAT_X[0], BAT_X[1], BAT_Z[0], BAT_Z[1], fill="#fad7a0", stroke="#af601a")
    for px in (-56.0, 28.0, 62.0):  # 62는 왼쪽에만 있다
        box(px - 3, px + 3, BASE_Z[1], DECK_Z[0], fill="#ebdef0", stroke="#7d3c98", sw=0.8)
    box(DECK_X[0], DECK_X[1], DECK_Z[0], DECK_Z[1], fill="#ebdef0", stroke="#7d3c98", sw=1.4)
    # 보드
    for px in (-66.0, 6.0):
        box(px - 2.5, px + 2.5, DECK_Z[1], PCB_Z[0], fill="#ccc", stroke="#555", sw=0.6)
    box(PCB_X[0], PCB_X[1], PCB_Z[0], PCB_Z[1], fill="#a9dfbf", stroke="#1e8449", sw=1.6)
    box(-40, -4, PCB_Z[1], PCB_Z[1] + 9, fill="#f2f3f4", stroke="#888", sw=0.6)
    box(MOD_X[0], MOD_X[1], PCB_Z[1], PCB_Z[1] + 3.1, fill="#d6eaf8", stroke="#2874a6", sw=0.8)
    box(ANT_X[0], ANT_X[1], PCB_Z[1], PCB_Z[1] + 3.1, fill="#f5b7b1", stroke="#a93226", sw=0.8)
    # 바퀴
    s.circle(X(0), Z(WHEEL_D / 2), WHEEL_D / 2 * K, fill="none", stroke="#17202a", sw=2.2)
    s.circle(X(0), Z(WHEEL_D / 2), 10.25 * K, stroke="#2c3e50", sw=0.8)
    # caster, skid
    s.circle(X(CASTER_X), Z(CASTER_R), CASTER_R * K, fill="#d1f2eb", stroke="#117a65", sw=1.6)
    box(CASTER_X - 11, CASTER_X + 11, 15, BASE_Z[0], fill="#d1f2eb", stroke="#117a65", sw=1.0)
    s.poly([(X(SKID_X - 6), Z(BASE_Z[0])), (X(SKID_X + 6), Z(BASE_Z[0])), (X(SKID_X + 2), Z(3)), (X(SKID_X - 2), Z(3))],
           fill="#d1f2eb", stroke="#117a65")
    # 카메라 기둥
    s.poly([(X(MAST_X[0]), Z(DECK_Z[1])), (X(MAST_X[1]), Z(DECK_Z[1])), (X(CAM_X - 2), Z(CAM_Z - 14)),
            (X(CAM_X - 10), Z(CAM_Z - 14))], fill="#d7bde2", stroke="#6c3483")
    # 카메라 (기울인 상자)
    t = radians(CAM_TILT)
    cw, ch = 6.0, 30.0
    pts = []
    for dx, dz in ((-cw, -ch / 2), (0, -ch / 2), (0, ch / 2), (-cw, ch / 2)):
        pts.append((X(CAM_X + dx * cos(t) - dz * sin(t)), Z(CAM_Z + dx * sin(t) + dz * cos(t))))
    s.poly(pts, fill="#1c2833", stroke="#1c2833")
    # 범퍼
    box(BUMP_X[0], BUMP_X[1], BUMP_Z[0], BUMP_Z[1], fill="#f9e79f", stroke="#9a7d0a", rx=6)
    # 무게 중심
    s.circle(X(COG_X), Z(COG_Z), 6, fill="#c0392b", stroke="#641e16")
    # 치수
    xd = X(-88)
    s.line(xd, Z(0), xd, Z(CAM_Z), arrow=True)
    s.line(xd, Z(CAM_Z), xd, Z(0), arrow=True)
    s.line(xd, Z(CAM_Z), X(CAM_X - 8), Z(CAM_Z), stroke="#888", sw=0.6, dash="3 3")
    s.text(xd + 6, Z(120), f"렌즈 높이 {CAM_Z:.0f}", 12)
    s.line(X(53), Z(0), X(53), Z(BASE_Z[0]), stroke="#555", sw=0.8, arrow=True)
    s.text(X(51), Z(7), f"바닥 틈 {BASE_Z[0]:.0f}", 11, "end", "#333")
    s.text(X(BUMP_X[1]) + 4, Z(54), f"범퍼 z {BUMP_Z[0]:.0f} ~ {BUMP_Z[1]:.0f}", 11, fill="#333")
    # 번호
    s.tag(X(-36), Z(20), 1)
    s.tag(X(-22), Z(45), 2)
    s.tag(X(64), Z(44), 3)
    s.tag(X(CASTER_X), Z(CASTER_R), 4)
    s.tag(X(SKID_X - 12), Z(14), 5)
    s.tag(X(-22), Z(98), 6)
    s.tag(X(40), Z(120), 7)
    s.tag(X(CAM_X - 16), Z(CAM_Z + 10), 8)
    s.tag(X(94), Z(60), 9)
    s.tag(X(COG_X), Z(COG_Z) - 18, 10)
    legend(s, 890, 60, [
        f"바퀴 지름 {WHEEL_D:.0f} (축 높이 {WHEEL_D / 2:.0f})",
        "XL430-W250 (몸통이 축에서 뒤로, 판 위에 앉는다)",
        "배터리 Coms LC3094 (바닥 판 위, 윗판 밑). 자리는 어림",
        "ball caster (공 지름 19쯤)",
        "뒤 skid (바닥에서 3 뜸: 뒤로 넘어가는 것만 막는다)",
        f"우리 보드 (윗판 위 12 띄움, 밑면 z = {PCB_Z[0]:.0f}), antenna는 뒤로 6",
        "카메라 기둥 (윗판에 나사로)",
        f"S3Bat + Cam3660 (렌즈 z = {CAM_Z:.0f}, 위로 0 / 10 / 20° 자리)",
        "범퍼 (매트 가장자리가 먼저 닿는다)",
        f"무게 중심 (셈: 축 앞 {COG_X}, 높이 {COG_Z})",
    ])
    s.text(880, 330, f"층: 바닥 판 z {BASE_Z[0]:.0f} ~ {BASE_Z[1]:.0f}, 윗판 z {DECK_Z[0]:.0f} ~ {DECK_Z[1]:.0f}", 12)
    floor10 = CAM_Z / tan(radians(VFOV / 2 - CAM_TILT))
    s.text(880, 350, f"위로 10°일 때 바닥은 {floor10 / 1000:.2f} m 앞부터 보인다 (셈)", 12)
    s.text(880, 402, "배치와 큰 치수만 정했다. 부품 형상은 다음 일이다.", 11, fill="#555")
    s.save("layout-side.svg")


# ====================================================================== 전기 블록 그림
def blocks() -> None:
    s = Svg(1260, 840)
    VB, V5, V3, SG = "#c0392b", "#d68910", "#1e8449", "#1f618d"  # 배터리 전압, 5 V, 3.3 V, 신호
    s.text(20, 28, "horicar 전기 블록 그림", 16, bold=True)
    # 범례
    for i, (c, w, name) in enumerate(((VB, 3.0, "배터리 전압 (9.0 ~ 12.6 V)"), (V5, 3.0, "5 V"), (V3, 3.0, "3.3 V"), (SG, 1.3, "신호"))):
        x = 230 + (0, 220, 300, 390)[i]
        s.line(x, 24, x + 34, 24, stroke=c, sw=w)
        s.text(x + 40, 28, name, 12)
    s.circle(740, 24, 4, fill="#333", stroke="#333")
    s.text(750, 28, "점: 이어진 곳.  둥글게 넘어가는 선: 이어지지 않고 엇갈린다", 12)

    def blk(x, y, w, h, title, sub="", fill="#fdfefe", stroke="#222"):
        s.rect(x, y, w, h, fill=fill, stroke=stroke, sw=1.4, rx=6)
        s.text(x + w / 2, y + (h / 2 + 4 if not sub else h / 2 - 3), title, 12, "middle", bold=True)
        if sub:
            s.text(x + w / 2, y + h / 2 + 13, sub, 10.5, "middle", "#444")

    def pw(pts, color, arrow=True):
        s.path(pts, stroke=color, sw=3.0, arrow=arrow)

    def dot(x, y, color):
        s.circle(x, y, 4.5, fill=color, stroke=color)

    def sg(pts, label="", lx=0, ly=0, both=False, dash=""):
        s.path(pts, stroke=SG, sw=1.3, arrow=True, dash=dash)
        if both:
            s.path(list(reversed(pts)), stroke=SG, sw=1.3, arrow=True, dash=dash)
        if label:
            s.text(lx, ly, label, 10.5, fill=SG)

    def raw(d, both=False):
        m = " marker-start='url(#arr)'" if both else ""
        s.add(f"<path d='{d}' fill='none' stroke='{SG}' stroke-width='1.3' marker-end='url(#arr)'{m}/>")

    # 보드 테두리
    s.rect(190, 60, 810, 750, fill="#f8f9f9", stroke="#1e8449", sw=2, rx=10)
    s.text(200, 78, "우리 보드 (2층, 80 x 70 mm)", 12, fill="#1e8449", bold=True)

    # 보드 밖
    EXT = "#eaeded"
    blk(20, 100, 150, 54, "배터리 LC3094", "DC 플러그. 쓸 때만 꽂는다", "#fef5e7")
    blk(20, 170, 150, 44, "가변 전원", "처음 켤 때", "#fef5e7")
    blk(1040, 155, 200, 60, "XL430-W250 둘", "+ 빈 자리 하나", EXT)
    blk(1040, 340, 200, 60, "S3Bat + Cam3660", "카메라 보드 (산 것)", EXT)
    blk(1040, 590, 200, 44, "PC", "SLAM, 명령", EXT)
    blk(20, 500, 150, 44, "PC의 USB", "펌웨어, log", EXT)
    blk(20, 640, 150, 44, "범퍼 스위치 둘", "", EXT)
    blk(20, 710, 150, 60, "나중 센서", "바닥 센서 등", EXT)

    # ---- 배터리 전압
    blk(210, 115, 100, 60, "J_PWR", "나사 단자 (하나만)")
    blk(340, 115, 90, 60, "F1", "PTC fuse 3 A")
    blk(460, 115, 150, 60, "Q1, Q2 + SW1", "역전압 보호 + 스위치")
    pw([(170, 127), (190, 127), (190, 135), (210, 135)], VB)
    pw([(170, 192), (190, 192), (190, 157), (210, 157)], VB)
    pw([(310, 145), (340, 145)], VB)
    pw([(430, 145), (460, 145)], VB)
    pw([(610, 145), (660, 145)], VB, arrow=False)
    pw([(660, 100), (660, 262)], VB, arrow=False)  # VBAT_SW 줄
    dot(660, 145, VB)
    s.text(664, 92, "VBAT_SW", 10.5, fill=VB)
    blk(720, 78, 150, 44, "나누기 → ADC", "VBAT_SENSE")
    pw([(660, 100), (720, 100)], VB)
    blk(720, 155, 150, 60, "Q3 (DXL_PWR_EN)", "∥ JP5 (손으로 켜기)")
    blk(900, 155, 80, 60, "J_DXL", "L, R, 3")
    pw([(660, 185), (720, 185)], VB)
    dot(660, 185, VB)
    pw([(870, 185), (900, 185)], VB)
    pw([(980, 172), (1040, 172)], VB)
    s.text(1004, 165, "전원", 10.5, fill=VB)
    sg([(980, 200), (1040, 200)], "DATA", 1006, 216, both=True)
    # buck: 오른쪽에서 왼쪽으로 흐른다
    blk(560, 240, 70, 44, "JP1", "점퍼")
    blk(380, 232, 150, 60, "5 V buck", "2 A급")
    pw([(660, 262), (630, 262)], VB)
    pw([(560, 262), (530, 262)], VB)

    # ---- 5 V
    pw([(380, 262), (345, 262), (345, 322)], V5, arrow=False)
    pw([(295, 322), (915, 322)], V5, arrow=False)  # 5V 줄
    dot(345, 322, V5)
    s.text(352, 314, "5V", 10.5, fill=V5)
    blk(260, 352, 70, 44, "JP2", "점퍼")
    pw([(295, 322), (295, 352)], V5)
    blk(725, 352, 135, 54, "half-duplex buffer", "3.3 V ↔ 5 V")
    pw([(820, 322), (820, 352)], V5)
    dot(820, 322, V5)
    blk(880, 352, 70, 44, "JP4", "점퍼")
    pw([(915, 322), (915, 352)], V5)
    blk(900, 422, 80, 200, "J_CAM", "1 x 6 핀")
    pw([(915, 396), (915, 422)], V5)
    pw([(980, 440), (1018, 440), (1018, 355), (1040, 355)], V5)
    s.text(984, 433, "5 V", 10.5, fill=V5)
    blk(260, 422, 150, 54, "D1, D2 (diode 둘)", "둘을 합친다 → 5V_SYS")
    pw([(295, 396), (295, 422)], V5)
    blk(210, 502, 100, 44, "J_USB", "USB-C")
    pw([(170, 514), (210, 514)], V5)
    pw([(270, 502), (270, 476)], V5)
    s.text(276, 494, "VBUS (USB의 5 V)", 10.5, fill=V5)
    blk(440, 422, 130, 54, "3.3 V LDO", "0.6 A급")
    pw([(410, 449), (440, 449)], V5)

    # ---- 3.3 V
    blk(590, 427, 60, 44, "JP3", "점퍼")
    pw([(570, 449), (590, 449)], V3)
    blk(520, 522, 250, 150, "ESP32-S3-WROOM-1", "WiFi, USB, UART x3, SPI, ADC", "#e8f8f5", "#117a65")
    pw([(650, 449), (680, 449), (680, 522)], V3)
    s.text(654, 441, "3V3", 10.5, fill=V3)

    # ---- 신호
    sg([(750, 522), (750, 406)], "TXD, RXD, TX_EN", 757, 470, both=True)
    raw("M860,379 L876,379 L876,328 A6,6 0 0 1 876,316 L876,240 L940,240 L940,215", both=True)
    s.text(882, 256, "DATA (5 V)", 10.5, fill=SG)
    raw("M703,522 L703,328 A6,6 0 0 1 703,316 L703,232 L740,232 L740,215")
    s.text(709, 290, "DXL_PWR_EN", 10.5, fill=SG)
    sg([(900, 547), (770, 547)], "SYNC (frame마다)", 790, 541)
    sg([(770, 575), (900, 575)], "UART", 790, 569, both=True)
    sg([(770, 603), (900, 603)], "WAKE (예비)", 790, 597)
    sg([(980, 480), (1028, 480), (1028, 385), (1040, 385)], "SYNC, UART, WAKE", 1034, 440, both=True)
    blk(330, 582, 130, 54, "IMU", "SPI + INT, 3.3 V")
    sg([(460, 609), (520, 609)], "", both=True)
    sg([(310, 532), (480, 532), (480, 552), (520, 552)], "D+, D-", 330, 526, both=True)
    blk(330, 652, 130, 44, "J_DBG", "UART0 (예비 길)")
    sg([(460, 674), (490, 674), (490, 652), (520, 652)], "", both=True)
    blk(540, 712, 100, 44, "BOOT, EN", "버튼")
    blk(660, 712, 110, 44, "LED, 버튼", "상태")
    sg([(590, 712), (590, 672)])
    sg([(715, 672), (715, 712)], "", both=True)
    blk(210, 632, 90, 44, "J_BUMP", "")
    sg([(170, 662), (190, 662), (190, 654), (210, 654)])
    sg([(300, 644), (316, 644), (316, 567), (500, 567), (500, 582), (520, 582)])
    blk(210, 702, 90, 60, "J_EXP, J_I2C", "GPIO 넷, I2C")
    sg([(170, 740), (210, 740)], "", both=True)
    sg([(300, 732), (505, 732), (505, 662), (520, 662)])
    s.text(310, 726, "ADC 되는 핀 넷, I2C", 10.5, fill=SG)
    # WiFi
    sg([(770, 652), (1018, 652), (1018, 620), (1040, 620)], "WiFi: 명령, 바퀴와 IMU 값", 790, 646, both=True, dash="5 4")
    sg([(1140, 400), (1140, 590)], "WiFi: 영상", 1147, 500, dash="5 4")
    # 설명
    s.text(200, 782, "JP1~JP4는 꽂아야 이어진다 (처음 켤 때 하나씩 꽂는다). JP5는 평소 비워 두고, 꽂으면 Q3 없이 바퀴 전원이 켜진다.", 11, fill="#333")
    s.text(200, 800, "5 V는 J_EXP에도, 3.3 V는 IMU·받기 buffer·J_I2C·J_EXP에도 간다 (선은 그리지 않았다).", 11, fill="#333")
    s.save("electrical-blocks.svg")


# ====================================================================== 보드 자리 그림
def floorplan() -> None:
    K = 8.0
    ox, oy = 200.0, 130.0
    BW, BH, RAIL = 80.0, 70.0, 5.0
    s = Svg(1280, 880)

    def U(u):  # 보드의 뒤 -> 앞이 왼쪽 -> 오른쪽
        return ox + u * K

    def V(v):  # v = 0이 차의 오른쪽 변, 70이 왼쪽 변 (그림에서는 위)
        return oy + (BH - v) * K

    def box(u0, u1, v0, v1, name, fill="#fdfefe", stroke="#222", size=11, sub=""):
        s.rect(U(u0), V(v1), (u1 - u0) * K, (v1 - v0) * K, fill=fill, stroke=stroke, sw=1.2, rx=3)
        cy = V((v0 + v1) / 2) + (0 if sub else 4)
        s.text(U((u0 + u1) / 2), cy, name, size, "middle", bold=True)
        if sub:
            s.text(U((u0 + u1) / 2), cy + 13, sub, 9.5, "middle", "#444")

    s.text(20, 28, "우리 보드의 자리 그림 (위에서 봄, 차의 앞이 오른쪽, 치수 mm. 배치의 안이고 단계 7에서 굳힌다)", 15, bold=True)
    # edge rail (조립 뒤 떼어 낸다)과 fiducial
    for v0 in (BH, -RAIL):
        s.rect(U(0), V(v0 + RAIL), BW * K, RAIL * K, fill="#eeeeee", stroke="#888", sw=1.0, dash="6 3")
    s.text(U(17), V(BH + RAIL) + 25, "edge rail 5 (조립 뒤 떼어 낸다)", 10.5, fill="#555")
    s.text(U(40), V(-RAIL) - 13, "edge rail 5", 10.5, "middle", "#555")
    for u, v in ((4, BH + 2.5), (76, BH + 2.5), (4, -2.5)):
        s.circle(U(u), V(v), 1.5 * K, fill="#fff", stroke="#888", sw=0.8)
        s.circle(U(u), V(v), 0.5 * K, fill="#555", stroke="#555")
    s.text(U(8.5), V(-2.5) + 4, "fiducial 셋", 10, fill="#555")
    # 보드
    s.rect(U(0), V(BH), BW * K, BH * K, fill="#eafaf1", stroke="#1e8449", sw=2.2, rx=8)
    # antenna 둘레
    s.rect(U(-21), V(77), 36 * K, 42 * K, fill="#f5b7b1", stroke="#a93226", sw=1.0, dash="6 4", op=0.22)
    s.text(U(-20), V(35) + 14, "antenna 둘레 15:", 10.5, fill="#a93226")
    s.text(U(-20), V(35) + 28, "module 말고는 쇠붙이와", 10.5, fill="#a93226")
    s.text(U(-20), V(35) + 42, "선을 두지 않는다", 10.5, fill="#a93226")
    # 서보 플러그가 올라오는 윗판 구멍 (보드 밑)
    for v0, v1 in ((-7.0, 9.0), (61.0, 77.0)):
        s.rect(U(45), V(v1), 22 * K, (v1 - v0) * K, stroke="#2874a6", sw=1.2, dash="4 3")
    s.text(U(68), V(77) + 12, "윗판 구멍 (서보 플러그)", 10, fill="#2874a6")
    s.text(U(68), V(-7) - 4, "윗판 구멍 (서보 플러그)", 10, fill="#2874a6")
    for u, v in ((4, 4), (76, 4), (76, 66), (34, 66)):
        s.circle(U(u), V(v), 3.0 * K, fill="#fff", stroke="#999", sw=0.8, dash="3 3")
        s.circle(U(u), V(v), 1.6 * K, fill="#fff", stroke="#555")
    # module (18 x 25.5, antenna 6이 뒤 변 밖으로)
    box(0, 19.5, 50, 68, "ESP32-S3-WROOM-1", "#d6eaf8", "#2874a6", size=10.5, sub="18 x 25.5")
    s.rect(U(-6), V(68), 6 * K, 18 * K, fill="#f5b7b1", stroke="#a93226", sw=1.2)
    s.text(U(-3), V(59) + 4, "ant.", 10, "middle", "#641e16")
    # 뒤 변
    box(0, 8, 22, 31, "J_USB", "#fdebd0", sub="USB-C")
    box(0, 7, 9, 17, "SW1", "#fdebd0", sub="전원")
    box(9, 14, 9, 17, "LED", "#fdebd0", size=9.5)
    box(22, 28, 60, 64, "EN", "#fdebd0", size=9.5)
    box(22, 28, 53, 57, "BOOT", "#fdebd0", size=9.5)
    box(22, 33, 45, 49, "J_DBG", "#fdebd0", size=9.5)
    box(10, 20, 32, 37.5, "J_EXP", "#d6eaf8", size=10)
    box(10, 18, 1, 6, "J_I2C", "#d6eaf8", size=10)
    # 전원 (앞 오른쪽에서 뒤로 흐른다)
    box(70, 80, 10, 20, "J_PWR", "#fadbd8", sub="나사 단자")
    box(61, 68, 10, 17, "F1", "#fadbd8")
    box(61, 69, 20, 28, "Q1 Q2", "#fadbd8", size=10)
    box(33, 48, 3, 16, "5 V buck", "#fadbd8", sub="IC, inductor, 캐패시터")
    box(20, 30, 6, 16, "LDO", "#fadbd8", sub="D1 D2")
    box(22, 48, 20, 27, "JP1 JP2 JP3 JP4 + TP 핀 줄", "#f9e79f", sub="위에서 손이 닿게")
    # 가운데
    box(34, 42, 34, 42, "IMU", "#e8daef", sub="가운데")
    box(46, 60, 30, 46, "DXL buffer, Q3", "#d5f5e3", size=10)
    box(62, 68, 31, 37, "JP5", "#f9e79f", size=10)
    # 바퀴 커넥터: 좌우로 나눈다
    box(50, 60, 63.5, 69, "J_DXL_L", "#d5f5e3", size=10)
    box(50, 60, 1, 6.5, "J_DXL_R", "#d5f5e3", size=10)
    box(64, 70, 44, 54, "J_DXL3", "#d5f5e3", size=9, sub="빈 자리")
    # 앞 변
    box(74.5, 80, 26, 42, "J_CAM", "#d6eaf8", size=9.5, sub="1 x 6")
    box(74.5, 80, 46, 57, "J_BUMP", "#d6eaf8", size=8)
    # 방향과 치수
    s.line(U(30), V(-14), U(60), V(-14), sw=1.6, arrow=True)
    s.text(U(45), V(-14) + 18, "차의 앞", 12, "middle")
    s.text(U(-8), V(8), "뒤 변", 12, "end")
    s.text(U(-8), V(8) + 16, "(손이 닿는 쪽)", 10.5, "end", "#555")
    s.text(U(80) + 8, V(35), "앞 변", 12)
    s.text(U(80) + 8, V(35) + 16, "(배터리,", 10.5, fill="#555")
    s.text(U(80) + 8, V(35) + 30, "카메라 쪽)", 10.5, fill="#555")
    s.line(U(0), V(-9), U(80), V(-9), stroke="#555", sw=0.8, arrow=True)
    s.line(U(80), V(-9), U(0), V(-9), stroke="#555", sw=0.8, arrow=True)
    s.text(U(14), V(-9) - 5, "80", 11, "middle", "#333")
    s.line(U(88), V(0), U(88), V(70), stroke="#555", sw=0.8, arrow=True)
    s.line(U(88), V(70), U(88), V(0), stroke="#555", sw=0.8, arrow=True)
    s.text(U(88) + 6, V(60), "70", 11, fill="#333")
    # 범례
    lx, ly = 970, 190
    for i, (c, name) in enumerate((("#fadbd8", "전원 (앞 오른쪽에 모은다)"), ("#f9e79f", "점퍼와 test point"),
                                    ("#d5f5e3", "DYNAMIXEL (좌우 변에 하나씩)"), ("#d6eaf8", "MCU, 카메라와 확장"),
                                    ("#fdebd0", "USB, 스위치, 버튼, LED"), ("#e8daef", "IMU"))):
        s.rect(lx, ly + i * 24, 16, 12, fill=c, stroke="#333", sw=0.8)
        s.text(lx + 24, ly + i * 24 + 11, name, 12)
    s.text(lx, ly + 170, "구멍: M3 넷 (점선 원: 나사 머리 자리)", 12)
    s.text(lx, ly + 192, "부품은 모두 윗면", 12)
    s.text(lx, ly + 214, "아랫면은 거의 통째로 GND", 12)
    s.text(lx, ly + 236, "buck은 antenna와 IMU에서 멀리", 12)
    s.text(lx, ly + 258, "rail은 좌우 변, antenna는 뒤 변 밖", 12)
    s.save("board-floorplan.svg")


if __name__ == "__main__":
    top_view()
    side_view()
    blocks()
    floorplan()
