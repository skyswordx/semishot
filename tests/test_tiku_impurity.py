"""第 4 章习题精解（tex/tiku-ch04-impurity.tex）的数值核对：python3 -m unittest tests.test_tiku_impurity -v
类氢模型按手册公式框的写法：电离能 = (m*/m0) 13.6 eV / eps_r^2，半径 = 0.53 A x eps_r / (m*/m0)。"""
import unittest

E_H = 13.6      # eV
A_B = 0.53      # 埃


def ion_energy(mr, eps):
    return mr * E_H / eps ** 2


def radius(mr, eps):
    return A_B * eps / mr


def overlap_conc(a_angstrom):
    """相邻杂质间距等于轨道直径 2a 时的浓度 (1/2a)^3，单位 cm^-3。"""
    return (1 / (2 * a_angstrom * 1e-8)) ** 3


class TestX10(unittest.TestCase):
    """习题课 p10，习题 2.1：InSb，Eg=0.23 eV，eps=18，m=0.015 m0。"""

    def test_energy(self):
        self.assertAlmostEqual(ion_energy(0.015, 18) / 1e-4, 6.30, 2)

    def test_radius(self):
        a = radius(0.015, 18)
        self.assertAlmostEqual(a, 636, 0)
        self.assertAlmostEqual(a / 10, 63.6, 1)        # 课件的 63.6 其实是 nm，不是埃

    def test_overlap(self):
        N = overlap_conc(radius(0.015, 18))
        self.assertAlmostEqual(N / 1e14, 4.86, 2)
        # 课件把半径写成 63.6 埃时得到的数
        self.assertAlmostEqual(overlap_conc(63.6) / 1e17, 4.86, 2)


class TestLiu27(unittest.TestCase):
    """教材第 2 章第 7 题：InSb，Eg=0.18 eV，eps=17，m=0.015 m0。"""

    def test(self):
        self.assertAlmostEqual(ion_energy(0.015, 17) / 1e-4, 7.06, 2)
        self.assertAlmostEqual(radius(0.015, 17), 601, 0)
        self.assertLess(ion_energy(0.015, 17), 0.18 / 100)   # 远小于禁带宽度


class TestLiu28(unittest.TestCase):
    """教材第 2 章第 8 题：GaP，Eg=2.26 eV，eps=11.1，mp=0.86 m0。"""

    def test(self):
        self.assertAlmostEqual(ion_energy(0.86, 11.1), 0.0949, 4)
        self.assertAlmostEqual(radius(0.86, 11.1), 6.84, 2)
        self.assertAlmostEqual(radius(0.86, 11.1) / 5.45, 1.26, 2)   # 约 1.3 个晶格常数


class TestLiu25(unittest.TestCase):
    """教材第 2 章第 5 题的举例：Si 中 ND=1e17（P），再扩散 NA=5e17（B），室温全电离，ni=1.5e10。"""

    def test(self):
        ni, ND, NA = 1.5e10, 1e17, 5e17
        p0 = NA - ND
        self.assertAlmostEqual(p0 / 1e17, 4.0, 9)
        self.assertAlmostEqual(ni ** 2 / p0, 562.5, 6)


if __name__ == '__main__':
    unittest.main()
