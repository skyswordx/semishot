"""第 2 章习题精解（tex/tiku-ch02-band.tex）的数值核对：python3 -m unittest tests.test_tiku_band -v"""
import cmath
import math
import unittest

q = 1.602176634e-19      # C
hbar = 1.054571817e-34   # J s
h = 6.62607015e-34       # J s
m0 = 9.1093837015e-31    # kg


def bloch_phase(psi, a, x0=0.3137):
    """布洛赫定理 psi(x+a) = e^{ika} psi(x)：返回相位因子 e^{ika}。"""
    return psi(x0 + a) / psi(x0)


def reduce_k(ka):
    """把 ka 挪进 (-pi, pi]。"""
    r = math.fmod(ka, 2 * math.pi)
    if r <= -math.pi:
        r += 2 * math.pi
    if r > math.pi:
        r -= 2 * math.pi
    return r


class TestX07(unittest.TestCase):
    """习题课 p7，习题 1.3：由布洛赫定理求波矢。"""
    a = 1.0

    def check(self, psi, ka_expect):
        lam = bloch_phase(psi, self.a)
        self.assertAlmostEqual(abs(lam), 1.0, 9)
        ka = cmath.phase(lam)
        self.assertAlmostEqual(abs(reduce_k(ka)), ka_expect, 9)

    def test_sin(self):
        self.check(lambda x: math.sin(math.pi * x / self.a), math.pi)

    def test_icos3(self):
        self.check(lambda x: 1j * math.cos(3 * math.pi * x / self.a), math.pi)

    def test_sum_f(self):
        # 补充 (3)：psi = sum_l f(x - l a)，f 取高斯，求和截断到足够多项
        f = lambda x: math.exp(-x * x)
        psi = lambda x: sum(f(x - l * self.a) for l in range(-60, 61))
        self.check(psi, 0.0)

    def test_sum_alt_f(self):
        # 补充 (4)：psi = sum_l (-1)^l f(x - l a)
        f = lambda x: math.exp(-x * x)
        psi = lambda x: sum((-1) ** l * f(x - l * self.a) for l in range(-60, 61))
        self.check(psi, math.pi)


class TestLiu11(unittest.TestCase):
    """教材第 1 章第 1 题：禁带宽度与准动量变化。"""
    a = 0.314e-9
    k1 = math.pi / 0.314e-9

    def Ec(self, k):
        return hbar ** 2 * k ** 2 / (3 * m0) + hbar ** 2 * (k - self.k1) ** 2 / m0

    def Ev(self, k):
        return hbar ** 2 * self.k1 ** 2 / (6 * m0) - 3 * hbar ** 2 * k ** 2 / m0

    def test_extrema(self):
        kmin = 0.75 * self.k1
        d = 1e-6 * self.k1
        self.assertAlmostEqual((self.Ec(kmin + d) - self.Ec(kmin - d)) / (2 * d) / self.Ec(kmin) * self.k1, 0, 6)

    def test_gap(self):
        unit = hbar ** 2 * self.k1 ** 2 / m0 / q
        self.assertAlmostEqual(unit, 7.63, 2)
        Eg = (self.Ec(0.75 * self.k1) - self.Ev(0)) / q
        self.assertAlmostEqual(Eg, unit / 12, 12)
        self.assertAlmostEqual(Eg, 0.636, 3)

    def test_masses(self):
        d = 1e-4 * self.k1
        k = 0.75 * self.k1
        d2c = (self.Ec(k + d) - 2 * self.Ec(k) + self.Ec(k - d)) / d ** 2
        d2v = (self.Ev(d) - 2 * self.Ev(0) + self.Ev(-d)) / d ** 2
        self.assertAlmostEqual(hbar ** 2 / d2c / m0, 0.375, 4)
        self.assertAlmostEqual(hbar ** 2 / d2v / m0, -1 / 6, 4)

    def test_momentum(self):
        dp = hbar * 0.75 * self.k1
        self.assertAlmostEqual(dp / 1e-25, 7.91, 2)


class TestZ082(unittest.TestCase):
    """总复习 p8 第 2 题的旁注：光子动量与布里渊区尺度之比约为 a/lambda。"""

    def test_ratio(self):
        lam, a = 1e-6, 0.5e-9
        self.assertAlmostEqual((h / lam) / (h / a), 5e-4, 12)


if __name__ == '__main__':
    unittest.main()
