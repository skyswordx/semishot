"""第 6 章（非平衡载流子）正文数值与公式的独立核对。只用标准库。"""
import math
import unittest

q = 1.602e-19
kT = 0.0259  # eV，300 K


def rel(a, b):
    return abs(a - b) / abs(b)


class TestInjection(unittest.TestCase):
    def test_small_injection(self):  # ex:smallinj
        n0, ni, d = 1.5e15, 1.5e10, 1e10
        p0 = ni ** 2 / n0
        self.assertAlmostEqual(p0, 1.5e5, delta=1)
        self.assertLess(rel(d / n0, 7e-6), 0.06)
        self.assertLess(rel((p0 + d) / p0, 7e4), 0.06)

    def test_photoconductance(self):  # 附加光电导的数量级
        s0 = 1e15 * q * 1350
        ds = 1e14 * q * (1350 + 480)  # mu_p 与全书统一取 480
        self.assertLess(rel(s0, 0.216), 0.01)
        self.assertLess(rel(ds, 0.0293), 0.005)
        self.assertAlmostEqual(ds / s0, 0.136, delta=0.001)


class TestQuasiFermi(unittest.TestCase):
    def test_example(self):  # ex:quasif
        n0, ni, p0, d = 1e15, 1e10, 1e5, 1e13
        ef = kT * math.log(n0 / ni)
        efn = kT * math.log((n0 + d) / ni)
        efp = kT * math.log((p0 + d) / ni)  # Ei - EFp
        self.assertAlmostEqual(ef, 0.2982, places=4)
        self.assertAlmostEqual(efn, 0.2984, places=4)
        self.assertAlmostEqual(efp, 0.179, places=3)
        self.assertAlmostEqual(efn + efp, 0.477, places=3)
        self.assertLess(rel(math.exp((efn + efp) / kT), (n0 + d) * (p0 + d) / ni ** 2), 1e-9)


class TestRecombination(unittest.TestCase):
    def test_direct(self):  # ex:direct
        self.assertAlmostEqual(1 / (2 * 6.5e-14 * 2.4e13), 0.32, delta=0.005)
        self.assertAlmostEqual(1 / (2 * 1e-11 * 1.5e10), 3.3, delta=0.04)

    def test_gold(self):  # ex:ausi
        self.assertLess(rel(1 / (5e15 * 1.15e-7), 1.7e-9), 0.03)
        self.assertLess(rel(1 / (5e15 * 6.3e-8), 3.2e-9), 0.03)

    def test_srh_general_equals_tau_form(self):  # fml:srhU 两种写法一致
        Nt, rn, rp, ni = 1e13, 1e-8, 3e-8, 1.5e10
        n0, n1 = 1e15, 2e11
        p0, p1 = ni ** 2 / n0, ni ** 2 / n1
        for d in (1e9, 1e13, 1e16):
            n, p = n0 + d, p0 + d
            U = Nt * rn * rp * (n * p - ni ** 2) / (rn * (n + n1) + rp * (p + p1))
            tau = (rn * (n0 + n1 + d) + rp * (p0 + p1 + d)) / (Nt * rn * rp * (n0 + p0 + d))
            self.assertLess(rel(d / U, tau), 1e-9)
        # 强 n 型小注入：tau -> 1/(Nt rp)
        d = 1e9
        tau = (rn * (n0 + n1 + d) + rp * (p0 + p1 + d)) / (Nt * rn * rp * (n0 + p0 + d))
        self.assertLess(rel(tau, 1 / (Nt * rp)), 0.01)

    def test_trap_max(self):  # fml:trap：Nt n1/(n0+n1)^2 在 n1=n0 取最大 Nt/(4 n0)
        Nt, n0 = 1e14, 1e15
        best = max(Nt * n1 / (n0 + n1) ** 2 for n1 in [n0 * 10 ** (k / 100) for k in range(-300, 301)])
        self.assertLess(rel(best, Nt / (4 * n0)), 1e-6)


class TestDiffusion(unittest.TestCase):
    def test_thick_example(self):  # ex:diffthick
        Dp = 480 * kT
        Lp = math.sqrt(Dp * 1e-6)
        self.assertAlmostEqual(Dp, 12.4, delta=0.05)
        self.assertLess(rel(Lp, 3.53e-3), 0.01)
        self.assertLess(rel(1e12 / math.e, 3.7e11), 0.01)
        self.assertLess(rel(q * Dp * 1e12 / Lp, 5.6e-4), 0.02)

    def test_mean_distance_is_L(self):  # 平均扩散距离 = L
        L, N = 1.0, 200000
        dx = 40 * L / N
        xs = [(i + 0.5) * dx for i in range(N)]
        num = sum(x * math.exp(-x / L) for x in xs)
        den = sum(math.exp(-x / L) for x in xs)
        self.assertAlmostEqual(num / den, L, places=4)

    def test_finite_width(self):  # fml:thin 满足方程和边界条件，w<<L 时趋于直线
        L, w, d0 = 1.0, 0.7, 1.0
        f = lambda x: d0 * math.sinh((w - x) / L) / math.sinh(w / L)
        h = 1e-4
        for x in (0.1, 0.3, 0.6):
            second = (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2
            self.assertAlmostEqual(second, f(x) / L ** 2, places=4)
        self.assertAlmostEqual(f(0), d0)
        self.assertAlmostEqual(f(w), 0.0)
        A = d0 * math.exp(w / L) / (2 * math.sinh(w / L))
        B = -d0 * math.exp(-w / L) / (2 * math.sinh(w / L))
        self.assertAlmostEqual(A * math.exp(-0.3 / L) + B * math.exp(0.3 / L), f(0.3))
        w = 0.01
        g = lambda x: d0 * math.sinh((w - x) / L) / math.sinh(w / L)
        self.assertAlmostEqual(g(w / 2), 0.5 * d0, places=4)

    def test_probe(self):  # fml:probe 满足球坐标稳态方程，表面流密度
        L, r0, d0, D = 1.0, 0.3, 1.0, 2.0
        f = lambda r: d0 * r0 / r * math.exp(-(r - r0) / L)
        h = 1e-4
        for r in (0.5, 1.0, 2.0):
            lap = (f(r + h) - 2 * f(r) + f(r - h)) / h ** 2 + 2 / r * (f(r + h) - f(r - h)) / (2 * h)
            self.assertAlmostEqual(lap, f(r) / L ** 2, places=4)
        flux = -D * (f(r0 + h) - f(r0 - h)) / (2 * h)
        self.assertAlmostEqual(flux, D * d0 * (1 / r0 + 1 / L), places=5)


class TestDriftEinstein(unittest.TestCase):
    def test_resistivity(self):  # ex:rho
        self.assertAlmostEqual(1 / (1e16 * q * 1350), 0.46, delta=0.005)
        self.assertLess(rel((1.5e10) ** 2 / 1e16, 2e4), 0.15)

    def test_einstein_example(self):  # ex:einstein 与迁移率表
        self.assertAlmostEqual(1350 * kT, 35.0, delta=0.05)
        self.assertAlmostEqual(480 * kT, 12.4, delta=0.05)
        self.assertLess(rel(math.sqrt(1350 * kT * 1e-5), 1.87e-2), 0.01)
        for mu, D in ((3900, 101), (1900, 49), (8500, 220), (400, 10.4)):
            self.assertLess(rel(mu * kT, D), 0.02)

    def test_quasi_fermi_current(self):  # fml:jquasi：漂移+扩散 = n mu dEFn/dx
        mu = 1000.0
        D = mu * kT  # 单位按 eV 记，q 约去
        Ei = lambda x: 0.3 * x * x  # 任意的 Ei(x)，qE = dEi/dx
        EFn = lambda x: 0.05 * math.sin(x)
        ni = 1e10
        n = lambda x: ni * math.exp((EFn(x) - Ei(x)) / kT)
        h, x = 1e-6, 0.2
        qE = (Ei(x + h) - Ei(x - h)) / (2 * h)
        dn = (n(x + h) - n(x - h)) / (2 * h)
        J_drift_diff = n(x) * mu * qE + D * dn  # 都已除以 q
        J_quasi = n(x) * mu * (EFn(x + h) - EFn(x - h)) / (2 * h)
        self.assertLess(rel(J_drift_diff, J_quasi), 1e-6)


class TestContinuity(unittest.TestCase):
    def test_example2(self):  # ex:cont2
        self.assertAlmostEqual(1e17 * 1e-6, 1e11)
        self.assertAlmostEqual((1.5e10) ** 2 / 1e15, 2.25e5)
        self.assertAlmostEqual(1 - math.exp(-1), 0.632, places=3)
        self.assertAlmostEqual(1 - math.exp(-3), 0.950, places=3)

    def test_pulse_solution(self):  # ex:cont3 高斯解满足带漂移的连续性方程，面积按 e^{-t/tau} 衰减
        Np, D, mu, E, tau = 1.0, 12.4, 480.0, 100.0, 1e-6
        v = mu * E
        f = lambda x, t: Np / math.sqrt(4 * math.pi * D * t) * math.exp(-(x - v * t) ** 2 / (4 * D * t) - t / tau)
        t, ht = 1e-6, 1e-12
        for x in (v * t, v * t + 3e-3, v * t - 5e-3):
            hx = 1e-6
            dt = (f(x, t + ht) - f(x, t - ht)) / (2 * ht)
            dxx = (f(x + hx, t) - 2 * f(x, t) + f(x - hx, t)) / hx ** 2
            dx = (f(x + hx, t) - f(x - hx, t)) / (2 * hx)
            rhs = D * dxx - v * dx - f(x, t) / tau
            self.assertLess(abs(dt - rhs), 1e-5 * abs(dt) + 1e-3)
        # 面积
        N, a, b = 40000, v * t - 0.05, v * t + 0.05
        hx = (b - a) / N
        area = sum(f(a + (i + 0.5) * hx, t) for i in range(N)) * hx
        self.assertAlmostEqual(area, math.exp(-t / tau), places=6)
        # 数值：漂移 480 um，宽度 50 um
        self.assertAlmostEqual(v * t * 1e4, 480, places=6)
        self.assertAlmostEqual(math.sqrt(2 * D * t) * 1e4, 50, delta=0.5)


if __name__ == '__main__':
    unittest.main()
