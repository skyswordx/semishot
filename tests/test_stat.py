"""第 4、5 章（杂质能级、平衡统计）里的数值核对：python3 -m unittest tests/test_stat.py -v"""
import math, unittest

q = 1.602176634e-19      # C
k0 = 8.617333e-5         # eV/K
h = 6.62607015e-34       # J s
m0 = 9.1093837e-31       # kg
kT300 = 0.0259           # eV，课件取值


def Nc(m_rel, T=300.0):
    """有效状态密度，cm^-3；m_rel = m/m0"""
    kT = k0 * T * q
    return 2 * (2 * math.pi * m_rel * m0 * kT / h ** 2) ** 1.5 / 1e6


def fermi(dE_over_kT):
    return 1 / (1 + math.exp(dE_over_kT))


def F_half(eta, n=20000, xmax=60.0):
    """费米积分 ∫0^∞ x^{1/2}/(1+e^{x-η}) dx（课件的定义，不带 2/√π），辛普森积分"""
    a, b = 0.0, max(xmax, eta + 60)
    # 换元 x = u^2 去掉根号奇点：∫ 2u^2/(1+e^{u^2-η}) du
    ub = math.sqrt(b)
    hstep = ub / n
    s = 0.0
    for i in range(n + 1):
        u = i * hstep
        x = u * u
        e = x - eta
        val = 2 * u * u / (1 + math.exp(e)) if e < 700 else 0.0
        w = 1 if i in (0, n) else (4 if i % 2 else 2)
        s += w * val
    return s * hstep / 3


def eg_si(T):
    return 1.170 - 4.73e-4 * T ** 2 / (T + 636)


class Impurity(unittest.TestCase):
    def test_hydrogenic(self):
        # 类氢模型：E = 13.6 eV × (m*/m0)/εr²，a* = 0.53 Å × εr m0/m*
        self.assertAlmostEqual(13.6 * 0.26 / 11.7 ** 2, 0.0258, places=4)
        self.assertAlmostEqual(13.6 * 0.26 / 12 ** 2, 0.0246, places=4)
        self.assertAlmostEqual(13.6 * 0.12 / 16 ** 2, 0.0064, places=4)
        self.assertAlmostEqual(0.53 * 12 / 0.26, 24.5, places=1)
        self.assertAlmostEqual(0.53 * 16 / 0.12, 70.7, places=1)
        # 硅中半径约 24.5 Å，约 4.5 个晶格常数
        self.assertAlmostEqual(24.5 / 5.43, 4.5, places=1)

    def test_occupancy(self):
        # E_D = E_F 时施主上有电子的几率 1/(1+1/2) = 2/3
        self.assertAlmostEqual(1 / (1 + 0.5), 2 / 3)
        # E_A = E_F 时受主上有空穴的几率 1/(1+1/4) = 0.8
        self.assertAlmostEqual(1 / (1 + 0.25), 0.8)


class DOS(unittest.TestCase):
    def test_dos_0_1eV(self):
        # 课件 3-1 p17：0~1 eV 之间单位体积的状态数，m = m0
        N = 4 * math.pi * (2 * m0) ** 1.5 / h ** 3 * (2 / 3) * (1 * q) ** 1.5
        self.assertAlmostEqual(N / 1e27, 4.5, places=1)  # m^-3

    def test_dos_kT(self):
        # Ec 到 Ec+kT 的状态数 = (2/3)(4π(2m)^{3/2}/h^3)(kT)^{3/2} = (2/(3√π))·... 与 Nc 的比
        ratio = (4 * math.pi * 2 ** 1.5 * (2 / 3)) / (2 * (2 * math.pi) ** 1.5)
        self.assertAlmostEqual(ratio, 4 / (3 * math.sqrt(math.pi)), places=12)
        self.assertAlmostEqual(ratio, 0.752, places=3)
        n = Nc(1.0) * ratio
        self.assertAlmostEqual(n / 1e19, 1.89, places=2)


class Fermi(unittest.TestCase):
    def test_examples(self):
        self.assertAlmostEqual(fermi(0), 0.5)
        self.assertAlmostEqual(fermi(1), 0.269, places=3)
        self.assertAlmostEqual(fermi(5), 0.0067, places=4)
        self.assertAlmostEqual(fermi(-5), 0.9933, places=4)
        # 玻尔兹曼近似在 E-EF = 3kT 时的相对误差
        self.assertAlmostEqual((math.exp(-3) - fermi(3)) / fermi(3), math.exp(-3), places=12)

    def test_Nc_Nv(self):
        self.assertAlmostEqual(Nc(1.0) / 1e19, 2.51, places=2)
        self.assertAlmostEqual(Nc(1.08) / 1e19, 2.82, places=2)
        self.assertAlmostEqual(Nc(0.59) / 1e19, 1.14, places=2)
        self.assertAlmostEqual(Nc(0.56) / 1e19, 1.05, places=2)
        self.assertAlmostEqual(Nc(0.068) / 1e17, 4.45, places=1)

    def test_given_EF(self):
        # 课件 3-2 p16：EF 比 Ec 低 0.25 eV
        n0 = 2.8e19 * math.exp(-0.25 / kT300)
        p0 = 1.04e19 * math.exp(-0.87 / kT300)
        self.assertAlmostEqual(n0 / 1e15, 1.8, places=1)
        self.assertAlmostEqual(p0 / 1e4, 2.7, places=1)


class Intrinsic(unittest.TestCase):
    def test_ni_si(self):
        ni = math.sqrt(2.8e19 * 1.1e19) * math.exp(-1.12 / (2 * kT300))
        self.assertAlmostEqual(ni / 1e9, 7.1, places=1)

    def test_Ei(self):
        d = 0.75 * kT300 * math.log(0.56 / 1.08)
        self.assertAlmostEqual(d * 1000, -12.8, places=1)

    def test_gaas_T(self):
        ni2 = 4.7e17 * 7.0e18 * math.exp(-1.42 / kT300)
        self.assertAlmostEqual(math.sqrt(ni2) / 1e6, 2.26, places=2)
        kT = kT300 * 450 / 300
        self.assertAlmostEqual(kT, 0.03885, places=5)
        ni2 = 4.7e17 * 7.0e18 * 1.5 ** 3 * math.exp(-1.42 / kT)
        self.assertAlmostEqual(math.sqrt(ni2) / 1e10, 3.85, places=2)


class Extrinsic(unittest.TestCase):
    def test_strong_ionization_si(self):
        ND, dE = 1e15, 0.044
        self.assertAlmostEqual(kT300 * math.log(2.8e19 / ND), 0.265, places=3)
        D = 2 * ND / 2.8e19 * math.exp(dE / kT300)
        self.assertAlmostEqual(D * 1e4, 3.9, places=1)  # 未电离只占 0.04 %
        n0 = ND / 2 + math.sqrt(ND ** 2 / 4 + 1.5e10 ** 2)
        self.assertAlmostEqual(1.5e10 ** 2 / n0 / 1e5, 2.25, places=2)

    def test_upper_limit_T(self):
        # 硅 ND = 1e15：ni(T) = ND 的温度（Nc,Nv ∝ T^{3/2}，Eg 用 Varshni）
        def ni(T):
            return math.sqrt(2.8e19 * 1.04e19 * (T / 300) ** 3) * math.exp(-eg_si(T) / (2 * k0 * T))
        lo, hi = 300.0, 1000.0
        for _ in range(80):
            mid = (lo + hi) / 2
            if ni(mid) < 1e15:
                lo = mid
            else:
                hi = mid
        self.assertAlmostEqual(lo, 566, delta=2)

    def test_weak_ionization(self):
        # 硅 ND=1e15，T=30 K 时弱电离式与严格解比较
        T, ND, dE = 30.0, 1e15, 0.044
        kT = k0 * T
        nc = 2.8e19 * (T / 300) ** 1.5
        weak = math.sqrt(nc * ND / 2) * math.exp(-dE / (2 * kT))
        exact = nc / 4 * math.exp(-dE / kT) * (-1 + math.sqrt(1 + 8 * ND / nc * math.exp(dE / kT)))
        self.assertLess(abs(weak - exact) / exact, 0.01)

    def test_degenerate_critical(self):
        # EF 在弱电离区达到最高点时恰好碰到 Ec 的掺杂浓度：ND = 2 Nc(T*) e^{3/2}，k0T* = 2ΔED/3
        def crit(dE, m):
            T = 2 * dE / 3 / k0
            return 2 * Nc(m, T) * math.exp(1.5)
        self.assertAlmostEqual(crit(0.044, 1.08) / 1e20, 3.0, delta=0.06)
        self.assertAlmostEqual(crit(0.012, 0.56) / 1e19, 1.6, places=1)
        # 系数 2.9e22 (m*/m0)^{3/2} (ΔED/eV)^{3/2}
        self.assertAlmostEqual(crit(0.044, 1.08) / (1.08 ** 1.5 * 0.044 ** 1.5) / 1e22, 2.9, places=1)


class Degenerate(unittest.TestCase):
    def test_fermi_integral_table(self):
        table = {-4: .016, -3: .043, -2: .115, -1: .291, 0: .678, 1: 1.396, 2: 2.502, 3: 3.977, 4: 5.771}
        for eta, v in table.items():
            self.assertAlmostEqual(F_half(eta), v, delta=0.002)
            boltz = math.sqrt(math.pi) / 2 * math.exp(eta)
            err = (boltz - F_half(eta)) / F_half(eta)
            ref = {-4: .014, -3: .026, -2: .043, -1: .12, 0: .307, 1: .726, 2: 1.617, 3: 3.476, 4: 7.384}[eta]
            if eta >= -1:
                self.assertAlmostEqual(err, ref, delta=0.01)


class Chapter5Extra(unittest.TestCase):
    def test_dos_mass(self):
        self.assertAlmostEqual(6 ** (2 / 3) * (0.98 * 0.19 ** 2) ** (1 / 3), 1.08, places=2)
        self.assertAlmostEqual(4 ** (2 / 3) * (1.64 * 0.082 ** 2) ** (1 / 3), 0.56, places=2)
        self.assertAlmostEqual((0.16 ** 1.5 + 0.53 ** 1.5) ** (2 / 3), 0.59, places=2)
        self.assertAlmostEqual((0.044 ** 1.5 + 0.36 ** 1.5) ** (2 / 3), 0.37, places=2)

    def test_fermi_table(self):
        for x, v in {-5: .993, -3: .953, -1: .731, 1: .269, 3: .047, 5: .0067}.items():
            self.assertAlmostEqual(fermi(x), v, delta=0.0006)
        for x, v in {2: .135, 3: .050, 5: .0067}.items():
            self.assertAlmostEqual(math.exp(-x), v, delta=0.001)

    def test_compensated(self):
        n0 = 3e15 - 1e15
        self.assertAlmostEqual(1.5e10 ** 2 / n0 / 1e5, 1.125, places=3)
        self.assertAlmostEqual(kT300 * math.log(2.8e19 / n0), 0.247, places=3)
        self.assertAlmostEqual(kT300 * math.log(n0 / 1.5e10), 0.306, places=3)

    def test_EF_doping_table(self):
        rows = {1e14: (.325, .228, .299), 1e15: (.265, .288, .240), 1e16: (.206, .347, .180),
                1e17: (.146, .407, .120), 1e18: (.086, .467, .061)}
        for N, (a, b, c) in rows.items():
            self.assertAlmostEqual(kT300 * math.log(2.8e19 / N), a, delta=0.0006)
            self.assertAlmostEqual(kT300 * math.log(N / 1.5e10), b, delta=0.0006)
            self.assertAlmostEqual(kT300 * math.log(1.04e19 / N), c, delta=0.0006)
        self.assertAlmostEqual(kT300 * math.log(10), 0.0596, places=4)

    def test_D_minus(self):
        f = lambda N: 2 * N / 2.8e19 * math.exp(0.044 / kT300)
        self.assertAlmostEqual(f(1e17), 0.039, places=3)
        self.assertAlmostEqual(f(1e18), 0.39, places=2)

    def test_EF_max(self):
        self.assertAlmostEqual(1 / (2 * math.exp(1.5)), 0.11, places=2)

    def test_degenerate_formal(self):
        c = 2 / math.sqrt(math.pi) * F_half(0)
        self.assertAlmostEqual(c, 0.765, places=3)
        fac = 1 + 2 * math.exp(0.044 / kT300)
        self.assertAlmostEqual(fac, 11.9, places=1)
        self.assertAlmostEqual(c * 2.8e19 * fac / 1e20, 2.6, places=1)
        self.assertAlmostEqual(1 / fac, 0.084, places=3)

    def test_boltz_error_negative_eta(self):
        for eta, v in {-4: .0065, -3: .017, -2: .047}.items():
            b = math.sqrt(math.pi) / 2 * math.exp(eta)
            self.assertAlmostEqual((b - F_half(eta)) / F_half(eta), v, delta=0.001)

    def test_ni_si_text(self):
        ni = math.sqrt(2.8e19 * 1.1e19) * math.exp(-1.12 / (2 * kT300))
        self.assertAlmostEqual(ni / 1e9, 7.1, places=1)
        self.assertAlmostEqual(2.51e19 * 1.08 ** 1.5 / 1e19, 2.82, places=2)
        self.assertAlmostEqual(2.51e19 * 0.59 ** 1.5 / 1e19, 1.14, places=2)
        self.assertAlmostEqual(1.5 ** 1.5, 1.84, places=2)


class ReviewFixes(unittest.TestCase):
    """第 4 到 7 章修订时新增的数值。"""

    def test_purity_ratio(self):  # 纯度上限按原子比例读
        for ni, N, lim in ((2.4e13, 4.4e22, 1e-9), (1.5e10, 5e22, 1e-12), (1.1e7, 4.4e22, 1e-15)):
            r = ni / N
            self.assertTrue(lim / 10 < r < lim)
        self.assertAlmostEqual(2.4e13 / 4.4e22 / 1e-10, 5.5, delta=0.1)
        self.assertAlmostEqual(1.1e7 / 4.4e22 / 1e-16, 2.5, delta=0.05)
        self.assertAlmostEqual(1e-12 * 5e22 / 1e10, 5.0)

    def test_doping_ratio(self):  # 第 4 章：1e14 对应每五亿个原子
        self.assertAlmostEqual(5e22 / 1e14 / 1e8, 5.0)
        self.assertAlmostEqual(5e22 / 1e18 / 1e4, 5.0)

    def test_hydrogenic_atoms(self):  # 半径 24.5 A 的球里约三千个硅原子
        V = 4 / 3 * math.pi * 24.5 ** 3
        self.assertAlmostEqual(V / 1e4, 6.2, delta=0.1)
        self.assertAlmostEqual(V * 0.05 / 1e3, 3.1, delta=0.1)

    def test_mc_si(self):  # 电导有效质量 3/mc = 1/ml + 2/mt
        self.assertAlmostEqual(3 / (1 / 0.98 + 2 / 0.19), 0.26, places=2)

    def test_Ei_with_059(self):  # 用 0.59 算 Ei 偏移
        self.assertAlmostEqual(0.75 * kT300 * math.log(0.59 / 1.08) * 1e3, -11.7, delta=0.1)

    def test_EF_peak(self):  # dEF/dT = k/2 (ln(ND/2Nc) - 3/2)，最高点 Nc = ND/(2e^1.5)
        self.assertAlmostEqual(1 / (2 * math.exp(1.5)), 0.11, places=2)

    def test_Ec_minus_Ei(self):  # 两条路算 EF 相差约 20 meV
        EcEi = 1.12 - (0.56 + kT300 / 2 * math.log(1.04 / 2.8))
        self.assertAlmostEqual(EcEi, 0.573, places=3)
        s = kT300 * math.log(2.8e19 / 1e15) + kT300 * math.log(1e15 / 1.5e10)
        self.assertAlmostEqual(s, 0.553, places=3)

    def test_ionization_levels(self):  # 1e18：39%、28%、23%
        dE = 0.044
        self.assertAlmostEqual(2e18 / 2.8e19 * math.exp(dE / kT300), 0.39, delta=0.01)
        EcEF = kT300 * math.log(28)
        self.assertAlmostEqual(1 / (1 + 0.5 * math.exp((EcEF - dE) / kT300)), 0.28, delta=0.01)
        X = math.exp(dE / kT300) / 2.8e19
        n0 = (-1 + math.sqrt(1 + 8 * X * 1e18)) / (4 * X)
        self.assertAlmostEqual(1 - n0 / 1e18, 0.23, delta=0.01)

    def test_boltz_error_table(self):  # 单个状态 2kT 处 13.5%，n0 在 xi=-2 处约 5%
        self.assertAlmostEqual(math.exp(-2), 0.135, places=3)
        eta = -2
        b = math.sqrt(math.pi) / 2 * math.exp(eta)
        self.assertAlmostEqual((b - F_half(eta)) / F_half(eta), 0.047, delta=0.001)

    def test_comp_EF_ch04(self):  # 第 4 章补偿例题补上的 EF
        self.assertAlmostEqual(kT300 * math.log(2.8e19 / 2e16), 0.188, places=3)
        self.assertAlmostEqual(kT300 * math.log(2e16 / 1.5e10), 0.365, places=3)


if __name__ == '__main__':
    unittest.main()
