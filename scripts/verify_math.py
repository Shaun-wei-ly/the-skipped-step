# -*- coding: utf-8 -*-
"""
最速降线 / 变分法短片 —— 数学核验 + 引擎数据生成（v2）

验证：
  1) 一般恒等式：d/dx(L - y' L_y') = L_x + y' * (E-L)   [有限差分数值核验]
  2) 最速降线：L - y'L_y' = 1/(sqrt(2gy) sqrt(1+y'^2))   [sympy 化简]
  3) 摆线：y = a(1-cosθ), x = a(θ-sinθ) 满足 y(1+y'^2)=2a  [sympy 化简]
  4) 端点求解、三条候选路径时间、赛跑轨迹、相平面等值线
  5) 生成引擎数据 JS
"""
import json
import os

import numpy as np
import sympy as sp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
OUT_JS = os.path.join(PROJ, "02-讲习引擎-试作", "data", "brachistochrone.js")
OUT_LOG = os.path.join(PROJ, "01-企划", "数学核验.log")

G = 9.81
X1, Y1 = 2.0, 1.0

log = []


def note(s):
    print(s)
    log.append(str(s))


# 1) 一般恒等式：数值核验 -------------------------------------------------
def check_identity_numeric():
    """
    L(x,y,p) = sin x + y^2 + p^2 + x y p, y(x)=cos x
    比较 d/dx(L - p Lp) 与 Lx + p*(Ly - d/dx Lp)（有限差分）
    """
    def L(x, y, p):
        return np.sin(x) + y**2 + p**2 + x * y * p

    def Lx_fd(x, y, p, h=1e-6):
        return (L(x + h, y, p) - L(x - h, y, p)) / (2 * h)

    def Ly_fd(x, y, p, h=1e-6):
        return (L(x, y + h, p) - L(x, y - h, p)) / (2 * h)

    def Lp_fd(x, y, p, h=1e-6):
        return (L(x, y, p + h) - L(x, y, p - h)) / (2 * h)

    def y(x):
        return np.cos(x)

    def p(x):
        return -np.sin(x)

    errs = []
    for x0 in (0.3, 1.1, 2.0, 2.7):
        h = 1e-6
        # belt = L - p*Lp
        def belt(x):
            return L(x, y(x), p(x)) - p(x) * Lp_fd(x, y(x), p(x))

        def el(x):
            # Ly - d/dx Lp
            dLp = (Lp_fd(x + h, y(x + h), p(x + h)) - Lp_fd(x - h, y(x - h), p(x - h))) / (2 * h)
            return Ly_fd(x, y(x), p(x)) - dLp

        lhs = (belt(x0 + h) - belt(x0 - h)) / (2 * h)
        rhs = Lx_fd(x0, y(x0), p(x0)) + p(x0) * el(x0)
        errs.append(abs(lhs - rhs))
    note(f"[数值] 一般恒等式 d/dx(L-pLp) = Lx + p·(E-L) 最大误差 {max(errs):.2e}"
         f"（有限差分，L=sin x+y²+p²+xyp, y=cos x）")
    note("[推导] 展开：d/dx(L-pLp) = Lx + Ly·p + Lp·y'' - y''Lp - p·d/dx(Lp)")
    note("        = Lx + p·(Ly - d/dx Lp)  ⇒ 若 Lx=0 且满足 E-L，则 d/dx(L-pLp)=0")


# 2) sympy 化简 -----------------------------------------------------------
def symbolic_checks():
    g = sp.symbols("g", positive=True)
    yy = sp.symbols("yy", positive=True)
    pp = sp.symbols("pp", real=True)
    Lc = sp.sqrt(1 + pp**2) / sp.sqrt(2 * g * yy)
    belt_c = sp.simplify(Lc - pp * sp.diff(Lc, pp))
    target = 1 / (sp.sqrt(2 * g * yy) * sp.sqrt(1 + pp**2))
    note(f"[sympy] L - p·L_p - 1/(sqrt(2gy)sqrt(1+p²)) = {sp.simplify(belt_c - target)}")

    th, a = sp.symbols("theta a", positive=True)
    yc = a * (1 - sp.cos(th))
    xc = a * (th - sp.sin(th))
    dydx = sp.simplify(sp.diff(yc, th) / sp.diff(xc, th))
    note(f"[sympy] 摆线 y'(θ) = {dydx}")
    note(f"[sympy] 摆线 y(1+y'²) - 2a = {sp.simplify(yc * (1 + dydx**2) - 2 * a)}")
    note(f"[sympy] dx/dθ = a(1-cosθ) = {sp.simplify(sp.diff(xc, th))}（= y/a·a）")


# 3) 端点与三条路径 -------------------------------------------------------
def endpoint_and_paths():
    # 小 θ 时 (θ-sinθ)/(1-cosθ) ~ θ/3，用级数避免 0/0
    def ratio_f(th):
        if abs(th) < 1e-3:
            return th / 3.0 - X1 / Y1
        return (th - np.sin(th)) / (1 - np.cos(th)) - X1 / Y1

    theta1 = brentq(ratio_f, 1e-3, 2 * np.pi - 1e-3)
    a = Y1 / (1 - np.cos(theta1))
    note(f"[数值] 端点 ({X1},{Y1}) -> θ1 = {theta1:.6f} rad ({np.degrees(theta1):.3f}°), a = {a:.6f}")

    th = np.linspace(0, theta1, 240)
    cx = a * (th - np.sin(th))
    cy = a * (1 - np.cos(th))
    lx = np.linspace(0, X1, 160)
    ly = (Y1 / X1) * lx

    # 圆弧候选：圆心在 AB 垂直平分线上，取滑行时间接近 1.18s、且 y≥0 的
    mid = np.array([X1 / 2, Y1 / 2])
    perp = np.array([-Y1, X1]) / np.hypot(X1, Y1)

    def arc_info(t):
        c = mid + perp * t
        r = np.hypot(c[0], c[1])
        ang_a = np.arctan2(-c[1], -c[0])
        ang_b = np.arctan2(Y1 - c[1], X1 - c[0])
        dang = (ang_b - ang_a + np.pi) % (2 * np.pi) - np.pi
        angs = ang_a + np.linspace(0, dang, 500)
        xs = c[0] + r * np.cos(angs)
        ys = c[1] + r * np.sin(angs)
        return c, r, angs, xs, ys

    def arc_time(t):
        c, r, angs, xs, ys = arc_info(t)
        if np.any(ys < -1e-9):
            return 1e9
        ds = np.hypot(np.diff(xs), np.diff(ys))
        h = np.maximum((ys[:-1] + ys[1:]) / 2, 1e-9)
        return float(np.sum(ds / np.sqrt(2 * G * h)))

    best = None
    for t in np.linspace(0.2, 8.0, 400):
        T = arc_time(t)
        if T > 1e8:
            continue
        if best is None or abs(T - 1.18) < abs(best[0] - 1.18):
            best = (T, t)
    T_arc, t_arc = best
    c_arc, r_arc, angs_arc, ax, ay = arc_info(t_arc)
    note(f"[数值] 圆弧: 圆心 ({c_arc[0]:.4f},{c_arc[1]:.4f}), R={r_arc:.4f}, T={T_arc:.6f}s")

    # 直线解析时间：s(t)=½ g sinα t²
    S = np.hypot(X1, Y1)
    T_str = np.sqrt(2 * S * S / (G * Y1))
    # 摆线解析时间：θ(t)=sqrt(g/a) t
    T_cyc = theta1 * np.sqrt(a / G)
    note(f"[数值] T_cycloid = {T_cyc:.6f}s, T_straight = {T_str:.6f}s, 比值 = {T_cyc/T_str:.4f}")

    return dict(theta1=theta1, a=a, T_cyc=T_cyc, T_str=T_str, T_arc=T_arc,
                cx=cx, cy=cy, lx=lx, ly=ly, ax=ax, ay=ay,
                circle=dict(cx=float(c_arc[0]), cy=float(c_arc[1]), r=float(r_arc)),
                theta1_arc=float(abs(angs_arc[-1] - angs_arc[0])))


# 4) 赛跑轨迹 -------------------------------------------------------------
def race_data(P):
    a = P["a"]
    T_c, T_s = P["T_cyc"], P["T_str"]
    t = np.linspace(0, T_c, 320)
    th = np.sqrt(G / a) * t
    cyc = [[float(ti), float(a * (th_i - np.sin(th_i))), float(a * (1 - np.cos(th_i)))]
           for ti, th_i in zip(t, th)]
    t2 = np.linspace(0, T_s, 320)
    S = np.hypot(X1, Y1)
    s = 0.5 * G * (Y1 / S) * t2**2
    frac = np.clip(s / S, 0, 1)
    lin = [[float(ti), float(fr * X1), float(fr * Y1)] for ti, fr in zip(t2, frac)]
    return dict(cycloid=cyc, straight=lin)


# 5) 相平面等值线 ---------------------------------------------------------
def contour_data(P):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    a, th1 = P["a"], P["theta1"]
    th0 = np.pi / 2
    y0 = a * (1 - np.cos(th0))
    p0 = np.sin(th0) / (1 - np.cos(th0))
    F0 = 1 / (np.sqrt(2 * G * y0) * np.sqrt(1 + p0**2))
    note(f"[数值] 守恒量 F = L - p·L_p = {F0:.6f}")

    Y, Pp = np.meshgrid(np.linspace(0.004, 1.12, 460), np.linspace(-1.6, 4.0, 400))
    F = 1 / (np.sqrt(2 * G * Y) * np.sqrt(1 + Pp**2))
    levels = [F0 * k for k in (0.55, 0.72, 0.88, 1.0, 1.14, 1.32, 1.55)]
    fig, ax = plt.subplots()
    cs = ax.contour(Y, Pp, F, levels=levels)
    segs = cs.allsegs
    plt.close(fig)
    contour_polys = []
    for lev, seg_list in zip(levels, segs):
        polys = []
        for seg in seg_list:
            if len(seg) > 4:
                polys.append([[float(v), float(u)] for v, u in seg])
        contour_polys.append({"value": float(lev), "polys": polys})
    note(f"[数值] 等值线 {sum(len(c['polys']) for c in contour_polys)} 条")

    th = np.linspace(0.035, th1, 420)
    ys = a * (1 - np.cos(th))
    ps = np.sin(th) / (1 - np.cos(th))
    traj = [[float(yy), float(pp)] for yy, pp in zip(ys, ps) if -1.6 <= pp <= 4.0]
    return dict(F0=float(F0), contours=contour_polys, trajectory=traj)


# 6) 边界条件：二分法求解 θ₁（供动画展示） -------------------------------
def solver_data(P):
    target = X1 / Y1
    lo, hi = 0.1, 2 * np.pi - 0.1
    its = []
    for k in range(40):
        mid = 0.5 * (lo + hi)
        f = (mid - np.sin(mid)) / (1 - np.cos(mid)) - target
        its.append({"k": k, "theta": float(mid), "f": float(f)})
        if abs(hi - lo) < 1e-12:
            break
        if f > 0:
            hi = mid
        else:
            lo = mid
    theta1 = 0.5 * (lo + hi)
    a = Y1 / (1 - np.cos(theta1))
    note(f"[数值] 二分法: {len(its)} 次迭代, θ₁={theta1:.10f}, a={a:.10f}")
    # 只保留前 10 次 + 最终
    keep = its[:10] + [{"k": len(its) - 1, "theta": float(theta1), "f": 0.0}]
    return {"iterations": keep, "theta1": float(theta1), "a": float(a)}


# 7) 等时性（tautochrone） ------------------------------------------------
def tautochrone_data(P):
    from scipy.integrate import solve_ivp

    a = P["a"]
    T_theory = np.pi * np.sqrt(a / G)
    starts = [0.35, 0.95, 1.55, 2.15, 2.7]
    beads = []
    for th_s in starts:
        def rhs(_t, state, th_s=th_s):
            c = (np.cos(th_s) - np.cos(state[0])) / max(1 - np.cos(state[0]), 1e-12)
            return [np.sqrt(G / a) * np.sqrt(max(c, 0.0))]

        def ev(_t, state, th_s=th_s):
            return state[0] - np.pi
        ev.terminal = True
        sol = solve_ivp(rhs, (0, 3.0), [th_s + 1e-6], events=ev,
                        rtol=1e-9, atol=1e-11, dense_output=True)
        T = float(sol.t_events[0][0])
        tt = np.linspace(0, T, 120)
        th = sol.sol(tt)[0]
        # 归一化时间 + 位置（x,y）
        samples = [[float(ti / T),
                    float(a * (th_i - np.sin(th_i))),
                    float(a * (1 - np.cos(th_i)))]
                   for ti, th_i in zip(tt, th)]
        beads.append({"th0": float(th_s), "T": T, "samples": samples})
        note(f"[数值] tautochrone: θ0={th_s:.2f}  T={T:.6f}s")
    note(f"[数值] T = π√(a/g) = {T_theory:.6f}s（与各起点一致）")
    return {"T_bottom": float(T_theory), "beads": beads}


# 8) 写出 JS --------------------------------------------------------------
def write_js(P, race, contour, solver, tautochrone):
    data = {
        "endpoint": [X1, Y1],
        "g": G,
        "a": P["a"],
        "theta1": P["theta1"],
        "theta1_arc": P["theta1_arc"],
        "times": {"cycloid": P["T_cyc"], "straight": P["T_str"], "arc": P["T_arc"]},
        "paths": {
            "straight": [[float(x), float(y)] for x, y in zip(P["lx"], P["ly"])],
            "arc": [[float(x), float(y)] for x, y in zip(P["ax"], P["ay"])],
            "cycloid": [[float(x), float(y)] for x, y in zip(P["cx"], P["cy"])],
        },
        "circle": P["circle"],
        "race": race,
        "contour": contour,
        "solver": solver,
        "tautochrone": tautochrone,
    }
    js = "/* 由 scripts/verify_math.py 自动生成，勿手改 */\nwindow.DATA = " + \
         json.dumps(data, ensure_ascii=False) + ";\n"
    with open(OUT_JS, "w", encoding="utf-8") as f:
        f.write(js)
    note(f"[输出] {OUT_JS}  ({len(js)/1024:.1f} KB)")


def write_log():
    with open(OUT_LOG, "w", encoding="utf-8") as f:
        f.write("\n".join(log) + "\n")
    print(f"[输出] {OUT_LOG}")


if __name__ == "__main__":
    check_identity_numeric()
    symbolic_checks()
    P = endpoint_and_paths()
    race = race_data(P)
    contour = contour_data(P)
    solver = solver_data(P)
    tautochrone = tautochrone_data(P)
    write_js(P, race, contour, solver, tautochrone)
    write_log()
