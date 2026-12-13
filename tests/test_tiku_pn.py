"""pn 结一章习题精解（tex/tiku-ch08-pn.tex）的数值核对。只用标准库。
题目是刘恩科《半导体物理学》第七版第 6 章课后题 1、5、6、7、8、9、12、13。
每个断言对应解答里写出的一个数（三位有效数字，允许 0.5% 左右的舍入差）。"""
import math
import unittest

q = 1.602e-19            # C
kT = 0.0259              # eV，数值上也等于 k0T/q（V）
k0 = 8.617e-5            # eV/K
eps = 11.9 * 8.854e-14   # 硅的 εrε0，F/cm
ni_si = 1.5e10           # cm^-3
ni_ge = 2.4e13


def close(a, b, tol=5e-3):
    return abs(a - b) <= tol * abs(b)


def vd(na, nd, ni=ni_si):
    return kT * math.log(na * nd / ni ** 2)


def xd(vt, na, nd):
    """突变结耗尽层宽度，vt = VD - V。"""
    return math.sqrt(2 * eps * (na + nd) * vt / (q * na * nd))


class TestL61(unittest.TestCase):
    """锗结的接触电势差。"""

    def test_ratio_and_vd(self):
        r = 1e17 * 5e15 / ni_ge ** 2
        self.assertTrue(close(r, 8.68e5))
        self.assertTrue(close(math.log(r), 13.67, 1e-3))
        self.assertTrue(close(vd(1e17, 5e15, ni_ge), 0.354))

    def test_other_ni(self):
        self.assertTrue(close(vd(1e17, 5e15, 2.0e13), 0.364))
        self.assertTrue(close(vd(1e17, 5e15, ni_si), 0.736))  # 误用硅的 ni
        self.assertGreater(vd(1e17, 5e15, ni_si), 0.67)


class TestL69(unittest.TestCase):
    """n+p 单边结：NA=1e16，ND=1e20。"""
    NA, ND = 1e16, 1e20

    def test_vd(self):
        r = self.NA * self.ND / ni_si ** 2
        self.assertTrue(close(r, 4.44e15))
        self.assertTrue(close(math.log(r), 36.03, 1e-3))
        self.assertTrue(close(vd(self.NA, self.ND), 0.933))

    def test_width_field(self):
        V = vd(self.NA, self.ND)
        x1 = math.sqrt(2 * eps * V / (q * self.NA))
        self.assertTrue(close(x1, 3.50e-5))
        self.assertTrue(close(xd(V, self.NA, self.ND), 3.50e-5))
        xn = self.NA / (self.NA + self.ND) * x1
        self.assertTrue(close(xn, 3.5e-9, 1e-2))
        self.assertTrue(close(2 * V / x1, 5.33e4))
        # 误用重掺杂一侧的浓度
        self.assertTrue(close(math.sqrt(2 * eps * V / (q * self.ND)) / 1e-4, 0.0035, 1e-2))

    def test_degenerate_note(self):
        self.assertTrue(close(kT * math.log(1e20 / 2.8e19), 0.033, 2e-2))
        self.assertLess(vd(self.NA, self.ND), 1.12)


class TestL612(unittest.TestCase):
    """p+n：ND=5e15，VD=0.7 V，反偏 45 V。"""
    ND = 5e15

    def em(self, vt):
        return math.sqrt(2 * q * self.ND * vt / eps)

    def test_equilibrium(self):
        self.assertTrue(close(self.em(0.7), 3.26e4))
        self.assertTrue(close(2 * 0.7 / 3.26e4, 4.29e-5))

    def test_reverse(self):
        self.assertTrue(close(math.sqrt(45.7 / 0.7), 8.08, 1e-3))
        self.assertTrue(close(self.em(45.7), 2.64e5))
        self.assertTrue(close(2 * 45.7 / 2.64e5, 3.47e-4, 3e-3))

    def test_mistakes(self):
        self.assertTrue(close(self.em(45.0), 2.62e5))           # 漏加 VD
        self.assertTrue(close(3.26e4 * 45.7 / 0.7, 2.1e6, 2e-2))  # 当成线性

    def test_breakdown_margin(self):
        vb = eps * (3e5) ** 2 / (2 * q * self.ND)
        self.assertGreater(vb, 45.7)
        self.assertLess(vb - 45.7, 20)  # 再加十几伏


class TestL68(unittest.TestCase):
    """线性缓变结：αj=5e23 cm^-4，VD=0.7 V，反偏 8 V。"""
    aj = 5e23

    def test_width(self):
        inside = 12 * eps * 8.7 / (q * self.aj)
        self.assertTrue(close(inside, 1.37e-15))
        self.assertTrue(close(inside ** (1 / 3), 1.11e-5))
        self.assertTrue(close(q * self.aj, 8.01e4))
        x0 = (12 * eps * 0.7 / (q * self.aj)) ** (1 / 3)
        self.assertTrue(close(x0, 4.80e-6))
        self.assertTrue(close(8.7 / 0.7, 12.4, 3e-3))
        self.assertTrue(close((8.7 / 0.7) ** (1 / 3), 2.32))


# 题 5、6 共用的参数：查图得到的浓度和少子迁移率
ND5, NA5 = 1e15, 3e17
mu_min = 500.0
D5 = kT * mu_min
tp5, tn5 = 1e-6, 5e-6
Lp5, Ln5 = math.sqrt(D5 * tp5), math.sqrt(D5 * tn5)
pn0, np0 = ni_si ** 2 / ND5, ni_si ** 2 / NA5
Jp5 = q * D5 * pn0 / Lp5
Jn5 = q * D5 * np0 / Ln5
Js5 = Jp5 + Jn5


class TestL65(unittest.TestCase):
    def test_resistivity_reading(self):
        self.assertTrue(close(1 / (q * ND5 * 1350), 4.6, 1e-2))
        self.assertTrue(close(1 / (q * NA5 * 0.1), 208, 3e-3))

    def test_diffusion(self):
        self.assertTrue(close(D5, 12.95, 1e-4))
        self.assertTrue(close(Lp5, 3.60e-3))
        self.assertTrue(close(Ln5, 8.05e-3))
        self.assertTrue(close(pn0, 2.25e5, 1e-6))
        self.assertTrue(close(np0, 750, 1e-6))

    def test_currents(self):
        self.assertTrue(close(Jp5, 1.30e-10))
        self.assertTrue(close(Jn5, 1.93e-13))
        self.assertTrue(close(Jp5 / Jn5, 671, 1e-3))
        self.assertTrue(close(NA5 / ND5 * math.sqrt(tn5 / tp5), 671, 1e-3))
        self.assertTrue(close(Js5, 1.30e-10))

    def test_forward(self):
        x = 0.3 / kT
        self.assertTrue(close(x, 11.58, 1e-3))
        e = math.exp(x)
        self.assertTrue(close(e, 1.07e5))
        self.assertTrue(close(Js5 * (e - 1), 1.39e-5))
        self.assertTrue(close(pn0 * e, 2.4e10, 1e-2))
        self.assertLess(pn0 * e, 1e-3 * ND5)

    def test_majority_mistake(self):
        self.assertTrue(close(1350 / mu_min, 2.7))


class TestL66(unittest.TestCase):
    def test_vd(self):
        self.assertTrue(close(math.log(NA5 * ND5 / ni_si ** 2), 27.92, 1e-3))
        self.assertTrue(close(vd(NA5, ND5), 0.723))

    def test_coefficient(self):
        c = 2 * eps * (NA5 + ND5) / (q * NA5 * ND5)
        self.assertTrue(close(c, 1.32e-8))

    def test_three_biases(self):
        V0 = vd(NA5, ND5)
        expect = {-10: (10.72, 3.76e-4, 2.80e-9), 0: (0.723, 9.77e-5, 1.08e-8), 0.3: (0.423, 7.47e-5, 1.41e-8)}
        for v, (vt, x, c) in expect.items():
            self.assertTrue(close(V0 - v, vt), v)
            self.assertTrue(close(xd(V0 - v, NA5, ND5), x), v)
            self.assertTrue(close(eps / xd(V0 - v, NA5, ND5), c), v)
            self.assertTrue(close(eps / x, c), v)  # 用印出来的 X_D 算
            # 单边公式只差 0.2%
            one = math.sqrt(2 * eps * (V0 - v) / (q * ND5))
            self.assertLess(abs(one / xd(V0 - v, NA5, ND5) - 1), 2.5e-3)

    def test_xp(self):
        V0 = vd(NA5, ND5)
        self.assertTrue(close(ND5 / (NA5 + ND5) * xd(V0 + 10, NA5, ND5), 1.25e-6, 3e-3))

    def test_diffusion_capacitance(self):
        s = np0 * Ln5 + pn0 * Lp5
        self.assertTrue(close(s, 816, 1e-3))
        cd = q * s * math.exp(0.3 / kT) / kT
        self.assertTrue(close(cd, 5.41e-10))
        ct = eps / xd(vd(NA5, ND5) - 0.3, NA5, ND5)
        self.assertTrue(close(cd / ct, 0.04, 0.1))


class TestL67(unittest.TestCase):
    def test_ratio(self):
        self.assertTrue(close((400 / 300) ** 3, 2.37, 1e-3))
        g = 1.12 / k0
        self.assertTrue(close(g, 1.30e4))
        self.assertTrue(close(1 / 300 - 1 / 400, 8.33e-4, 1e-3))
        arg = g * (1 / 300 - 1 / 400)
        self.assertTrue(close(arg, 10.83, 1e-3))
        self.assertTrue(close(math.exp(arg), 5.06e4))
        r = (400 / 300) ** 3 * math.exp(arg)
        self.assertTrue(close(r, 1.20e5))
        self.assertTrue(close(math.sqrt(r), 3.5e2, 2e-2))  # 产生电流 ∝ ni

    def test_kT400(self):
        self.assertTrue(close(k0 * 400, 0.0345, 1e-3))


class TestL613(unittest.TestCase):
    ND, Ec = 1e16, 4e5

    def test_vb(self):
        num = eps * self.Ec ** 2
        den = 2 * q * self.ND
        self.assertTrue(close(num, 0.169, 3e-3))
        self.assertTrue(close(den, 3.20e-3, 2e-3))
        vb = num / den
        self.assertTrue(close(vb, 52.6))
        self.assertTrue(close(2 * vb / self.Ec, 2.63e-4))
        self.assertTrue(close(eps * self.Ec / (q * self.ND), 2.63e-4))
        self.assertGreater(vb, 6 * 1.12)

    def test_variants(self):
        vb = eps * self.Ec ** 2 / (2 * q * self.ND)
        self.assertTrue(close(2 * vb, 105, 3e-3))   # 漏掉 2
        self.assertTrue(close(vb - 0.7, 51.9))
        # 与例题 ex:pn-vb（Ec=3e5，ND=1e15）对比
        self.assertTrue(close(eps * (3e5) ** 2 / (2 * q * 1e15), 296, 3e-3))


if __name__ == '__main__':
    unittest.main()
