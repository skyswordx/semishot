"""第 5b 章（漂移、散射、迁移率、电阻率与霍尔效应）习题精解 tex/tiku-ch05b-drift.tex 的数值核对。
python3 -m unittest tests/test_tiku_drift.py -v
只用标准库。每个测试对应一道题，按三位有效数字核对。"""
import math
import unittest

q = 1.602e-19          # C
kB = 1.381e-23         # J/K
k0 = 8.617e-5          # eV/K
m0 = 9.109e-31         # kg
NA_av = 6.022e23       # mol^-1
ni_si = 1.5e10         # cm^-3
ni_ge = 2.4e13         # cm^-3


def sig3(x):
    return float(f"{x:.3g}")


def rel(a, b):
    return abs(a - b) / abs(b)


class ScatteringAndMobility(unittest.TestCase):
    def test_X25_1(self):
        # 课件取 k0T = 0.026 eV，q = 1.6e-19 C，mn = 3e-31 kg，μn = 0.39 m^2/(V s)
        kT_J = 0.026 * 1.6e-19
        mn = 3e-31
        mu_si = 0.39
        v_bar = math.sqrt(3 * kT_J / mn) * 100  # cm/s
        self.assertEqual(sig3(v_bar), 2.04e7)
        tau = mu_si * mn / 1.6e-19
        self.assertEqual(sig3(tau), 7.31e-13)
        l = sig3(v_bar) * sig3(tau)
        self.assertEqual(sig3(l), 1.49e-5)
        vd = -3900 * 10
        self.assertEqual(sig3(vd), -3.90e4)
        self.assertLess(rel(abs(vd) / sig3(v_bar), 1.9e-3), 0.02)
        self.assertEqual(sig3(abs(vd) * sig3(tau)), 2.85e-8)

    def test_L4_19(self):
        mc = 0.26 * m0
        v_rms = math.sqrt(3 * kB * 300 / mc) * 100  # cm/s
        self.assertEqual(sig3(v_rms), 2.29e7)
        v_rms_m0 = math.sqrt(3 * kB * 300 / m0) * 100
        self.assertEqual(sig3(v_rms_m0), 1.17e7)
        vd_10 = 1500 * 10
        self.assertEqual(sig3(vd_10), 1.50e4)
        self.assertLess(rel(vd_10 / sig3(v_rms), 6.5e-4), 0.02)
        vd_1e4 = 1500 * 1e4
        self.assertEqual(sig3(vd_1e4), 1.50e7)
        self.assertLess(rel(vd_1e4 / sig3(v_rms), 0.65), 0.01)
        mu_sat = 1e7 / 1e4
        self.assertEqual(sig3(mu_sat), 1e3)


class ConductivityAndDoping(unittest.TestCase):
    def test_Z47_1(self):
        ND, NA = 1e15, 1e14
        n0 = ND - NA
        self.assertEqual(sig3(n0), 9.00e14)
        p0 = ni_si ** 2 / n0
        self.assertEqual(sig3(p0), 2.50e5)
        J = q * n0 * 1350 * 35
        self.assertEqual(sig3(J), 6.81)
        Jp = q * p0 * 480 * 35
        self.assertEqual(sig3(Jp), 6.73e-10)
        J_16 = 1.6e-19 * n0 * 1350 * 35
        self.assertEqual(sig3(J_16), 6.80)

    def test_X24_1(self):
        rho_i = 47.0
        ni = 1 / (rho_i * q * (3600 + 1700))
        self.assertEqual(sig3(ni), 2.51e13)
        ND = 4.4e22 * 1e-6
        self.assertEqual(sig3(ND), 4.40e16)
        p0 = (2.5e13) ** 2 / ND
        self.assertEqual(sig3(p0), 1.42e10)
        rho = 1 / (ND * q * 3600)
        self.assertEqual(sig3(rho), 3.94e-2)

    def test_L4_2(self):
        sigma_i = ni_si * q * (1450 + 500)
        self.assertEqual(sig3(sigma_i), 4.69e-6)
        ND = 5.00e22 * 1e-6
        self.assertEqual(sig3(ND), 5.00e16)
        sigma = ND * q * 1450
        self.assertEqual(sig3(sigma), 11.6)
        self.assertEqual(sig3(sigma / sigma_i), 2.48e6)

    def test_L4_3(self):
        rho = 10 * 100  # Ω·m -> Ω·cm
        p0 = 1 / (rho * q * 500)
        self.assertEqual(sig3(p0), 1.25e13)
        n0 = ni_si ** 2 / sig3(p0)
        self.assertEqual(sig3(n0), 1.80e7)
        self.assertLess(rel(n0 * 1350 / (sig3(p0) * 500), 4e-6), 0.03)
        self.assertEqual(sig3(1 / (rho * q * 480)), 1.30e13)

    def test_L4_5(self):
        V = 500 / 2.33
        self.assertEqual(sig3(V), 215)
        NB = 4.5e-5 / 10.8 * NA_av
        self.assertEqual(sig3(NB), 2.51e18)
        NA = sig3(NB) / sig3(V)
        self.assertEqual(sig3(NA), 1.17e16)
        rho = 1 / (sig3(NA) * q * 500)
        self.assertEqual(sig3(rho), 1.07)

    def test_L4_17(self):
        # Ge
        smin_ge = 2 * q * ni_ge * math.sqrt(3900 * 1900)
        si_ge = ni_ge * q * (3900 + 1900)
        self.assertEqual(sig3(smin_ge), 2.09e-2)
        self.assertEqual(sig3(si_ge), 2.23e-2)
        self.assertEqual(sig3(si_ge / smin_ge), 1.07)
        # Si
        smin_si = 2 * q * ni_si * math.sqrt(1350 * 500)
        si_si = ni_si * q * (1350 + 500)
        self.assertEqual(sig3(smin_si), 3.95e-6)
        self.assertEqual(sig3(si_si), 4.45e-6)
        self.assertEqual(sig3(si_si / smin_si), 1.13)
        self.assertEqual(sig3((1350 + 480) / (2 * math.sqrt(1350 * 480))), 1.14)


class IntrinsicAndTemperature(unittest.TestCase):
    def test_X28_1(self):
        ND, NA = 1e14, 7e13
        ni = 1 / (60 * q * (3800 + 1800))
        self.assertEqual(sig3(ni), 1.86e13)
        dN = ND - NA
        disc = math.sqrt(dN ** 2 + 4 * sig3(ni) ** 2)
        self.assertEqual(sig3(disc), 4.78e13)
        n0 = (dN + sig3(disc)) / 2
        self.assertEqual(sig3(n0), 3.89e13)
        p0 = sig3(ni) ** 2 / sig3(n0)
        self.assertEqual(sig3(p0), 8.89e12)
        sigma = q * (sig3(n0) * 3800 + sig3(p0) * 1800)
        self.assertEqual(sig3(sigma), 2.62e-2)
        E = 52.3e-3 / sig3(sigma)
        self.assertEqual(sig3(E), 2.00)
        # 误直接取 n0 = ND - NA 且忽略空穴
        sigma_bad = q * dN * 3800
        self.assertEqual(sig3(sigma_bad), 1.83e-2)
        self.assertEqual(sig3(52.3e-3 / sig3(sigma_bad)), 2.86)

    def test_X27_1(self):
        Eg = 1.12
        T1, T2 = 290, 325
        eg2k = Eg / (2 * k0)
        self.assertEqual(sig3(eg2k), 6.50e3)
        t_pow = (T2 / T1) ** -1.5
        self.assertEqual(sig3(t_pow), 0.843)
        arg = sig3(eg2k) * (1 / T2 - 1 / T1)
        self.assertEqual(sig3(arg), -2.41)
        efac = math.exp(arg)
        self.assertEqual(sig3(efac), 0.0895)
        ratio = t_pow * math.exp(eg2k * (1 / T2 - 1 / T1))
        self.assertEqual(sig3(ratio), 0.0755)
        self.assertEqual(sig3(500 * ratio), 37.7)
        # 漏掉 T^{3/2} 因子
        self.assertEqual(sig3(500 * sig3(efac)), 44.8)

    def test_L4_11(self):
        NA, S, E = 1e13, 1e-3, 1e3
        sigma300 = NA * q * 500
        self.assertEqual(sig3(sigma300), 8.01e-4)
        J300 = sig3(sigma300) * E
        self.assertEqual(sig3(J300), 0.801)
        self.assertEqual(sig3(J300 * S), 0.801e-3)
        # 400 K
        ni400 = ni_si * (400 / 300) ** 1.5 * math.exp(1.12 / (2 * k0) * (1 / 300 - 1 / 400))
        self.assertEqual(sig3(ni400), 5.19e12)
        p0 = NA / 2 + math.sqrt((NA / 2) ** 2 + sig3(ni400) ** 2)
        self.assertEqual(sig3(p0), 1.22e13)
        n0 = sig3(ni400) ** 2 / sig3(p0)
        self.assertEqual(sig3(n0), 2.21e12)
        mup400 = 500 * (4 / 3) ** -1.5
        mun400 = 1450 * (4 / 3) ** -1.5
        self.assertEqual(sig3(mup400), 325)
        self.assertEqual(sig3(mun400), 942)
        sigma400 = q * (sig3(p0) * sig3(mup400) + sig3(n0) * sig3(mun400))
        self.assertEqual(sig3(sigma400), 9.69e-4)
        J400 = sig3(sigma400) * E
        self.assertEqual(sig3(J400), 0.969)
        self.assertEqual(sig3(J400 * S), 0.969e-3)
        # 误取 p0 = NA 只换算迁移率
        self.assertEqual(sig3(NA * q * mup400), 5.20e-4)


class HallEffect(unittest.TestCase):
    def test_Z56_1(self):
        # 课件取 q = 1.6e-19 C
        q_kj = 1.6e-19
        sigma_cm = 3.0 / (500 * 0.6 * 0.1)
        self.assertEqual(sig3(sigma_cm), 0.100)
        sigma_m = sigma_cm * 100
        self.assertEqual(sig3(sigma_m), 10.0)
        RH = (5e-3 * 1e-3) / (10e-3 * 0.5)
        self.assertEqual(sig3(RH), 1.00e-3)
        p_m3 = 1 / (q_kj * RH)
        self.assertEqual(sig3(p_m3), 6.25e21)
        p_cm3 = p_m3 * 1e-6
        self.assertEqual(sig3(p_cm3), 6.25e15)
        mu_m2 = RH * sigma_m
        self.assertEqual(sig3(mu_m2), 1.00e-2)
        self.assertEqual(sig3(mu_m2 * 1e4), 100)
        self.assertAlmostEqual(p_cm3 * q_kj * 100, sigma_cm, places=6)

    def test_Z57_1_zero_crossing(self):
        b = 1350 / 480
        self.assertAlmostEqual(b ** 2, 7.9, delta=0.05)


if __name__ == '__main__':
    unittest.main()
