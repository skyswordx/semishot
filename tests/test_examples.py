"""原综合例题（现已并入各章末本章习题精解的补充例题与题目框）的数值核对：python3 -m unittest tests.test_examples -v
常数取课件例题里用的值：h=6.625e-34 J·s，ħ=1.054e-34 J·s，m0=9.11e-31 kg，q=1.6e-19 C，300 K 时 k0T=0.0259 eV。"""
import unittest
from math import sqrt, pi, sin, cos, exp, log, e

h, hb, m0, q, kT = 6.625e-34, 1.054e-34, 9.11e-31, 1.6e-19, 0.0259
Nc, Nv, ni = 2.8e19, 1.04e19, 1.5e10  # Si，300 K，课件 3-2 的取值


def bisect(f, lo, hi, n=200):
    for _ in range(n):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def close(tc, got, want, rel=0.01):
    tc.assertAlmostEqual(got / want, 1, delta=rel, msg=f'{got} vs {want}')


class Crystal(unittest.TestCase):
    def test_volume_density(self):
        close(self, 8 / 5.43e-8 ** 3, 5.00e22)
        close(self, 8 / 5.66e-8 ** 3, 4.41e22)

    def test_surface_density(self):
        a = 5.43e-8
        close(self, 2 / a ** 2, 6.78e14)
        close(self, 2 * sqrt(2) / a ** 2, 9.59e14)
        close(self, 4 / (sqrt(3) * a ** 2), 7.83e14)

    def test_line_density(self):
        a = 5.43e-8
        close(self, 1 / a, 1.84e7)
        close(self, sqrt(2) / a, 2.60e7)
        close(self, 2 / (sqrt(3) * a), 2.13e7)

    def test_bcc110(self):
        a = 5e-8
        close(self, 2 / (sqrt(2) * a ** 2), 5.66e14)


class Band(unittest.TestCase):
    def test_spacing(self):
        close(self, m0 * 1e5 * 0.01 / q, 5.69e-9)

    def test_well(self):
        close(self, h ** 2 / (8 * m0 * 1e-18) / q, 0.376)
        E1 = h ** 2 / (8 * m0 * 1e-18) / q
        self.assertEqual(round(9 * E1, 2), 3.39)  # E3=9E1，用没四舍五入的 E1
        self.assertAlmostEqual(round(1.8e15 / 2.7e4 / 1e10, 1), 6.7)  # 相差约 11 个数量级

    def test_kp(self):
        f = lambda x: 8 * sin(x) / x + cos(x) + 1
        x2 = bisect(f, pi + 1e-9, 2 * pi - 1e-9)
        close(self, x2, 5.141, 1e-3)
        a = 4.5e-10
        E = lambda x: (x * hb) ** 2 / (2 * m0 * a ** 2)
        close(self, E(pi), 2.972e-19)
        close(self, E(x2), 7.958e-19)
        close(self, (E(x2) - E(pi)) / q, 3.12)
        x0 = bisect(lambda x: 8 * sin(x) / x + cos(x) - 1, 1e-6, pi)  # 第一允带底，ka=0
        close(self, x0, 2.529, 1e-3)
        close(self, E(x0) / q, 1.20)


class Mass(unittest.TestCase):
    def test_1d_crystal(self):
        a = 0.25e-9
        k1 = pi / a
        Ec = lambda k: hb ** 2 * k ** 2 / (3 * m0) + hb ** 2 * (k - k1) ** 2 / m0
        Ev = lambda k: hb ** 2 * k1 ** 2 / (6 * m0) - 3 * hb ** 2 * k ** 2 / m0
        kmin = 0.75 * k1
        self.assertLess(Ec(kmin), Ec(kmin * 1.01))
        self.assertLess(Ec(kmin), Ec(kmin * 0.99))
        close(self, (Ec(kmin) - Ev(0)) / q, 1.00)
        close(self, hb * kmin, 9.93e-25)

    def test_cyclotron(self):
        ml, mt = 0.98, 0.19

        def mc(c2):
            return 1 / sqrt((mt * (1 - c2) + ml * c2) / (mt ** 2 * ml))
        close(self, mc(1 / 3), 0.279)
        close(self, mc(1 / 2), 0.246)
        close(self, mc(0), 0.432)
        close(self, mc(1), 0.190)
        w = q * 0.1 / (mc(1 / 3) * m0)
        close(self, w / (2 * pi) / 1e9, 10.0)

    def test_varshni(self):
        close(self, 1.170 - 4.73e-4 * 300 ** 2 / (300 + 636), 1.125, 1e-3)
        close(self, 0.7437 - 4.774e-4 * 300 ** 2 / (300 + 235), 0.663, 1e-3)


class Impurity(unittest.TestCase):
    def test_hydrogenic(self):
        close(self, 13.6 * 0.26 / 11.7 ** 2, 0.0258)
        close(self, 13.6 * 0.12 / 16 ** 2, 0.0064)
        close(self, 0.53 * 11.7 / 0.26, 23.8)

    def test_compensation(self):
        n0 = 3e16 - 1e16
        close(self, ni ** 2 / n0, 1.13e4)
        close(self, kT * log(Nc / n0), 0.188)
        close(self, kT * log(n0 / ni), 0.365)


class Stat(unittest.TestCase):
    def test_states_ec_kt(self):
        m = 1.08 * m0
        E = kT * q
        N = 8 * pi / 3 * (2 * m * E / h ** 2) ** 1.5 * 1e-6
        close(self, N, 2.12e19)
        close(self, N / (2 * (2 * pi * m * E / h ** 2) ** 1.5 * 1e-6), 0.752)

    def test_states_0_1eV(self):
        close(self, 4 * pi * (2 * m0) ** 1.5 / h ** 3 * 2 / 3 * q ** 1.5 * 1e-6, 4.5e21)

    def test_fermi(self):
        close(self, 1 / (1 + e), 0.269)
        close(self, 1 / (1 + exp(5)), 0.00669)

    def test_ei_shift(self):
        close(self, 0.75 * kT * log(0.56 / 1.08), -0.0128)

    def test_gaas_ni(self):
        close(self, sqrt(4.7e17 * 7e18 * exp(-1.42 / kT)), 2.26e6)
        close(self, sqrt(4.7e17 * 7e18 * 1.5 ** 3 * exp(-1.42 / (1.5 * kT))), 3.85e10)

    def test_n0p0_given_ef(self):
        close(self, Nc * exp(-0.25 / kT), 1.8e15)
        close(self, Nv * exp(-0.87 / kT), 2.7e4, 0.02)

    def test_strong_ionization(self):
        d = kT * log(Nc / 1e16)
        close(self, d, 0.206)
        close(self, 1 / (1 + 0.5 * exp((d - 0.044) / kT)), 0.0039, 0.02)

    def test_incomplete_ionization(self):
        ND = 1e18
        d = kT * log(Nc / ND)
        close(self, 1 / (1 + 0.5 * exp((d - 0.044) / kT)), 0.281)
        X = exp(0.044 / kT) / Nc
        n = (-1 + sqrt(1 + 8 * ND * X)) / (4 * X)
        close(self, n, 7.69e17)
        close(self, kT * log(Nc / n), 0.0931)

    def test_freeze_out(self):
        T, ND = 50, 1e16
        kt, Nc50 = kT * T / 300, Nc * (T / 300) ** 1.5
        close(self, Nc50, 1.91e18)
        n = sqrt(ND * Nc50 / 2) * exp(-0.044 / (2 * kt))
        close(self, n, 5.97e14)
        X = exp(0.044 / kt) / Nc50
        close(self, (-1 + sqrt(1 + 8 * ND * X)) / (4 * X), 5.80e14)
        close(self, 0.044 / 2 - kt / 2 * log(ND / (2 * Nc50)), 0.0348)

    def test_intrinsic_temperature(self):
        f = lambda T: sqrt(Nc * Nv) * (T / 300) ** 1.5 * exp(-1.12 / (2 * kT * T / 300)) - 1e15
        T = bisect(f, 300, 1500)
        close(self, T, 601, 0.01)

    def test_degeneracy_threshold(self):
        for dE, m, want in ((0.044, 1.08, 3.0e20), (0.012, 0.56, 1.6e19)):
            kts = 2 * dE / 3
            Ncs = 2.5e19 * m ** 1.5 * (kts / 0.0259) ** 1.5
            close(self, 2 * Ncs * exp(1.5), want, 0.02)


class NonEq(unittest.TestCase):
    def test_photoconductivity(self):
        s0 = 1.5e15 * q * 1350
        ds = 1e14 * q * (1350 + 480)
        close(self, s0, 0.324)
        close(self, ds, 0.0293)
        close(self, ds / s0, 0.0904)

    def test_quasi_fermi(self):
        close(self, kT * log(1e15 / 1e10), 0.2982, 1e-3)
        close(self, kT * log((1e15 + 1e13) / 1e10), 0.2984, 1e-3)
        close(self, kT * log((1e5 + 1e13) / 1e10), 0.1789, 1e-3)

    def test_decay(self):
        close(self, 10e-6 * log(100), 46.1e-6)

    def test_steady_generation(self):
        close(self, 1e17 * 1e-6, 1e11)
        close(self, 1e11 * (1 - exp(-1)), 6.32e10)

    def test_direct(self):
        close(self, 1 / (6.5e-14 * 2 * 2.4e13), 0.32)
        close(self, 1 / (1e-11 * 2 * 1.5e10), 3.33)
        close(self, 1 / (1e-11 * 1e16), 1e-5)

    def test_gold(self):
        close(self, 1 / (5e15 * 1.15e-7), 1.74e-9)
        close(self, 1 / (5e15 * 6.3e-8), 3.17e-9)

    def test_diffusion(self):
        Dp = 480 * kT
        Lp = sqrt(Dp * 1e-6)
        close(self, Dp, 12.4)
        close(self, Lp, 3.53e-3)
        close(self, q * Dp * 1e13 / Lp, 5.64e-3)

    def test_probe(self):
        Dp, Lp, r0 = 480 * kT, sqrt(480 * kT * 1e-6), 1e-4
        close(self, Dp * (1 / r0 + 1 / Lp) / (Dp / Lp), 36.3)

    def test_pulse(self):
        Dp, t = 480 * kT, 10e-6
        close(self, 480 * 10 * t, 0.048)
        close(self, sqrt(2 * Dp * t), 0.0158)

    def test_builtin_field(self):
        close(self, kT / 1e-4, 259)


if __name__ == '__main__':
    unittest.main()
