"""第 6 章（载流子的漂移、散射与霍尔效应）正文数值与公式的独立核对。只用标准库。"""
import math
import unittest

q = 1.602e-19
m0 = 9.109e-31
k0 = 8.617e-5  # eV/K
h = 6.626e-34


def rel(a, b):
    return abs(a - b) / abs(b)


def mu_n_ct(N):  # 正文 μ–N 图用的 Caughey-Thomas 式（Si 电子）
    return 65 + 1265 / (1 + (N / 8.5e16) ** 0.72)


def mu_p_ct(N):  # Si 空穴
    return 47.7 + 447.3 / (1 + (N / 6.3e16) ** 0.76)


class TestConductivity(unittest.TestCase):
    def test_rho_n(self):  # ex:rho
        self.assertAlmostEqual(1 / (1e16 * q * 1350), 0.46, delta=0.005)
        # 迁移率降到 1100～1200 时电阻率约 0.5
        for mu in (1100, 1200):
            self.assertAlmostEqual(1 / (1e16 * q * mu), 0.5, delta=0.07)
        self.assertLess(rel(mu_n_ct(1e16), 1100), 0.02)

    def test_drift_comp(self):  # ex:drift-comp
        n0 = 1e15 - 1e14
        p0 = (1.5e10) ** 2 / n0
        self.assertAlmostEqual(p0, 2.5e5, delta=1)
        J = q * (n0 * 1350 + p0 * 480) * 35
        self.assertAlmostEqual(J, 6.81, delta=0.01)

    def test_intrinsic_rho(self):  # ex:rho-intr，课件 4-2 p12
        si = 1 / (1.5e10 * q * (1350 + 500))
        ge = 1 / (2.4e13 * q * (3900 + 1900))
        ge2 = 1 / (2.3e13 * q * (3900 + 1900))
        gaas = 1 / (1.1e7 * q * (8000 + 400))
        self.assertLess(rel(si, 2.25e5), 0.01)
        self.assertLess(rel(si, 2.3e5), 0.03)
        self.assertAlmostEqual(ge, 45, delta=0.5)
        self.assertAlmostEqual(ge2, 47, delta=0.5)
        self.assertLess(rel(gaas, 6.8e7), 0.01)
        self.assertGreater(gaas / 200, 1e5)  # 课件的 200 Ω·cm 差了五个数量级以上


class TestScattering(unittest.TestCase):
    def test_tau_integral(self):  # τ = ∫ t N P dt / N0 = 1/P，v̄d = -aτ
        P = 3.0
        dt, s = 1e-4, 0.0
        t = 0.0
        while t < 20 / P:
            w = math.exp(-P * t) * P * dt
            s += t * w
            t += dt
        self.assertLess(rel(s, 1 / P), 1e-3)

    def test_conductivity_mass(self):  # ex:mc
        mc = 3 / (1 / 0.98 + 2 / 0.19)
        self.assertAlmostEqual(1 / mc, 3.85, delta=0.01)
        self.assertAlmostEqual(mc, 0.26, delta=0.002)
        tau = 0.135 * 0.26 * m0 / q
        self.assertLess(rel(tau, 2.0e-13), 0.02)
        self.assertLess(rel(1 / tau, 5e12), 0.03)
        lfree = 1e5 * tau
        self.assertLess(rel(lfree, 2e-8), 0.02)
        self.assertTrue(30 < lfree / 0.543e-9 < 40)

    def test_valley_average(self):  # J_x 三对能谷平均等于 μc
        ml, mt = 0.98, 0.19
        mu1, mu2, mu3 = 1 / ml, 1 / mt, 1 / mt
        self.assertLess(rel((mu1 + mu2 + mu3) / 3, 1 / (3 / (1 / ml + 2 / mt))), 1e-12)

    def test_electron_wavelength(self):  # 课件 4-1 p36
        lam = h / (m0 * 1e5)
        self.assertTrue(5e-9 < lam < 1e-8)

    def test_phonon_q(self):  # |k'|=|k| 时 q = 2k sin(θ/2)
        k, th = 1.0, 0.7
        kp = (k * math.cos(th), k * math.sin(th))
        qv = math.hypot(kp[0] - k, kp[1])
        self.assertAlmostEqual(qv, 2 * k * math.sin(th / 2), places=12)


class TestMobilityNT(unittest.TestCase):
    def test_lattice_scaling(self):  # ex:mu-T
        self.assertAlmostEqual(1350 * (4 / 3) ** -1.5, 877, delta=1)
        self.assertAlmostEqual(1350 * (2 / 3) ** -1.5, 2480, delta=2)
        self.assertAlmostEqual(1 / (1 / 1350 + 1 / 2000), 806, delta=1)

    def test_peak_temperature(self):  # μ–T 图：重掺杂曲线在 μs=μi 处取峰，约 570 K
        def mu(T, mi0):
            return 1 / (1 / (1350 * (T / 300) ** -1.5) + 1 / (mi0 * (T / 300) ** 1.5))
        Ts = [100 + i for i in range(601)]
        Tpk = max(Ts, key=lambda T: mu(T, 200))
        self.assertAlmostEqual(Tpk, 300 * (1350 / 200) ** (1 / 3), delta=1.5)
        self.assertAlmostEqual(Tpk, 567, delta=3)
        # 轻掺杂单调下降
        self.assertGreater(mu(200, 1e30), mu(400, 1e30))

    def test_compensation(self):  # ex:comp-mu
        self.assertLess(rel(mu_n_ct(2.1e17), 500), 0.01)
        ra = 1 / (1e16 * q * 1100)
        rb = 1 / (1e16 * q * 500)
        self.assertAlmostEqual(ra, 0.57, delta=0.005)
        self.assertAlmostEqual(rb, 1.25, delta=0.005)
        self.assertGreater(rb / ra, 2)

    def test_mu_curve_flat_low_N(self):  # μ–N 图：低于 1e15 几乎不变
        self.assertLess(rel(mu_n_ct(1e14), mu_n_ct(1e15)), 0.06)
        self.assertLess(rel(mu_p_ct(1e14), mu_p_ct(1e15)), 0.06)
        self.assertLess(mu_n_ct(1e18), 0.3 * mu_n_ct(1e14))


class TestResistivityT(unittest.TestCase):
    def test_ni_doubling(self):  # ex:ni-double，课件 4-2 p15
        def dT(Eg, T=300):
            return math.log(2) / (1.5 / T + Eg / (2 * k0 * T ** 2))
        self.assertAlmostEqual(1.5 / 300 + 1.12 / (2 * k0 * 300 ** 2), 0.0772, delta=0.0002)
        self.assertAlmostEqual(dT(1.12), 9.0, delta=0.1)
        self.assertAlmostEqual(1.5 / 300 + 0.67 / (2 * k0 * 300 ** 2), 0.0482, delta=0.0002)
        self.assertAlmostEqual(dT(0.67), 14.4, delta=0.2)
        self.assertAlmostEqual(dT(1.21), 8.4, delta=0.1)
        self.assertAlmostEqual(dT(0.785), 12.5, delta=0.1)


class TestHot(unittest.TestCase):
    def test_hot(self):  # ex:hot
        self.assertAlmostEqual(1350 * 100, 1.35e5)
        self.assertGreater(1350 * 1e4, 1e7)
        self.assertAlmostEqual(1 / 1e-4, 1e4)  # 1 V / 1 μm = 1e4 V/cm

    def test_velocity_curves(self):  # 漂移速度图里的经验式：弱场线性、强场饱和、GaAs 有峰
        def si_e(E):
            return 1350 * E / math.sqrt(1 + (1350 * E / 1e7) ** 2)

        def gaas(E):
            x = (E / 4000) ** 4
            return (8000 * E + 1e7 * x) / (1 + x)
        self.assertLess(rel(si_e(100), 1350 * 100), 1e-3)
        self.assertLess(rel(si_e(2e5), 1e7), 0.01)
        vmax = max(gaas(E) for E in range(1000, 20000, 50))
        self.assertGreater(vmax, 1.8e7)
        self.assertLess(gaas(2e5), vmax)


class TestHall(unittest.TestCase):
    def test_courseware_example(self):  # ex:hall-kj，课件 6-H p9
        d, W, l = 1e-5, 1e-4, 1e-3
        I, Vx, VH, B = 1e-3, 12.5, -6.25e-3, 5e-2
        RH = VH * d / (I * B)
        self.assertLess(rel(RH, -1.25e-3), 1e-9)
        n = 1 / (abs(RH) * 1.6e-19)
        self.assertLess(rel(n, 5e21), 1e-9)
        mu = I * l / (W * d * 1.6e-19 * n * Vx)
        self.assertLess(rel(mu, 0.10), 1e-9)

    def test_review_example(self):  # ex:hall-rev，总复习课件 p56
        sigma = 3 / (500 * 0.6 * 0.1)  # S/cm
        self.assertAlmostEqual(sigma, 0.1)
        RH = 5e-3 * 1e-3 / (10e-3 * 0.5)
        self.assertAlmostEqual(RH, 1e-3)
        p = 1 / (1.6e-19 * RH)
        self.assertLess(rel(p, 6.25e21), 1e-9)
        muH = RH * sigma * 100  # S/m
        self.assertAlmostEqual(muH, 1e-2)
        self.assertAlmostEqual(p * 1.6e-19 * muH, sigma * 100)

    def test_hall_angle(self):  # ex:hall-angle
        th = math.degrees(math.atan(0.135 * 0.5))
        self.assertAlmostEqual(th, 3.9, delta=0.05)

    def test_lorentz_direction(self):  # 空穴、电子都被推向 -y
        def cross(a, b):
            return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
        B = (0, 0, 1)
        Fh = cross((1, 0, 0), B)  # +q，速度 +x
        Fe = tuple(-c for c in cross((-1, 0, 0), B))  # -q，速度 -x
        self.assertEqual(Fh[1], -1)
        self.assertEqual(Fe[1], -1)

    def test_two_carrier(self):  # fml:hall-two 与 ex:hall-two
        def RH(n, p, mun, mup):
            return (p * mup ** 2 - n * mun ** 2) / (q * (p * mup + n * mun) ** 2)
        mun, mup, ni = 1350, 480, 1.5e10
        b = mun / mup
        # b 形式与 μ 形式一致，分母是 (p+nb)^2
        n, p = 3e12, 7e13
        self.assertLess(rel(RH(n, p, mun, mup), (p - n * b * b) / (q * (p + n * b) ** 2)), 1e-12)
        # 单一载流子极限
        self.assertLess(rel(RH(0, 1e15, mun, mup), 1 / (q * 1e15)), 1e-12)
        self.assertLess(rel(RH(1e15, 0, mun, mup), -1 / (q * 1e15)), 1e-12)
        # 本征
        Ri = RH(ni, ni, mun, mup)
        self.assertAlmostEqual((b - 1) / (b + 1), 0.475, delta=0.001)
        self.assertLess(rel(Ri, -1.98e8), 0.005)
        self.assertAlmostEqual(b * b, 7.9, delta=0.02)
        self.assertLess(abs(b * b * mup ** 2 - mun ** 2) / mun ** 2, 1e-12)  # p=nb^2 时分子为零

    def test_two_carrier_curve(self):  # R_H 随温度的图：p 型过零变号，n 型始终为负
        b = 2.8

        def curves(x):
            t = 10 ** x
            a = 0.5 + math.sqrt(0.25 + t * t)
            c = t * t / a
            return (a - c * b * b) / (a + c * b) ** 2, (c - a * b * b) / (c + a * b) ** 2
        xs = [-2.5 + i * 0.01 for i in range(401)]
        rp = [curves(x)[0] for x in xs]
        rn = [curves(x)[1] for x in xs]
        self.assertAlmostEqual(rp[0], 1.0, delta=0.001)
        self.assertAlmostEqual(rn[0], -1.0, delta=0.001)
        self.assertTrue(any(r < 0 for r in rp))
        self.assertTrue(all(r < 0 for r in rn))
        self.assertGreater(min(rp), -1.15)


if __name__ == '__main__':
    unittest.main()
