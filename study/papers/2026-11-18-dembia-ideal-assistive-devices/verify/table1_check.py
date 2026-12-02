"""Dembia et al. (2017) Table 1 내부 정합성 검산.

입력은 논문 Table 1의 평균값(피험자 7명 평균)이며 원자료는 사용하지 않는다.
실행: python3 table1_check.py
"""

# device: (a 상대 감소 %, b 절대 감소 W/kg, c 최대 양의 출력, d 평균 양의 출력,
#          e 평균 음의 출력, f 보고된 b/c, g 보고된 b/d)
TABLE1 = {
    "hip abduction": (12.9, 0.93, 1.61, 0.42, -0.27, 0.63, 2.37),
    "hip flexion": (18.2, 1.33, 3.30, 1.04, -0.29, 0.42, 1.29),
    "hip extension": (4.9, 0.36, 2.45, 0.57, -0.00, 0.15, 0.62),
    "knee flexion": (13.2, 0.96, 3.79, 1.10, -0.37, 0.26, 0.89),
    "knee extension": (2.8, 0.21, 1.05, 0.17, -0.17, 0.19, 1.18),
    "ankle plantarflexion": (8.6, 0.65, 4.34, 0.51, -0.18, 0.15, 1.26),
    "ankle dorsiflexion": (5.2, 0.38, 3.56, 0.60, -0.25, 0.11, 0.64),
}

# 본문 값: 부하 조건 정규화 대사율 5.77 W/kg/(m/s), 부하 보행 속도 1.27 m/s
BASELINE = 5.77 * 1.27

print(f"본문 기준 무보조 대사율 = 5.77 x 1.27 = {BASELINE:.2f} W/kg\n")
print(f"{'device':22s} {'b/a 기준선':>10s} {'b/c':>6s} {'보고 f':>6s} {'b/d':>6s} {'보고 g':>6s}")
for name, (a, b, c, d, e, f, g) in TABLE1.items():
    print(f"{name:22s} {b / (a / 100):10.2f} {b / c:6.2f} {f:6.2f} {b / d:6.2f} {g:6.2f}")

a, b, c, d, e, f, g = TABLE1["hip abduction"]
print(f"\nhip abduction 양/음 평균 출력 비 = {d / abs(e):.2f} (본문 1.6)")
print(f"부하 38 kg의 대사율 증가: 시뮬레이션 40% -> {40 / 38:.2f} %/kg, 호흡가스 48% -> {48 / 38:.2f} %/kg")
print(f"5% 절감의 부하 환산: {5 / (48 / 38):.1f} kg(호흡가스 기준), {5 / (40 / 38):.1f} kg(시뮬레이션 기준)")
