"""第 5 章（平衡统计）习题精解 tex/tiku-ch05-stat.tex 里的数值核对：
python3 -m unittest tests/test_tiku_stat.py -v
"""
import math, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_stat import F_half  # 课件定义的费米积分（不带 2/√π）

q = 1.602176634e-19      # C
k0 = 8.617333e-5         # eV/K
h = 6.62607015e-34       # J s
hbar = h / (2 * math.pi)
m0 = 9.1093837e-31       # kg
kT = 0.0259              # eV，300 K，课件取值
ni_si = 1.5e10           # cm^-3
Nc_si, Nv_si = 2.8e19, 1.1e19


def sig3(x):
    """保留三位有效数字"""
    if x == 0:
        return 0.0
    return float(f"{x:.3g}")


class DOS(unittest.TestCase):
    def test_L3_1(self):
        # E_c 到 E_c+100π²ħ²/(2m L²)：N/V = (2m)^{3/2}/(3π²ħ³)·E^{3/2} = 1000π/(3L³)
        m = 0.3 * m0
        L = 1e-2
        E = 100 * math.pi ** 2 * hbar ** 2 / (2 * m * L ** 2)
        N = (2 * m) ** 1.5 / (3 * math.pi ** 2 * hbar ** 3) * E ** 1.5   # m^-3
        self.assertAlmostEqual(N * L ** 3, 1000 * math.pi / 3, places=6)
        self.assertEqual(sig3(1000 * math.pi / 3), 1050)

    def test_2d(self):
        # 单位面积二维态密度 m/(πħ²) = 4πm/h²，m = m0 时约 4.18e14 eV^-1 cm^-2
        a = m0 / (math.pi * hbar ** 2)
        b = 4 * math.pi * m0 / h ** 2
        self.assertAlmostEqual(a / b, 1.0, places=12)
        self.assertEqual(sig3(a * q * 1e-4), 4.18e14)

    def test_Z29_gamma1(self):
        # γ=1、m=m0、300 K 时 N=1.89e19 cm^-3，N/Nc = 4/(3√π) = 0.752
        kt = k0 * 300 * q
        N = 2 / 3 * m0 * math.sqrt(2 * m0) / (math.pi ** 2 * hbar ** 3) * kt ** 1.5 / 1e6
        self.assertEqual(sig3(N), 1.89e19)
        self.assertEqual(sig3(4 / (3 * math.sqrt(math.pi))), 0.752)

    def test_X15_mdp(self):
        # 轻重空穴合成：硅 0.59 m0，锗 0.37 m0
        self.assertEqual(round((0.16 ** 1.5 + 0.53 ** 1.5) ** (2 / 3), 2), 0.59)
        self.assertEqual(round((0.044 ** 1.5 + 0.36 ** 1.5) ** (2 / 3), 2), 0.37)


class Fermi(unittest.TestCase):
    def test_Z30(self):
        self.assertEqual(1 / (1 + math.exp(0)), 0.5)
        self.assertEqual(sig3(1 / (1 + math.e)), 0.269)


class Concentration(unittest.TestCase):
    def test_Z32(self):
        # 课件取 ni(300 K)=1e10，450 K 约 5e13，650 K 约 1e16（读图）
        self.assertEqual(sig3(kT * math.log(1e15 / 1e10)), 0.298)      # (a)(c)
        self.assertEqual(sig3(kT * math.log(1e16 / 1e10)), 0.358)      # (b)
        n = 0.5e14 + math.sqrt(0.25e28 + (5e13) ** 2)                    # (d)
        self.assertEqual(sig3(n), 1.21e14)
        self.assertEqual(sig3((5e13) ** 2 / n), 2.07e13)
        self.assertEqual(sig3(0.0388 * math.log(n / 5e13)), 0.0342)
        n = 0.5e14 + math.sqrt(0.25e28 + 1e32)                           # (e)
        self.assertEqual(sig3(n), 1.01e16)
        self.assertLess(0.056 * math.asinh(1e14 / 2e16), 3e-4)
        # Ei 下移：课件的质量比 0.81/1.18
        for t, v in ((0.0259, -0.0073), (0.0388, -0.0109), (0.0560, -0.0158)):
            self.assertAlmostEqual(0.75 * t * math.log(0.81 / 1.18), v, places=4)
        # 用手册的 0.59/1.08 则是 -11.7 meV（300 K）
        self.assertAlmostEqual(0.75 * 0.0259 * math.log(0.59 / 1.08), -0.0117, places=4)
        # 由 ni(300)=1e10 按 T^{3/2}exp(-Eg/2kT) 推：450 K 4.1e13，650 K 9.3e15，与课件读图同量级
        def ni(T, Eg):
            kt = 0.0259 * T / 300
            return 1e10 * (T / 300) ** 1.5 * math.exp(-Eg / (2 * kt) + 1.12 / (2 * 0.0259))
        self.assertEqual(sig3(ni(450, 1.08)), 4.15e13)
        self.assertEqual(sig3(ni(650, 1.015)), 9.25e15)

    def test_Z32_positions(self):
        # 以 Ev 为零：Ei = Eg/2 + 下移，EF = Ei + (EF-Ei)
        shift = lambda t: 0.75 * t * math.log(0.81 / 1.18)
        ei_a = 1.12 / 2 + shift(0.0259)
        self.assertEqual(round(ei_a, 3), 0.553)
        self.assertEqual(round(ei_a + 0.0259 * math.log(1e5), 3), 0.851)
        self.assertEqual(round(ei_a - 0.0259 * math.log(1e6), 3), 0.195)
        n = 0.5e14 + math.sqrt(0.25e28 + (5e13) ** 2)
        ei_d = 1.08 / 2 + shift(0.0388)
        self.assertEqual(round(ei_d, 3), 0.529)
        self.assertEqual(round(ei_d + 0.0388 * math.log(n / 5e13), 3), 0.563)
        self.assertEqual(round(1.015 / 2 + shift(0.056), 3), 0.492)

    def test_X16(self):
        self.assertAlmostEqual(ni_si ** 2 / 2.25e16, 1e4)
        self.assertAlmostEqual(ni_si ** 2 / 1.5e10, 1.5e10)
        self.assertAlmostEqual(ni_si ** 2 / 2.25e4, 1e16)
        self.assertEqual(sig3(kT * math.log(2.25e16 / ni_si)), 0.368)
        self.assertEqual(sig3(kT * math.log(1e16 / ni_si)), 0.347)
        # 课件用 0.026 eV 得 0.37 和 0.35
        self.assertEqual(round(0.026 * math.log(2.25e16 / ni_si), 2), 0.37)
        self.assertEqual(round(0.026 * math.log(1e16 / ni_si), 2), 0.35)

    def test_X18(self):
        # n1/n2 = e，Ec-EF1 = 3kT  =>  Ec-EF2 = 4kT；p1/p2 = n2/n1 = 1/e
        x2 = 3 + math.log(math.e)
        self.assertAlmostEqual(x2, 4.0)

    def test_L3_7(self):
        def m_from(N, T=300):
            kt = k0 * T * q
            return (N * 1e6 / 2) ** (2 / 3) * h ** 2 / (2 * math.pi * kt) / m0
        self.assertEqual(round(m_from(1.05e19), 2), 0.56)
        self.assertEqual(round(m_from(3.9e18), 2), 0.29)
        f = (77 / 300) ** 1.5
        Nc77, Nv77 = 1.05e19 * f, 3.9e18 * f
        self.assertEqual(sig3(Nc77), 1.37e18)
        self.assertEqual(sig3(Nv77), 5.07e17)
        ni300 = math.sqrt(1.05e19 * 3.9e18) * math.exp(-0.67 / (2 * kT))
        self.assertEqual(sig3(ni300), 1.54e13)
        kt77 = k0 * 77
        self.assertEqual(sig3(kt77), 0.00664)
        ni77 = math.sqrt(Nc77 * Nv77) * math.exp(-0.76 / (2 * kt77))
        self.assertEqual(sig3(ni77), 1.12e-7)
        # ② 77 K、n0=1e17、ΔED=0.01 eV：ND = n0[1 + 2(n0/Nc)exp(ΔED/kT)]
        r = 1e17 / Nc77
        e = math.exp(0.01 / kt77)
        self.assertEqual(sig3(r), 0.0732)
        self.assertEqual(sig3(e), 4.51)
        ND = 1e17 * (1 + 2 * r * e)
        self.assertEqual(sig3(ND), 1.66e17)
        self.assertEqual(sig3(kt77 * math.log(Nc77 / 1e17)), 0.0173)   # Ec-EF > 2kT=0.0133，非简并

    def test_L3_14(self):
        p0 = 1.1e16 - 9e15
        self.assertAlmostEqual(p0, 2e15)
        self.assertAlmostEqual(ni_si ** 2 / p0, 1.125e5)  # 写作 1.13e5
        self.assertEqual(sig3(kT * math.log(Nv_si / p0)), 0.223)
        self.assertEqual(sig3(kT * math.log(p0 / ni_si)), 0.306)


class Impurity(unittest.TestCase):
    def test_X20(self):
        n0, NA = 5e15, 1e15
        self.assertEqual(sig3(ni_si ** 2 / n0), 4.5e4)
        # EF=ED：n_D^+ = ND/3 = n0 + NA
        ND = 3 * (n0 + NA)
        self.assertAlmostEqual(ND, 1.8e16)
        nDp = ND / (1 + 2 * math.exp(0))
        self.assertAlmostEqual(nDp, 6e15)
        self.assertAlmostEqual(nDp + NA, 7e15)            # 电离杂质合计
        self.assertAlmostEqual(ND - nDp, 1.2e16)          # 中性施主
        self.assertAlmostEqual(ND - n0, 1.3e16)           # 课件写法，多算了 NA

    def test_X21(self):
        # Nc=Nv=4.30e14 T^{3/2}（m*=0.2 m0）
        Ncoef = 2 * (2 * math.pi * 0.2 * m0 * k0 * q / h ** 2) ** 1.5 / 1e6
        self.assertEqual(sig3(Ncoef), 4.32e14)
        self.assertEqual(sig3(1.0 / (2 * k0)), 5800)

        def solve(c):
            T = 400.0
            for _ in range(200):
                T = 5800 / (1.5 * math.log(T) + math.log(c))
            return T
        self.assertEqual(round(solve(430)), 387)
        self.assertEqual(round(solve(193)), 406)        # 课件的 ln193 给出 406 K
        T = solve(430)
        self.assertAlmostEqual(4.30e14 * T ** 1.5 * math.exp(-5800 / T), 1e12, delta=1e9)

    def test_L3_9(self):
        res = {}
        for ND in (1e16, 1e18, 1e19):
            d = kT * math.log(Nc_si / ND)                 # Ec-EF
            ed = d - 0.05                                  # ED-EF
            neutral = 1 / (1 + 0.5 * math.exp(ed / kT))
            res[ND] = (sig3(d), sig3(ed), neutral)
        self.assertEqual(res[1e16][0], 0.206)
        self.assertEqual(res[1e18][0], 0.0863)
        self.assertEqual(res[1e19][0], 0.0267)
        self.assertEqual(res[1e16][1], 0.156)
        self.assertEqual(res[1e18][1], 0.0363)
        self.assertEqual(res[1e19][1], -0.0233)
        self.assertEqual(round(res[1e16][2], 4), 0.0049)
        self.assertEqual(round(res[1e18][2], 2), 0.33)
        self.assertEqual(round(res[1e19][2], 2), 0.83)
        self.assertLess(res[1e19][0], 2 * kT)            # 已经弱简并

    def test_L3_18(self):
        d = 0.044 + kT * math.log(2)                       # 半电离：EF = ED - kT ln2
        self.assertEqual(sig3(kT * math.log(2)), 0.018)
        self.assertEqual(sig3(d), 0.062)
        n0 = Nc_si * math.exp(-d / kT)
        self.assertEqual(sig3(n0), 2.56e18)
        self.assertEqual(sig3(2 * n0), 5.12e18)
        self.assertGreater(d, 2 * kT)                      # 仍算非简并


class Degenerate(unittest.TestCase):
    def test_L3_21(self):
        F = F_half(-2)
        self.assertEqual(round(F, 3), 0.115)
        c = 2 / math.sqrt(math.pi) * 0.115
        self.assertEqual(sig3(c), 0.13)
        out = {}
        for name, N, dE in (("Si", 2.8e19, 0.044), ("Ge", 1.05e19, 0.0126)):
            n0 = N * c
            x = math.exp((dE - 2 * kT) / kT)
            ND = n0 * (1 + 2 * x)
            out[name] = (sig3(n0), sig3(x), sig3(1 + 2 * x), sig3(ND), sig3(n0 / ND))
        self.assertEqual(out["Si"], (3.63e18, 0.74, 2.48, 9.01e18, 0.403))
        self.assertEqual(out["Ge"], (1.36e18, 0.22, 1.44, 1.96e18, 0.694))


if __name__ == "__main__":
    unittest.main()
