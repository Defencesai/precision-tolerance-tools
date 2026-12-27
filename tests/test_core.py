import unittest

from tolerance_tools import Dimension, conformance, simulate, statistical, worst_case

STACK = [Dimension("slot", 30.3, 0.1)] + [Dimension(n, 10, 0.1, -1) for n in "ABC"]


class ToleranceTests(unittest.TestCase):
    def test_worst_case(self):
        low, high = worst_case(STACK)
        self.assertAlmostEqual(low, -0.1)
        self.assertAlmostEqual(high, 0.7)

    def test_statistical(self):
        low, high = statistical(STACK)  # sqrt(4 * 0.1^2) = 0.2
        self.assertAlmostEqual(low, 0.1)
        self.assertAlmostEqual(high, 0.5)

    def test_normal_parts_match_three_sigma(self):
        share = simulate(STACK, *statistical(STACK), shape="normal", runs=90000)
        self.assertAlmostEqual(share, 0.0027, delta=0.0009)

    def test_uniform_parts_fail_more_often(self):
        limits = statistical(STACK)
        self.assertGreater(simulate(STACK, *limits, shape="uniform"),
                           5 * simulate(STACK, *limits, shape="normal"))

    def test_uniform_parts_never_leave_the_worst_case(self):
        low, high = worst_case(STACK)
        self.assertEqual(simulate(STACK, low - 1e-9, high + 1e-9), 0)

    def test_conformance(self):
        self.assertEqual(conformance(10.0, 9.9, 10.1, 0.01), "conforms")
        self.assertEqual(conformance(10.095, 9.9, 10.1, 0.01), "cannot tell")
        self.assertEqual(conformance(10.105, 9.9, 10.1, 0.01), "cannot tell")
        self.assertEqual(conformance(10.2, 9.9, 10.1, 0.01), "does not conform")
        self.assertEqual(conformance(10.0, 9.9, 10.1, 0.5), "cannot tell")

    def test_bad_input_is_refused(self):
        for bad in (lambda: Dimension("x", 1, -1), lambda: Dimension("x", float("nan"), 1),
                    lambda: Dimension("x", 1, 1, 2), lambda: worst_case([]),
                    lambda: conformance(1, 2, 1, 0), lambda: simulate(STACK, 0, 1, "guess")):
            with self.assertRaises(ValueError):
                bad()


if __name__ == "__main__":
    unittest.main()
