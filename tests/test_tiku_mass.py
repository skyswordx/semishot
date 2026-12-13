"""第 3 章习题精解（tex/tiku-ch03-mass.tex）的数值核对：python3 -m unittest tests.test_tiku_mass -v"""
import itertools
import math
import unittest

q = 1.602176634e-19      # C
hbar = 1.054571817e-34   # J s
m0 = 9.1093837015e-31    # kg
hbar_cgs = 1.054571817e-27   # erg s
h_cgs = 6.62607015e-27       # erg s
m0_g = 9.1093837015e-28      # g


class TestZ10(unittest.TestCase):
    """总复习 p10：E(k) = hbar^2/(m a^2) (7/8 - cos ka + cos 2ka / 8)，取 hbar = m = a = 1。"""

    def E(self, k):
        return 7 / 8 - math.cos(k) + math.cos(2 * k) / 8

    def d2E(self, k, d=1e-4):
        return (self.E(k + d) - 2 * self.E(k) + self.E(k - d)) / d ** 2

    def test_extrema_and_width(self):
        ks = [i * 2 * math.pi / 20000 for i in range(20001)]
        Es = [self.E(k) for k in ks]
        self.assertAlmostEqual(min(Es), 0.0, 9)
        self.assertAlmostEqual(max(Es), 2.0, 9)
        self.assertAlmostEqual(ks[Es.index(max(Es))], math.pi, 3)
        # 一阶导数 sin k (1 - cos k / 2) 只在 sin k = 0 处为零
        for k in ks[1:-1]:
            if abs(math.sin(k)) > 1e-3:
                self.assertNotAlmostEqual(math.sin(k) - math.sin(2 * k) / 4, 0.0, 4)

    def test_velocity(self):
        for k in (0.3, 1.1, 2.5):
            d = 1e-6
            v_num = (self.E(k + d) - self.E(k - d)) / (2 * d)
            self.assertAlmostEqual(v_num, math.sin(k) - math.sin(2 * k) / 4, 8)

    def test_masses(self):
        self.assertAlmostEqual(1 / self.d2E(0.0), 2.0, 5)              # 带底 m_n* = 2m
        self.assertAlmostEqual(1 / self.d2E(math.pi), -2 / 3, 5)        # 带顶电子 -2m/3
        self.assertAlmostEqual(-1 / self.d2E(math.pi), 2 / 3, 5)        # 空穴 2m/3，课件印成 2m


class TestX06(unittest.TestCase):
    """习题课 p6，习题 1.2：E = Emax - 1e-26 k^2 (erg, k 以 cm^-1 计)，移走 k = 1e7 i 的电子。"""
    A = 1e-26
    k = 1e7

    def test_mass(self):
        mp = hbar_cgs ** 2 / (2 * self.A)
        self.assertAlmostEqual(mp / 1e-29, 5.56, 2)
        self.assertAlmostEqual(mp / m0_g, 0.0610, 4)
        # 课件把 hbar 写成 h 得到的数
        self.assertAlmostEqual(h_cgs ** 2 / (2 * self.A) / 1e-27, 2.20, 2)

    def test_velocity(self):
        v = -2 * self.A * self.k / hbar_cgs        # 被移走电子的速度 = 空穴速度
        self.assertAlmostEqual(v / 1e8, -1.90, 2)
        self.assertAlmostEqual(2 * self.A * self.k / h_cgs / 1e7, 3.02, 2)   # 课件的数

    def test_hole_k_consistent(self):
        # 用空穴自己的色散 Ep(kp) = A kp^2 和 kp = -k 求速度，应与上面相同
        kp = -self.k
        vp = 2 * self.A * kp / hbar_cgs
        self.assertAlmostEqual(vp, -2 * self.A * self.k / hbar_cgs, 6)


class TestLiu12(unittest.TestCase):
    """教材第 1 章第 2 题：a = 0.25 nm，电子从带底 k=0 到带顶 k=pi/a 所需时间 t = hbar pi /(a q E)。"""

    def t(self, E):
        return hbar * math.pi / (0.25e-9 * q * E)

    def test_times(self):
        self.assertAlmostEqual(self.t(1e2) / 1e-8, 8.27, 2)
        self.assertAlmostEqual(self.t(1e7) / 1e-13, 8.27, 2)


def cyc_mass(ml, mt, cos2):
    return 1 / math.sqrt((mt * (1 - cos2) + ml * cos2) / (mt * mt * ml))


def cos2_groups(axes, B):
    nb = math.sqrt(sum(c * c for c in B))
    out = []
    for ax in axes:
        na = math.sqrt(sum(c * c for c in ax))
        c = sum(x * y for x, y in zip(ax, B)) / (na * nb)
        out.append(round(c * c, 9))
    return sorted(set(out)), out


AX110 = [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]
AX111 = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]


class TestLiu13(unittest.TestCase):
    """教材第 1 章第 3 题：导带极值在 <110> 上（6 根轴、12 个椭球）。"""

    def test_peaks(self):
        self.assertEqual(cos2_groups(AX110, (1, 0, 0))[0], [0.0, 0.5])
        self.assertEqual(cos2_groups(AX110, (1, 1, 0))[0], [0.0, 0.25, 1.0])
        self.assertEqual(cos2_groups(AX110, (1, 1, 1))[0], [0.0, round(2 / 3, 9)])
        self.assertEqual(len(cos2_groups(AX110, (1, 2.3, 5.7))[0]), 6)

    def test_counts(self):
        _, c = cos2_groups(AX110, (1, 0, 0))
        self.assertEqual(c.count(0.5), 4)      # 4 根轴、8 个椭球
        _, c = cos2_groups(AX110, (1, 1, 1))
        self.assertEqual(c.count(0.0), 3)


class TestLiu14(unittest.TestCase):
    """教材第 1 章第 4 题：Ge 导带极值在 <111>（8 个半椭球 = 4 根轴），ml=1.64, mt=0.0819。"""
    ml, mt = 1.64, 0.0819

    def test_peaks(self):
        self.assertEqual(cos2_groups(AX111, (1, 0, 0))[0], [round(1 / 3, 9)])
        self.assertEqual(cos2_groups(AX111, (1, 1, 1))[0], [round(1 / 9, 9), 1.0])
        self.assertEqual(cos2_groups(AX111, (1, 1, 0))[0], [0.0, round(2 / 3, 9)])
        self.assertEqual(len(cos2_groups(AX111, (1, 2.3, 5.7))[0]), 4)

    def test_masses(self):
        self.assertAlmostEqual(cyc_mass(self.ml, self.mt, 1 / 3), 0.135, 3)
        self.assertAlmostEqual(cyc_mass(self.ml, self.mt, 1.0), 0.0819, 4)
        self.assertAlmostEqual(cyc_mass(self.ml, self.mt, 1 / 9), 0.208, 3)
        self.assertAlmostEqual(cyc_mass(self.ml, self.mt, 2 / 3), 0.0991, 4)
        self.assertAlmostEqual(cyc_mass(self.ml, self.mt, 0.0), 0.366, 3)


if __name__ == '__main__':
    unittest.main()
