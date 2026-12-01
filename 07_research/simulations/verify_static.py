"""静的な魔力場の解析解を、動径方程式の差分解と突き合わせる。

単位: 4*pi*eps_M = 1、kappa = 1（距離は到達長 lambda_M を単位とする）。
u(r) = r * phi(r) とおくと、球対称の (nabla^2 - kappa^2) phi = -rho/eps は
    u'' - kappa^2 u = -r rho / eps
になる。境界条件は u(0) = 0、u(L) = 0（L は到達長の数十倍）。

検算する対象:
  1. 球殻のポテンシャル（static_fields.qmd, eq-shell）
  2. 球殻の容量（energy.qmd, eq-capacity）
  3. 静的エネルギーの二通りの表式（energy.qmd, eq-static-energy）
  4. 魔導体球の容量（interaction_with_matter.qmd, eq-conductor-capacity）

すべての検査に通れば終了コード 0。
"""

import sys
import numpy as np

EPS = 1.0 / (4.0 * np.pi)
KAPPA = 1.0
L = 40.0
N = 400_000
TOL = 2e-3


def thomas(a, b, c, d):
    """三重対角方程式 a[i] x[i-1] + b[i] x[i] + c[i] x[i+1] = d[i] を解く。"""
    n = len(d)
    cp = np.empty(n)
    dp = np.empty(n)
    cp[0] = c[0] / b[0]
    dp[0] = d[0] / b[0]
    for i in range(1, n):
        m = b[i] - a[i] * cp[i - 1]
        cp[i] = c[i] / m
        dp[i] = (d[i] - a[i] * dp[i - 1]) / m
    x = np.empty(n)
    x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def solve_u(r, h, rhs, u_left=0.0):
    """内部点で u'' - kappa^2 u = rhs を解く。u(r[0]) = u_left、u(L) = 0。"""
    n = len(r)
    a = np.full(n, 1.0 / h**2)
    c = np.full(n, 1.0 / h**2)
    b = np.full(n, -2.0 / h**2 - KAPPA**2)
    d = rhs.copy()
    d[0] -= a[0] * u_left
    a[0] = 0.0
    c[-1] = 0.0
    return thomas(a, b, c, d)


def field_energy(r, phi):
    """(eps/2) * integral (E^2 + kappa^2 phi^2) dV を台形則で求める。"""
    E = -np.gradient(phi, r)
    integrand = (E**2 + KAPPA**2 * phi**2) * 4.0 * np.pi * r**2
    return 0.5 * EPS * np.trapezoid(integrand, r)


def shell_exact(r, Q, R):
    k = KAPPA
    pre = Q / (4.0 * np.pi * EPS)
    inside = pre * np.exp(-k * R) / (k * R) * np.sinh(k * r) / r
    outside = pre * np.sinh(k * R) / (k * R) * np.exp(-k * r) / r
    return np.where(r < R, inside, outside)


def check_shell(R, Q=1.0):
    h = L / N
    r = h * np.arange(1, N)
    i = int(round(R / h)) - 1
    R_grid = r[i]
    rhs = np.zeros_like(r)
    # 面密度 Q/(4 pi R^2) を幅 h の 1 セルに載せる: -r rho/eps
    rhs[i] = -R_grid * (Q / (4.0 * np.pi * R_grid**2 * h)) / EPS
    u = solve_u(r, h, rhs)
    phi = u / r

    mask = (r > 0.05 * R_grid) & (r < 8.0) & (np.abs(r - R_grid) > 3 * h)
    exact = shell_exact(r[mask], Q, R_grid)
    err_phi = np.max(np.abs(phi[mask] - exact)) / np.max(np.abs(exact))

    C_exact = 4 * np.pi * EPS * R_grid * 2 * KAPPA * R_grid / (1 - np.exp(-2 * KAPPA * R_grid))
    C_num = Q / phi[i]
    err_C = abs(C_num - C_exact) / C_exact

    U_field = field_energy(r, phi)
    U_charge = 0.5 * Q * phi[i]
    err_U = abs(U_field - U_charge) / U_charge
    return err_phi, err_C, err_U


def check_conductor(R, phi0=1.0):
    h = L / N
    r = R + h * np.arange(1, int((L - R) / h))
    u = solve_u(r, h, np.zeros_like(r), u_left=phi0 * R)
    phi = u / r
    r_full = np.concatenate(([R], r))
    phi_full = np.concatenate(([phi0], phi))
    U_out = field_energy(r_full, phi_full)
    U_in = 0.5 * EPS * KAPPA**2 * phi0**2 * (4.0 / 3.0) * np.pi * R**3
    C_num = 2.0 * (U_out + U_in) / phi0**2
    kR = KAPPA * R
    C_exact = 4 * np.pi * EPS * R * (1 + kR + kR**2 / 3)
    return abs(C_num - C_exact) / C_exact


def main():
    ok = True
    print(f"{'test':<28}{'kappa R':>10}{'rel. error':>14}")
    for R in (0.1, 1.0, 4.0):
        e_phi, e_C, e_U = check_shell(R)
        for name, e in (("shell potential", e_phi), ("shell capacity", e_C), ("static energy identity", e_U)):
            flag = "ok" if e < TOL else "FAIL"
            ok &= e < TOL
            print(f"{name:<28}{R:>10.2f}{e:>14.2e}  {flag}")
    for R in (0.1, 1.0, 4.0):
        e = check_conductor(R)
        flag = "ok" if e < TOL else "FAIL"
        ok &= e < TOL
        print(f"{'conductor capacity':<28}{R:>10.2f}{e:>14.2e}  {flag}")
    print("all passed" if ok else "some checks FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
