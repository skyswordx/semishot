"""第 6 章（非平衡载流子）习题精解 tex/tiku-ch06-noneq.tex 里的数值核对：
python3 -m unittest tests/test_tiku_noneq.py -v
只用标准库。每个测试对应一道题，注释里写题目编号。
"""
import math
import unittest

q = 1.602e-19          # C
kB = 1.380649e-23      # J/K
m0 = 9.109e-31         # kg
kT = 0.0259            # eV，300 K，手册取值
mu_n_si, mu_p_si = 1350.0, 480.0   # cm^2/(V s)，手册 漂移 一节的表
ni_si = 1.5e10         # cm^-3


def sig3(x):
    """保留三位有效数字"""
    return float(f"{x:.3g}")


def rel(a, b):
    return abs(a - b) / abs(b)


class Injection(unittest.TestCase):
    def test_Z49_1_steady(self):
        # dΔp/dt = g - Δp/τ 的解 gτ(1-e^{-t/τ})，代回方程检查
        g, tau = 1e17, 1e-6
        f = lambda t: g * tau * (1 - math.exp(-t / tau))
        t, h = 0.7e-6, 1e-12
        dfdt = (f(t + h) - f(t - h)) / (2 * h)
        self.assertLess(rel(dfdt, g - f(t) / tau), 1e-5)
        self.assertLess(rel(f(50 * tau), g * tau), 1e-12)

    def test_L5_3_photoconductivity(self):
        tau, rho0, g = 1e-6, 10.0, 1e22
        dp = g * tau
        self.assertEqual(sig3(dp), 1e16)
        s0 = 1 / rho0
        n0 = s0 / (q * mu_n_si)
        self.assertEqual(sig3(n0), 4.62e14)
        p0 = ni_si ** 2 / n0
        self.assertEqual(sig3(p0), 4.87e5)
        ds = dp * q * (mu_n_si + mu_p_si)
        self.assertEqual(sig3(ds), 2.93)
        s = s0 + ds
        self.assertEqual(sig3(s), 3.03)
        self.assertEqual(sig3(1 / s), 0.33)
        sp = (p0 + dp) * q * mu_p_si
        self.assertEqual(sig3(sp), 0.769)
        self.assertEqual(sig3(sp / s * 100), 25.4)
        self.assertGreater(dp, 10 * n0)  # 其实是大注入
        self.assertEqual(sig3(rho0 / (1 / s)), 30.3)


class QuasiFermi(unittest.TestCase):
    def test_X32_1(self):
        NA, tau_n, g, ni = 1e16, 10e-6, 1e18, 1e10
        dn = g * tau_n
        self.assertEqual(sig3(dn), 1e13)
        ef = kT * math.log(NA / ni)                 # Ei - EF
        self.assertEqual(sig3(ef), 0.358)
        efp = kT * math.log((NA + dn) / ni)         # Ei - EFp
        self.assertEqual(sig3(efp), 0.358)
        self.assertLess(efp - ef, 3e-5)             # 只差 2.6e-5 eV
        n0 = ni ** 2 / NA
        self.assertEqual(n0, 1e4)
        efn = kT * math.log((n0 + dn) / ni)         # EFn - Ei
        self.assertEqual(sig3(efn), 0.179)
        self.assertEqual(sig3(efn + ef), 0.537)
        # 课件取 k0T = 0.026
        self.assertEqual(round(0.026 * math.log(1e6), 2), 0.36)
        self.assertEqual(round(0.026 * math.log(1e3), 2), 0.18)

    def test_L5_7(self):
        ND, d, ni = 1e15, 1e14, ni_si
        ef = kT * math.log(ND / ni)
        efn = kT * math.log((ND + d) / ni)
        p0 = ni ** 2 / ND
        self.assertEqual(sig3(p0), 2.25e5)
        efp = kT * math.log((p0 + d) / ni)          # Ei - EFp
        self.assertEqual(sig3(ef), 0.288)
        self.assertEqual(sig3(efn), 0.29)
        self.assertEqual(sig3(efp), 0.228)
        self.assertEqual(sig3((efn - ef) * 1000), 2.47)   # meV
        self.assertEqual(sig3(ef + efp), 0.516)


class Recombination(unittest.TestCase):
    def test_X31_1(self):
        ND, tau_p, ni = 1e15, 5e-6, 1.5e10
        p0 = ni ** 2 / ND
        self.assertEqual(sig3(p0), 2.25e5)
        U = -p0 / tau_p
        self.assertEqual(sig3(U), -4.5e10)
        # 课件把 p0 写成 2.3e5，按它算也只是 -4.6e10，不是 -1.3e11
        self.assertEqual(sig3(-2.3e5 / tau_p), -4.6e10)
        # SRH 一般式在 p = 0、n = n0、Et = Ei、rn = rp 时
        Nt, r = 1e14, None
        r = 1 / (Nt * tau_p)
        n1 = p1 = ni
        Usrh = Nt * r * r * (0 - ni ** 2) / (r * (ND + n1) + r * (0 + p1))
        self.assertLess(rel(Usrh, U), 1e-4)
        # 对照：n、p 都被抽空时 G = ni/(τn+τp)
        G_both = ni / (2 * tau_p)
        self.assertEqual(sig3(G_both), 1.5e15)

    def test_X35_1(self):
        Nc, ND, NCu, tau = 1.04e19, 1e17, 1e15, 1e-7
        ecef = kT * math.log(Nc / ND)
        self.assertEqual(sig3(ecef), 0.12)
        ecef2 = kT * math.log(Nc / (ND - 3 * NCu))
        self.assertAlmostEqual(ecef2, 0.121, places=3)
        gap = 0.26 - ecef                     # 铜能级在 EF 以下多少
        self.assertEqual(sig3(gap), 0.14)
        occ = 1 / (1 + math.exp(-gap / kT))
        self.assertEqual(round(occ, 3), 0.995)
        rp = 1 / (NCu * tau)
        self.assertEqual(sig3(rp), 1e-8)
        vt = math.sqrt(3 * kB * 300 / (0.30 * m0)) * 100   # cm/s
        self.assertEqual(sig3(vt), 2.13e7)
        sigma = rp / vt
        self.assertEqual(sig3(sigma), 4.69e-16)
        # 课件的算法：m0 = 0.568e-15 eV s^2/cm^2，k0T = 0.026
        self.assertLess(rel(m0 * 1e-4 / q, 0.568e-15), 0.01)
        vt2 = math.sqrt(3 * 0.026 / (0.3 * 0.568e-15))
        self.assertEqual(sig3(vt2), 2.14e7)
        self.assertEqual(sig3(1 / (2.2e7 * 1e-7 * 1e15)), 4.55e-16)
        # v_th ∝ T^{1/2}：400 K 时寿命缩到 300 K 的 0.866
        self.assertEqual(sig3(math.sqrt(300 / 400)), 0.866)

    def test_X38_1(self):
        n0, ni = 1e15, ni_si
        for dE, ratio in ((0.0, 1.00), (0.3, 2.61), (0.4, 77.4)):
            n1 = ni * math.exp(dE / kT)
            p1 = ni * math.exp(-dE / kT)
            p0 = ni ** 2 / n0
            r = 1 + (n1 + p1) / (n0 + p0)
            r2 = 1 + 2 * ni * math.cosh(dE / kT) / (n0 + p0)
            self.assertLess(rel(r, r2), 1e-12)
            self.assertEqual(sig3(r), ratio)
        self.assertEqual(sig3(ni * math.exp(0.3 / kT)), 1.61e15)

    def test_L5_10_gold(self):
        Nt, rn, rp = 1e16, 6.3e-8, 1.15e-7
        self.assertEqual(sig3(1 / (Nt * rp)), 8.7e-10)
        self.assertEqual(sig3(1 / (Nt * rn)), 1.59e-9)

    def test_xsec_box(self):
        # 正文 俘获截面 公式框：v_th ≈ 1e7 cm/s，金在硅中 r_p = 1.15e-7 对应 σ_p ≈ 1e-14 cm^2
        vt = math.sqrt(3 * kB * 300 / m0) * 100
        self.assertEqual(sig3(vt), 1.17e7)
        self.assertEqual(sig3(1.15e-7 / 1e7), 1.15e-14)


class Diffusion(unittest.TestCase):
    def test_Z48_1(self):
        Dn = 225.0
        dndx = (7e17 - 1e18) / 0.10
        self.assertEqual(sig3(dndx), -3e18)
        J = q * Dn * dndx
        self.assertEqual(sig3(J), -108)

    def test_X40_1(self):
        V = kT * math.log(1e3)
        self.assertEqual(sig3(V), 0.179)
        self.assertEqual(sig3(0.026 * math.log(1e3)), 0.18)
        self.assertEqual(sig3(3 * 0.026 * math.log(10) * 1000), 180)  # mV，课件印 138.9
        # 电场积分与玻尔兹曼关系一致：∫ (kT/q) k/(p0' + k x) dx = (kT/q) ln(p(W)/p(0))
        p_0, pw, W = 1e3, 1.0, 1.0
        k = (pw - p_0) / W
        N = 200000
        s = sum(kT * k / (p_0 + k * (i + 0.5) * W / N) for i in range(N)) * W / N
        self.assertLess(rel(s, kT * math.log(pw / p_0)), 1e-4)

    def test_Z51_1_equiv(self):
        L, Lp = 0.7, 1.3
        for x in (0.0, 0.2, 0.5, 0.7):
            a = math.exp(-x / Lp) / (1 - math.exp(-2 * L / Lp)) + math.exp(x / Lp) / (1 - math.exp(2 * L / Lp))
            b = math.sinh((L - x) / Lp) / math.sinh(L / Lp)
            self.assertLess(abs(a - b), 1e-12)
        # L << Lp 时退化为直线
        L, Lp, x = 1e-3, 1.0, 4e-4
        self.assertLess(abs(math.sinh((L - x) / Lp) / math.sinh(L / Lp) - (1 - x / L)), 1e-6)

    def test_X43_1(self):
        g, tau, Lp, p0 = 1.0, 1.0, 1.0, 0.0
        left = lambda x: p0 + g * tau - 0.5 * g * tau * math.exp(x / Lp)
        right = lambda x: p0 + 0.5 * g * tau * math.exp(-x / Lp)
        h = 1e-6
        self.assertLess(abs(left(0) - right(0)), 1e-12)
        dl = (left(0) - left(-h)) / h
        dr = (right(h) - right(0)) / h
        self.assertLess(abs(dl - dr), 1e-5)
        # 左边满足 D p'' - (p-p0)/τ + g = 0（D = Lp^2/τ）
        x = -0.8
        d2 = (left(x + h) - 2 * left(x) + left(x - h)) / h ** 2
        self.assertLess(abs(Lp ** 2 / tau * d2 - (left(x) - p0) / tau + g), 1e-3)

    def test_L5_16(self):
        rho, tau, dp0 = 3.0, 5e-6, 1e13
        n0 = 1 / (q * rho * mu_n_si)
        self.assertEqual(sig3(n0), 1.54e15)
        Dp = 12.4
        self.assertEqual(sig3(mu_p_si * kT), 12.4)
        Lp = math.sqrt(Dp * tau)
        self.assertEqual(sig3(Lp), 7.87e-3)
        J = q * Dp * dp0 / Lp
        self.assertEqual(sig3(J), 2.52e-3)
        x = Lp * math.log(10)
        self.assertEqual(sig3(x), 1.81e-2)

    def test_L5_17(self):
        rho, g, tau, s = 1.0, 1e17, 10e-6, 100.0
        n0 = 1 / (q * rho * mu_n_si)
        self.assertEqual(sig3(n0), 4.62e15)
        Dp = 12.4
        Lp = math.sqrt(Dp * tau)
        self.assertEqual(sig3(Lp), 1.11e-2)
        gt, st = g * tau, s * tau
        self.assertEqual(sig3(gt), 1e12)
        self.assertAlmostEqual(st, 1e-3)
        A = -gt * st / (Lp + st)
        # 边界条件 Dp dΔp/dx = s Δp 在 x=0
        dp0 = gt + A
        self.assertLess(rel(Dp * (-A / Lp), s * dp0), 1e-12)
        self.assertEqual(sig3(dp0), 9.18e11)
        Us = s * dp0
        self.assertEqual(sig3(Us), 9.18e13)
        bulk = g * (3 * Lp - st * Lp / (Lp + st) * (1 - math.exp(-3)))
        self.assertEqual(sig3(bulk), 3.25e15)
        self.assertEqual(sig3(g * 3 * Lp), 3.34e15)
        # 粒子数守恒：[0,3Lp] 内产生 + 从 3Lp 处流进 = 体内复合 + 表面复合
        inflow = Dp * (-A / Lp) * math.exp(-3)
        self.assertLess(rel(g * 3 * Lp + inflow, bulk + Us), 1e-9)
        # 数值积分核对体内复合
        N = 100000
        num = sum((gt + A * math.exp(-(i + 0.5) * 3 * Lp / N / Lp)) / tau for i in range(N)) * 3 * Lp / N
        self.assertLess(rel(num, bulk), 1e-6)


if __name__ == '__main__':
    unittest.main()
