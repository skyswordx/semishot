"""第 3 章（ch03-mass）里的数值核对：python3 -m unittest tests.test_mass -v"""
import math
import unittest

q = 1.602176634e-19      # C
hbar = 1.054571817e-34   # J s
m0 = 9.1093837015e-31    # kg

# 硅、锗导带椭球（刘恩科教材值，单位 m0）
SI_ML, SI_MT = 0.98, 0.19
GE_ML, GE_MT = 1.64, 0.0819


def cyclotron_mass(ml, mt, cos2):
    """椭球旋转轴沿 z（m_x=m_y=mt, m_z=ml），磁场与长轴夹角 θ，cos2 = cos²θ。返回 m*/m0。"""
    inv = math.sqrt((mt * (1 - cos2) + ml * cos2) / (mt * mt * ml))
    return 1 / inv


def general_mass(mx, my, mz, a, b, c):
    """课件 1-4 p13 的一般式：1/m* = sqrt((mx a² + my b² + mz c²)/(mx my mz))。"""
    return 1 / math.sqrt((mx * a * a + my * b * b + mz * c * c) / (mx * my * mz))


def si_peaks(direction):
    """磁场方向 (l,m,n)，硅 6 个能谷沿 ±x、±y、±z，cos²θ 依次为 l²、m²、n²。返回不同有效质量的集合。"""
    l, m, n = direction
    norm = l * l + m * m + n * n
    return sorted({round(cyclotron_mass(SI_ML, SI_MT, c * c / norm), 4) for c in (l, m, n)})


class TestMass(unittest.TestCase):
    def test_general_formula_matches_ellipsoid(self):
        # 能谷沿 z，磁场方向余弦 (α,β,γ)=(sinθ,0,cosθ)
        th = 0.7
        self.assertAlmostEqual(general_mass(SI_MT, SI_MT, SI_ML, math.sin(th), 0, math.cos(th)),
                               cyclotron_mass(SI_ML, SI_MT, math.cos(th) ** 2), 12)

    def test_si_peaks(self):
        self.assertEqual(si_peaks((1, 1, 1)), [0.2794])            # 1 个峰
        self.assertEqual(si_peaks((1, 1, 0)), [0.2459, 0.4315])    # 2 个峰
        self.assertEqual(si_peaks((1, 0, 0)), [0.19, 0.4315])      # 2 个峰
        self.assertEqual(len(si_peaks((1, 2, 3))), 3)              # 任意方向 3 个峰

    def test_limits(self):
        self.assertAlmostEqual(cyclotron_mass(SI_ML, SI_MT, 1), SI_MT, 12)            # B 沿长轴：m_t
        self.assertAlmostEqual(cyclotron_mass(SI_ML, SI_MT, 0), math.sqrt(SI_ML * SI_MT), 12)  # B 垂直长轴

    def test_ge_peak_count(self):
        valleys = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]

        def count(b):
            nb = math.sqrt(sum(x * x for x in b))
            return len({round((sum(x * y for x, y in zip(v, b)) / (math.sqrt(3) * nb)) ** 2, 6) for v in valleys})
        self.assertEqual(count((1, 1, 1)), 2)
        self.assertEqual(count((1, 0, 0)), 1)
        self.assertEqual(count((1, 1, 0)), 2)
        self.assertEqual(count((1, 2, 3)), 4)

    def test_dos_mass(self):
        # 状态密度有效质量：m_dn = s^{2/3} (ml mt²)^{1/3}，m_dp = (mh^{3/2}+ml^{3/2})^{2/3}
        self.assertAlmostEqual(6 ** (2 / 3) * (SI_ML * SI_MT ** 2) ** (1 / 3), 1.08, 2)
        self.assertAlmostEqual(4 ** (2 / 3) * (GE_ML * GE_MT ** 2) ** (1 / 3), 0.56, 2)
        self.assertAlmostEqual((0.53 ** 1.5 + 0.16 ** 1.5) ** (2 / 3), 0.59, 2)
        self.assertAlmostEqual((0.36 ** 1.5 + 0.044 ** 1.5) ** (2 / 3), 0.37, 2)
        # 电导有效质量 m_c = 3/(1/ml + 2/mt)
        self.assertAlmostEqual(3 / (1 / SI_ML + 2 / SI_MT), 0.26, 2)
        self.assertAlmostEqual(3 / (1 / GE_ML + 2 / GE_MT), 0.12, 2)

    def test_cyclotron_frequency(self):
        w = q * 0.1 / (0.19 * m0)
        self.assertAlmostEqual(w / 1e10, 9.26, 2)
        self.assertAlmostEqual(w / (2 * math.pi) / 1e10, 1.47, 2)
        # 要看到共振需 ω_c τ > 1
        self.assertAlmostEqual(1 / w / 1e-11, 1.08, 2)

    def test_band_example(self):
        # 刘恩科习题 1-1：Ec = ħ²k²/3m0 + ħ²(k-k1)²/m0，Ev = ħ²k1²/6m0 - 3ħ²k²/m0，k1 = π/a，a = 0.314 nm
        k1 = math.pi / 0.314e-9
        unit = hbar ** 2 * k1 ** 2 / m0 / q      # eV
        self.assertAlmostEqual(unit, 7.63, 2)
        ec = lambda k: hbar ** 2 * k ** 2 / (3 * m0) + hbar ** 2 * (k - k1) ** 2 / m0
        ev = lambda k: hbar ** 2 * k1 ** 2 / (6 * m0) - 3 * hbar ** 2 * k ** 2 / m0
        kmin = 0.75 * k1
        self.assertLess(ec(kmin), ec(kmin * 1.001))
        self.assertLess(ec(kmin), ec(kmin * 0.999))
        eg = (ec(kmin) - ev(0)) / q
        self.assertAlmostEqual(eg, unit / 12, 10)
        self.assertAlmostEqual(eg, 0.636, 3)
        self.assertAlmostEqual(hbar * kmin * 1e25, 7.91, 2)

    def test_varshni(self):
        eg = lambda e0, a, b, t: e0 - a * t * t / (t + b)
        self.assertAlmostEqual(eg(1.170, 4.73e-4, 636, 300), 1.1245, 4)
        self.assertAlmostEqual(eg(0.7437, 4.774e-4, 235, 300), 0.6634, 4)

    def test_intrinsic_conductivity(self):
        s = 1.5e10 * 1.602e-19 * (1350 + 480)
        self.assertAlmostEqual(s * 1e6, 4.40, 2)
        self.assertAlmostEqual(1 / s / 1e5, 2.27, 2)


if __name__ == '__main__':
    unittest.main()
