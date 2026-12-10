"""第 1 章（ch01-crystal）里的数值核对：python3 -m unittest tests.test_crystal -v"""
import math
import unittest

A_SI, A_GE = 5.43e-8, 5.66e-8  # cm


def close(x, y, rel=0.01):
    return abs(x - y) <= rel * abs(y)


class Crystal(unittest.TestCase):
    def test_bcc110(self):
        # 课件 1-1 p12：体心立方 a = 5 Å，(110) 面上 4×1/4 + 1 = 2 个原子，面积 √2 a²
        a = 5e-8
        self.assertTrue(close(2 / (math.sqrt(2) * a * a), 5.66e14))

    def test_volume_density(self):
        # 练习题 1：金刚石结构每晶胞 8 个原子；课件写 5.25e22 是笔误
        self.assertTrue(close(8 / A_SI**3, 5.00e22))
        self.assertTrue(close(8 / A_GE**3, 4.41e22))
        self.assertTrue(close(8 / A_SI**3 * 28.09 / 6.022e23, 2.33))

    def test_plane_density(self):
        # 练习题 2：(100) 2 个/a²；(110) 4 个/(√2 a²)；(111) 2 个/(√3 a²/2)
        self.assertTrue(close(2 / A_SI**2, 6.78e14))
        self.assertTrue(close(4 / (math.sqrt(2) * A_SI**2), 9.59e14))
        self.assertTrue(close(2 / (math.sqrt(3) / 2 * A_SI**2), 7.83e14))

    def test_line_density(self):
        # 练习题 3：<100> 1/a；<110> 2/(√2 a)；<111> 2/(√3 a)
        self.assertTrue(close(1 / A_SI, 1.84e7))
        self.assertTrue(close(2 / (math.sqrt(2) * A_SI), 2.60e7))
        self.assertTrue(close(2 / (math.sqrt(3) * A_SI), 2.13e7))


if __name__ == '__main__':
    unittest.main()
