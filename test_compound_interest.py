import math
import unittest
from compound_interest import calculate


def reference(p, r, c, n, t):
    balance = p
    for _ in range(round(n*t)):
        balance = balance * (1 + r/100/n) + c
    return balance, balance - p - c*round(n*t)


class CalculatorTests(unittest.TestCase):
    def test_balances(self):
        cases = [(1000,5,0,1,2), (1000,5,100,1,2), (1000,5,100,12,2),
                 (1000,0,100,12,2), (1000,0,0,1,2), (0,5,100,12,1),
                 (1000,5,100,12,0), (1000,5.5,50.25,12,0.5), (0,5,0,1,10),
                 (1000,1e-8,100,12,2)]
        for args in cases:
            with self.subTest(args=args):
                actual = calculate(*args)
                expected = reference(*args)
                for a,b in zip(actual,expected):
                    self.assertTrue(math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-8))
    def test_invalid(self):
        cases = [(1000,5,100,4,2), (1000,5,100,0,2), (-1,5,100,1,2),
                 (1000,-5,100,1,2), (1000,5,-100,1,2), (1000,5,100,1,-2),
                 (1000,5,100,1,0.5), (1000,5,100,1.5,2), (float('nan'),5,100,1,2),
                 (1000,float('inf'),100,1,2)]
        for args in cases:
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    calculate(*args)


if __name__ == '__main__':
    unittest.main()
