"""Han et al. (2026) 본문 수치 내부 정합성 검산.
입력: Fig. 8A 막대 위 감소율(%), Table 3 회귀계수, Table 5 M 패턴, Fig. 7B 설정값.
원자료는 비공개(요청 시 제공)이므로 논문에 인쇄된 값만 사용한다."""
import numpy as np
from scipy import stats

# Fig. 8A: 무보조 대비 근활성 감소율(%), 행 = gv1..gv5
red = {
    "EO2": [15.7, 26.9, 26.5, 29.0, 35.0],
    "EO4": [13.2, 41.7, 32.6, 41.1, 42.8],
    "M":   [11.3, 33.8, 35.9, 25.4, 36.0],
    "MO2": [10.2, 40.8, 37.1, 35.0, 42.0],
}
red = {k: np.array(v) for k, v in red.items()}

print("== 1. 평균 감소율 (본문 26.6 / 34.3 / 28.5 / 33.0) ==")
for k, v in red.items():
    print(f"{k}: 전체 {v.mean():.2f}  | 참가자1(gv5) 제외 {v[:4].mean():.2f}  | 조건 간 SD {v.std(ddof=1):.1f}")
print(f"MO2-EO2 = {red['MO2'].mean()-red['EO2'].mean():.2f}p, 상대 {100*(red['MO2'].mean()/red['EO2'].mean()-1):.1f}%")
print(f"EO4-MO2 = {red['EO4'].mean()-red['MO2'].mean():.2f}p, 상대 {100*(1-red['MO2'].mean()/red['EO4'].mean()):.1f}%")

print("\n== 2. 무보조 대비 단일표본 t (본문 p: EO2 .0010, EO4 .0035, M .0038, MO2 .0048) ==")
for k, v in red.items():
    t, p = stats.ttest_1samp(v, 0)
    print(f"{k}: t={t:.2f}, p={p:.4f}")

print("\n== 3. Table 6 쌍별 비교 (n=5, df=4) ==")
for a, b in [("EO4","EO2"),("M","EO2"),("MO2","EO2"),("M","EO4"),("MO2","EO4"),("MO2","M")]:
    d = red[a]-red[b]
    t, p = stats.ttest_1samp(d, 0)
    h = stats.t.ppf(0.975, 4)*d.std(ddof=1)/np.sqrt(5)
    print(f"{a}-{b}: 평균 {d.mean():+.1f}, 95% CI [{d.mean()-h:.1f}, {d.mean()+h:.1f}], p={p:.4f}, 조건별 {np.round(d,1)}")

print("\n== 4. gv1 제외 시 (평지 조건이 결과에 미치는 영향, 논문에 없는 계산) ==")
for a, b in [("MO2","EO2"),("MO2","EO4"),("MO2","M")]:
    d = (red[a]-red[b])[1:]
    t, p = stats.ttest_1samp(d, 0)
    print(f"{a}-{b}: 평균 {d.mean():+.1f}, p={p:.4f} (n=4)")

print("\n== 5. Table 3 계수로 검증 조건의 곡면 매개변수 재계산 ==")
names = ["T*", "tau*", "sigT", "sigTau", "betaT", "betaTau"]
A = np.array([
    [26.87, -36.98, -1.44, 21.78, 1.63, 0.05],
    [-0.51, 1.35, 0.05, -0.52, -0.04, 0.00],
    [-2.38, 4.56, 0.28, -1.77, -0.22, -0.01],
    [1.19, -1.07, -0.21, 0.37, 0.01, 0.03],
    [-11.43, 25.05, 0.73, -12.57, -0.81, -0.01],
    [-12.69, 21.80, 0.22, -9.34, -0.55, 0.04],
])
gv = [(1.3,0),(1.3,2),(1.1,4),(0.9,6),(0.9,8)]
M_paper = [(15.6,0.362),(17.2,0.356),(14.8,0.363),(13.2,0.361),(14.6,0.394)]   # Table 5
sig0_paper = [0.24,0.15,0.18,0.25,0.35]                                          # Fig. 7B
for (v,p),(Tm,tm),s0 in zip(gv, M_paper, sig0_paper):
    psi = np.array([1, v, p, v*v, v*p, p*p])
    th = A@psi
    prod = th[2]*th[3]
    s = 0.5*np.sqrt(prod) if prod > 0 else float("nan")
    print(f"g=({v},{p}): " + ", ".join(f"{n}={x:.3f}" for n,x in zip(names,th)) +
          f" | 논문 M=({Tm},{tm}), 재계산 sigma0={s:.2f} vs 논문 {s0}")

print("\n== 6. 계수 반올림(소수 2자리)이 T*에 주는 최대 오차 ==")
for (v,p) in gv:
    psi = np.array([1, v, p, v*v, v*p, p*p])
    print(f"g=({v},{p}): T* ±{0.005*np.abs(psi).sum():.2f}%p, tau* ±{0.005*np.abs(psi).sum():.3f} Nm/kg")

print("\n== 7. 온라인 평가 예산 ==")
print("세대당 후보 6개 x 20보 = 120보. EO4 = 480보, MO2 = 240보")
print("모델 구축: 12조건 x 36패턴 x 30보 =", 12*36*30, "보 (+조건별 2분 무보조)")
print("세대당 3~5분 기준, 2세대 절감 = 6~10분/조건")
