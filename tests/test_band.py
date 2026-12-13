"""第 2 章（ch02-band）里的数值核对：python3 -m unittest tests.test_band -v"""
import math
import unittest

HBAR = 1.054e-34   # 课件取值，J s
M0 = 9.11e-31      # kg
Q = 1.602e-19
H = 6.626e-34


def close(x, y, rel=0.005):
    return abs(x - y) <= rel * abs(y)


def kp(x, P):
    """克龙尼克-潘纳模型右边：P' sin(x)/x + cos(x)，x = αa。"""
    return P * math.sin(x) / x + math.cos(x)


def bisect(f, lo, hi, n=200):
    flo = f(lo)
    for _ in range(n):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return (lo + hi) / 2


class Band(unittest.TestCase):
    def test_level_spacing(self):
        # 课件 1-2 p10：1e20 个能级排在 1 eV 里，间距 1e-20 eV；
        # 速度 1e7 cm/s 增加 1 cm/s，动能增加 m v dv
        self.assertEqual(1 / 1e20, 1e-20)
        dE = M0 * 1e5 * 0.01
        self.assertTrue(close(dE, 9.11e-28))
        self.assertTrue(close(dE / Q, 5.7e-9, 0.01))

    def test_kp_gap(self):
        # 课件 1-2 p63：P' = 8，a = 4.5 Å，求 ka = π 处的禁带宽度
        P, a = 8, 4.5e-10
        self.assertTrue(abs(kp(math.pi, P) + 1) < 1e-12)       # αa = π 恰好满足
        x2 = bisect(lambda x: kp(x, P) + 1, math.pi + 1e-6, 2 * math.pi - 1e-6)
        self.assertTrue(close(x2, 5.141, 1e-4))
        E = lambda x: x * x * HBAR**2 / (2 * M0 * a * a)
        self.assertTrue(close(E(math.pi), 2.972e-19, 1e-3))
        self.assertTrue(close(E(x2), 7.958e-19, 1e-3))
        self.assertTrue(close((E(x2) - E(math.pi)) / 1.6e-19, 3.12, 2e-3))
        # 第一允带底（ka = 0，右边 = +1）
        x0 = bisect(lambda x: kp(x, P) - 1, 0.5, math.pi)
        self.assertTrue(close(x0, 2.529, 1e-3))
        self.assertTrue(close(E(x0) / Q, 1.20, 0.01))
        self.assertTrue(close(E(math.pi) / Q, 1.855, 0.005))
        self.assertTrue(close(E(2 * math.pi) / Q, 7.42, 0.005))

    def test_kp_limits(self):
        # P' 的两个极限那张配图：各行允带左端（右端都是 nπ）
        fig = {2: [1.721, 4.058, 6.851, 9.826],
               8: [2.529, 5.141, 7.870, 10.708],
               50: [3.021, 6.043, 9.066, 12.092]}
        width = {}
        for P, ends in fig.items():
            for n, x_fig in enumerate(ends, 1):
                t = (-1) ** (n - 1)          # 奇数带底 f = +1，偶数带底 f = -1
                lo = (n - 1) * math.pi + 1e-9 if n > 1 else 1e-6
                x = bisect(lambda x: kp(x, P) - t, lo, n * math.pi - 1e-9)
                self.assertTrue(abs(x - x_fig) < 6e-4, (P, n, x))
                self.assertTrue(abs(kp(n * math.pi, P) - (-1) ** n) < 1e-12)
                # 带内 |f| <= 1，紧挨 nπ 右侧 |f| > 1（禁带）
                self.assertTrue(abs(kp((x + n * math.pi) / 2, P)) <= 1)
                self.assertTrue(abs(kp(n * math.pi + 1e-3, P)) > 1)
            width[P] = [n * math.pi - x for n, x in enumerate(ends, 1)]
        # P' 越大，每条允带越窄
        for n in range(4):
            self.assertTrue(width[2][n] > width[8][n] > width[50][n])
        # P' = 0：f = cos(αa)，处处 |f| <= 1
        self.assertTrue(all(abs(kp(0.01 * i + 0.01, 0)) <= 1 for i in range(1256)))
        # P' = 50 右边那张 E-k 图里两条带的能量范围（单位 ħ²/2m0a²）
        self.assertTrue(abs(fig[50][0] ** 2 - 9.13) < 0.01)
        self.assertTrue(abs(fig[50][1] ** 2 - 36.51) < 0.01)

    def test_well(self):
        # 补充例：1 nm 无限深势阱，E_n = n² h² / (8 m a²)
        a = 1e-9
        E1 = H**2 / (8 * M0 * a * a) / Q
        self.assertTrue(close(E1, 0.376, 0.005))
        self.assertTrue(close(4 * E1, 1.504, 0.005))

    def test_states(self):
        # 硅：N 个原子，3s3p 共 8N 个状态，价带 4N 个状态装 4N 个价电子
        N = 1
        self.assertEqual(2 * N + 6 * N, 8 * N)
        self.assertEqual((8 * N) // 2, 4 * N)


if __name__ == '__main__':
    unittest.main()
