"""第 7 章（pn 结，文件 ch08-pn.tex）正文数值与公式的独立核对。只用标准库。
全章例题大多用同一个硅突变结：p 区 NA=1e17，n 区 ND=1e15 cm^-3，300 K（课件 6-1 p22 的例题）。
另有课件 p22 锗结、p24 势垒区载流子估算、课堂练习一（异质结）和线性缓变结公式的核对。"""
import math
import unittest

q = 1.602e-19        # C
kT = 0.0259          # eV，数值上也等于 k0T/q（V）
ni = 1.5e10          # cm^-3
eps = 11.9 * 8.854e-14  # F/cm
NA, ND = 1e17, 1e15
A = 1e-4             # cm^2
Dn, tn = 21.0, 0.5e-6   # p 区电子
Dp, tp = 12.4, 1e-6     # n 区空穴


def rel(a, b):
    return abs(a - b) / abs(b)


def vd(na, nd):
    return kT * math.log(na * nd / ni ** 2)


def xd(v, na=NA, nd=ND):
    """耗尽层宽度，v 为外加电压（正偏为正）。"""
    return math.sqrt(2 * eps * (na + nd) * (vd(na, nd) - v) / (q * na * nd))


VD = vd(NA, ND)
Ln, Lp = math.sqrt(Dn * tn), math.sqrt(Dp * tp)
np0, pn0 = ni ** 2 / NA, ni ** 2 / ND
Js = q * Dn * np0 / Ln + q * Dp * pn0 / Lp


class TestBuiltIn(unittest.TestCase):
    def test_eps(self):
        self.assertLess(rel(eps, 1.054e-12), 1e-3)

    def test_fermi_positions(self):  # ex:pn-vd (1)(2)
        a = kT * math.log(ND / ni)
        b = kT * math.log(NA / ni)
        self.assertAlmostEqual(math.log(ND / ni), 11.11, places=2)
        self.assertAlmostEqual(math.log(NA / ni), 15.71, places=2)
        self.assertAlmostEqual(a, 0.288, places=3)
        self.assertAlmostEqual(b, 0.407, places=3)
        self.assertAlmostEqual(a + b, VD, places=12)
        self.assertAlmostEqual(math.log(NA * ND / ni ** 2), 26.82, places=2)
        self.assertAlmostEqual(VD, 0.695, places=3)

    def test_heavier(self):  # ex:pn-vd (3)
        v2 = vd(1e18, 1e16)
        self.assertAlmostEqual(math.log(1e34 / ni ** 2), 31.43, places=2)
        self.assertAlmostEqual(v2, 0.814, places=3)
        self.assertAlmostEqual(v2 - VD, kT * math.log(100), places=10)
        self.assertAlmostEqual(kT * math.log(100), 0.119, places=3)
        self.assertLess(v2, 1.12)

    def test_courseware_si_ge(self):  # ex:pn-vd (1)，课件 p22：Si 0.70 V，Ge 0.32 V
        self.assertLess(rel(VD, 0.70), 0.01)             # 0.695 V，与课件 0.70 V 相差不到 1%
        ge = kT * math.log(NA * ND / 2.4e13 ** 2)
        self.assertAlmostEqual(math.log(NA * ND / 2.4e13 ** 2), 12.06, places=2)
        self.assertAlmostEqual(ge, 0.312, places=3)      # 正文：0.31 V
        ge2 = kT * math.log(NA * ND / 2.0e13 ** 2)
        self.assertAlmostEqual(ge2, 0.32, places=2)      # 易错框：ni=2.0e13 时得 0.32 V
        self.assertLess(ge, VD / 2)                      # 不到硅的一半

    def test_boltzmann_form(self):  # n_p0 = n_n0 exp(-qVD/kT)
        self.assertLess(rel(ND * math.exp(-VD / kT), np0), 1e-9)

    def test_decade(self):  # 每增加 0.06 V 约大 10 倍
        self.assertAlmostEqual(kT * math.log(10), 0.0596, places=4)


class TestDepletion(unittest.TestCase):
    def test_zero_bias(self):  # ex:pn-depl
        X = xd(0)
        xn, xp = X * NA / (NA + ND), X * ND / (NA + ND)
        self.assertAlmostEqual(X * 1e4, 0.961, places=3)
        self.assertAlmostEqual(xn * 1e4, 0.951, places=3)
        self.assertAlmostEqual(xp * 1e4, 0.0095, places=4)
        Em = 2 * VD / X
        self.assertLess(rel(Em, 1.45e4), 0.005)
        self.assertLess(rel(q * ND * xn / eps, Em), 1e-9)
        X1 = math.sqrt(2 * eps * VD / (q * ND))
        self.assertAlmostEqual(X1 * 1e4, 0.956, places=3)
        self.assertAlmostEqual((X - X1) / X, 0.005, places=3)

    def test_charge_and_potential(self):  # NA xp = ND xn，VD = q(NA xp^2 + ND xn^2)/(2 eps)
        X = xd(0)
        xn, xp = X * NA / (NA + ND), X * ND / (NA + ND)
        self.assertLess(rel(NA * xp, ND * xn), 1e-12)
        self.assertLess(rel(q * (NA * xp ** 2 + ND * xn ** 2) / (2 * eps), VD), 1e-9)

    def test_onesided_error(self):  # 浓度差两个数量级，单边近似误差在 1% 以内
        self.assertLess(1 - 1 / math.sqrt(1.01), 0.01)

    def test_reverse_10V(self):  # ex:pn-cap (1)
        X = xd(-10)
        self.assertAlmostEqual(VD + 10, 10.695, places=3)
        self.assertAlmostEqual(X * 1e4, 3.77, places=2)
        self.assertLess(rel(2 * (VD + 10) / X, 5.67e4), 0.005)
        self.assertAlmostEqual((VD + 10) / VD, 15.4, places=1)
        self.assertAlmostEqual(X / xd(0), 3.92, places=2)


class TestCurrent(unittest.TestCase):
    def test_saturation(self):  # ex:pn-js
        self.assertAlmostEqual(np0, 2.25e3)
        self.assertAlmostEqual(pn0, 2.25e5)
        self.assertLess(rel(Ln, 3.24e-3), 0.002)
        self.assertLess(rel(Lp, 3.52e-3), 0.002)
        jn = q * Dn * np0 / Ln
        jp = q * Dp * pn0 / Lp
        self.assertLess(rel(jn, 2.34e-12), 0.005)
        self.assertLess(rel(jp, 1.27e-10), 0.005)
        self.assertLess(rel(Js, 1.29e-10), 0.005)
        self.assertAlmostEqual(jp / Js, 0.98, places=2)
        self.assertLess(rel(Js * A, 1.29e-14), 0.005)
        # 两种写法相同
        self.assertLess(rel(q * ni ** 2 * (Dn / (Ln * NA) + Dp / (Lp * ND)), Js), 1e-12)

    def test_forward_05(self):
        e = math.exp(0.5 / kT)
        self.assertLess(rel(e, 2.42e8), 0.002)
        self.assertLess(rel(Js * e, 3.13e-2), 0.005)
        self.assertLess(rel(Js * e * A, 3.13e-6), 0.005)
        pb = pn0 * e
        self.assertLess(rel(pb, 5.4e13), 0.01)
        self.assertAlmostEqual(pb / ND, 0.05, places=2)
        pb6 = pn0 * math.exp(0.6 / kT)
        self.assertLess(rel(pb6, 2.6e15), 0.01)
        self.assertGreater(pb6, ND)

    def test_generation(self):  # ex:pn-cap (3)
        JG = q * ni * xd(-10) / (2 * 1e-6)
        self.assertLess(rel(JG, 4.53e-7), 0.005)
        self.assertAlmostEqual(JG / Js, 3500, delta=20)
        self.assertLess(rel(JG * A, 45e-12), 0.01)
        self.assertLess(rel(Js * A * 1e12, 0.013), 0.01)

    def test_srh_generation_rate(self):  # n=p=0，n1=p1=ni，tau_n=tau_p=tau 时 U=-ni/(2 tau)
        tau, Nt = 1e-6, 1e14
        r = 1 / (Nt * tau)
        U = -Nt * r * r * ni ** 2 / (r * ni + r * ni)
        self.assertLess(rel(U, -ni / (2 * tau)), 1e-12)

    def test_recombination_vs_diffusion(self):  # 正偏 0.5 V 扩散电流占主导
        Jr = q * ni * xd(0.5) / (2 * 1e-6) * math.exp(0.5 / (2 * kT))
        self.assertGreater(Js * math.exp(0.5 / kT) / Jr, 10)

    def test_ideality_decade(self):  # m=1 约 60 mV，m=2 约 120 mV 每十倍
        self.assertAlmostEqual(kT * math.log(10) * 1000, 60, delta=1)
        self.assertAlmostEqual(2 * kT * math.log(10) * 1000, 120, delta=1)


class TestCapacitance(unittest.TestCase):
    def test_barrier(self):  # ex:pn-cap (2)
        c0 = eps / xd(0)
        c10 = eps / xd(-10)
        self.assertLess(rel(c0, 1.10e-8), 0.005)
        self.assertLess(rel(c0 * A * 1e12, 1.10), 0.005)
        self.assertLess(rel(c10, 2.80e-9), 0.005)
        self.assertLess(rel(c10 * A * 1e12, 0.280), 0.005)
        # 两种写法相同
        v = VD + 10
        c10b = math.sqrt(q * eps * NA * ND / (2 * (NA + ND) * v))
        self.assertLess(rel(c10b, c10), 1e-12)

    def test_forward(self):  # ex:pn-cap (4)
        X = xd(0.5)
        self.assertAlmostEqual(VD - 0.5, 0.195, places=3)
        self.assertAlmostEqual(X * 1e4, 0.509, places=3)
        ct = A * eps / X
        self.assertLess(rel(ct * 1e12, 2.07), 0.005)
        self.assertLess(rel(np0 * Ln, 7.29), 0.002)
        self.assertLess(rel(pn0 * Lp, 792), 0.001)
        cd = A * q * (np0 * Ln + pn0 * Lp) * math.exp(0.5 / kT) / kT
        self.assertLess(rel(cd, 1.20e-10), 0.005)
        self.assertAlmostEqual(cd / ct, 58, delta=2)  # 约 60 倍
        # 由储存电荷求导得到同一结果（数值微分）
        Q = lambda v: q * A * (np0 * Ln + pn0 * Lp) * (math.exp(v / kT) - 1)
        h = 1e-6
        self.assertLess(rel((Q(0.5 + h) - Q(0.5 - h)) / (2 * h), cd), 1e-6)


class TestBreakdown(unittest.TestCase):
    def test_avalanche(self):  # ex:pn-vb
        Ec = 3e5
        VB = eps * Ec ** 2 / (2 * q * ND)
        self.assertAlmostEqual(VB, 296, delta=0.5)
        X = eps * Ec / (q * ND)
        self.assertLess(rel(X, 1.97e-3), 0.005)
        self.assertLess(rel(2 * VB / Ec, X), 1e-12)
        self.assertAlmostEqual(0.7 / VB, 0.002, places=3)
        self.assertGreater(VB, 6 * 1.12)

    def test_criteria(self):
        self.assertAlmostEqual(4 * 1.12, 4.5, delta=0.05)
        self.assertAlmostEqual(6 * 1.12, 6.7, delta=0.05)


if __name__ == '__main__':
    unittest.main()


class TestCarrierDistribution(unittest.TestCase):
    """ex:pn-est，课件 6-1 p24：V_D=0.7 V，Ec(x)=Ecn+0.1 eV，kT=0.026 eV。"""
    kt = 0.026

    def test_factors(self):
        fn = math.exp(-0.1 / self.kt)
        fp = math.exp(-(0.7 - 0.1) / self.kt)
        self.assertAlmostEqual(fn, 0.0214, places=4)
        self.assertLess(abs(1 / fn - 50), 4)             # 约 1/50（实为 1/46.8）
        self.assertLess(rel(fp, 9.5e-11), 0.01)
        self.assertAlmostEqual(math.log10(fp), -10, delta=0.1)

    def test_numbers(self):
        self.assertLess(rel(ND * math.exp(-0.1 / self.kt), 2.1e13), 0.02)
        self.assertLess(rel(NA * math.exp(-0.6 / self.kt), 9.5e6), 0.01)

    def test_both_forms_agree(self):  # n_p0 e^{qV/kT} = n_n0 e^{(qV-qVD)/kT}
        for v in (0.1, 0.3, 0.6):
            a = np0 * math.exp(v / kT)
            b = ND * math.exp((v - VD) / kT)
            self.assertLess(rel(a, b), 1e-9)


class TestHetero(unittest.TestCase):
    """ex:pn-hetero：p-Ge / n-GaAs。"""
    chi1, eg1, chi2, eg2 = 4.13, 0.67, 4.07, 1.43

    def test_offsets(self):
        dec = self.chi1 - self.chi2
        dev = (self.eg2 - self.eg1) - (self.chi1 - self.chi2)
        self.assertAlmostEqual(dec, 0.06, places=10)
        self.assertAlmostEqual(dev, 0.70, places=10)
        self.assertAlmostEqual(dec + dev, self.eg2 - self.eg1, places=10)

    def test_vd(self):
        w1 = self.chi1 + self.eg1 - 0.10
        w2 = self.chi2 + 0.10
        self.assertAlmostEqual(w1, 4.70, places=10)
        self.assertAlmostEqual(w2, 4.17, places=10)
        self.assertAlmostEqual(w1 - w2, 0.53, places=10)
        self.assertAlmostEqual((self.chi1 - self.chi2) + self.eg1 - 0.20, 0.53, places=10)


class TestLinearGraded(unittest.TestCase):
    """fml:linear：数值积分 rho = q a x 的泊松方程，核对 V_D、E_m 与 X_D 的关系。"""

    def test_poisson(self):
        a, xd_ = 1e20, 2e-5          # cm^-4，cm（任取）
        c = q * a / eps
        n = 20000
        h = xd_ / n
        E, V, Em = 0.0, 0.0, 0.0
        for i in range(n):           # 从 -XD/2 积到 XD/2，dE/dx = rho/eps，dV/dx = -E
            x = -xd_ / 2 + (i + 0.5) * h
            E += c * x * h
            V -= (E - c * x * h / 2) * h
            Em = min(Em, E)
        self.assertLess(abs(E), 1e-6 * abs(Em))          # 两端电场为零
        self.assertLess(rel(V, q * a * xd_ ** 3 / (12 * eps)), 1e-4)
        self.assertLess(rel(-Em, q * a * xd_ ** 2 / (8 * eps)), 1e-3)
        self.assertLess(rel(-Em, 1.5 * V / xd_), 1e-3)
        self.assertLess(rel((12 * eps * V / (q * a)) ** (1 / 3), xd_), 1e-4)
