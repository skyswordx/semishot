"""第零章（ch00b-primer）里出现的数值核对。只用标准库。"""
import math
import unittest

q = 1.602e-19
h = 6.626e-34
m0 = 9.109e-31
kT = 0.0259  # eV, 300 K


class TestPrimer(unittest.TestCase):
    def test_well_ground_state(self):
        # 1 nm 无限深势阱基态 0.376 eV
        E1 = h ** 2 / (8 * m0 * (1e-9) ** 2) / q
        self.assertAlmostEqual(E1, 0.376, places=3)

    def test_boltzmann_table(self):
        for dE, ratio, factor in [(0.0259, 1, 0.37), (0.044, 1.70, 0.18), (0.0596, 2.30, 0.10)]:
            self.assertAlmostEqual(dE / kT, ratio, places=2)
            self.assertAlmostEqual(math.exp(-dE / kT), factor, places=2)
        self.assertAlmostEqual(0.56 / kT, 21.6, places=1)
        self.assertAlmostEqual(math.exp(-0.56 / kT) / 1e-10, 4.1, delta=0.1)
        self.assertAlmostEqual(1.12 / kT, 43.2, places=1)
        self.assertAlmostEqual(math.exp(-1.12 / kT) / 1e-19, 1.7, delta=0.1)
        self.assertAlmostEqual(kT * math.log(10), 0.0596, places=4)

    def test_fermi_vs_boltzmann_at_3kT(self):
        self.assertAlmostEqual(1 / (1 + math.exp(3)), 0.047, places=3)
        self.assertAlmostEqual(math.exp(-3), 0.050, places=3)

    def test_si_atom_density(self):
        n = 8 / (5.43e-8) ** 3
        self.assertAlmostEqual(n / 1e22, 5.0, delta=0.05)
        self.assertAlmostEqual(n / 1e16 / 1e6, 5.0, delta=0.05)  # 每 500 万个原子一个杂质

    def test_hydrogenic(self):
        # 课件取 m*=0.26 m0，εr=12
        self.assertAlmostEqual(13.6 * 0.26 / 12 ** 2, 0.025, delta=0.001)
        self.assertAlmostEqual(0.53 / 0.26 * 12, 24.5, delta=0.05)

    def test_n_type_si_1e16(self):
        Nc, ni, n0 = 2.8e19, 1.5e10, 1e16
        self.assertAlmostEqual(ni ** 2 / n0, 2.25e4)
        self.assertAlmostEqual(kT * math.log(Nc / n0), 0.206, places=3)
        self.assertAlmostEqual(kT * math.log(n0 / ni), 0.347, places=3)
        self.assertAlmostEqual(0.56 - kT * math.log(n0 / ni), 0.213, places=3)
        # 按 Nc、Nv、Eg 算出的 ni 约 7e9，与测量值 1.5e10 不一致
        self.assertAlmostEqual(math.sqrt(2.8e19 * 1.1e19) * math.exp(-1.12 / 2 / kT) / 1e9, 7.1, delta=0.1)

    def test_photoconductivity_demo(self):
        g, tau, ND, mun, mup = 1e20, 1e-6, 1e16, 1350, 480
        dp = g * tau
        self.assertAlmostEqual(dp, 1e14)
        s0 = ND * q * mun
        ds = dp * q * (mun + mup)
        self.assertAlmostEqual(s0, 2.16, places=2)
        self.assertAlmostEqual(ds, 2.93e-2, places=4)
        self.assertAlmostEqual(ds / s0, 0.014, places=3)

    def test_diffusion_length(self):
        self.assertAlmostEqual(math.sqrt(12 * 1e-6) * 1e4, 35, delta=0.5)  # μm

    def test_small_injection_example(self):
        # 课件 [5-1 p9]：n0=1.5e15，Δn=1e10
        self.assertAlmostEqual((1.5e15 + 1e10) / 1e15, 1.50001, places=7)
        self.assertAlmostEqual(1e10 / 1.5e15 * 1e6, 6.7, delta=0.05)  # 约百万分之七

    def test_freeze_out_30K(self):
        # 硅 ND=1e15、ΔED=0.044 eV，30 K 时 n0 约 4e12（完整电中性条件，gD=2）
        T = 30
        kt = kT * T / 300
        Nc = 2.8e19 * (T / 300) ** 1.5
        N1 = Nc / 2 * math.exp(-0.044 / kt)
        n = (-N1 + math.sqrt(N1 ** 2 + 4 * N1 * 1e15)) / 2
        self.assertAlmostEqual(n / 1e12, 4.3, delta=0.3)


if __name__ == '__main__':
    unittest.main()
