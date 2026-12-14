import unittest
from birthday_analysis import (
    analyse_results,
    compare_probabilities
)


class TestBirthdayAnalysis(unittest.TestCase):

    def test_normal_results(self):
        results = [1] * 260 + [0] * 240
        analysis = analyse_results(results)

        self.assertEqual(analysis["total_trials"], 500)
        self.assertEqual(analysis["shared_count"], 260)
        self.assertEqual(analysis["no_shared_count"], 240)
        self.assertAlmostEqual(
            analysis["estimated_probability"], 0.52
        )

    def test_all_shared(self):
        analysis = analyse_results([1] * 500)
        self.assertEqual(
            analysis["estimated_probability"], 1.0
        )

    def test_no_shared(self):
        analysis = analyse_results([0] * 500)
        self.assertEqual(
            analysis["estimated_probability"], 0.0
        )

    def test_empty_results(self):
        with self.assertRaises(ValueError):
            analyse_results([])

    def test_invalid_results(self):
        with self.assertRaises(ValueError):
            analyse_results([1, 0, 2])

    def test_probability_comparison(self):
        comparison = compare_probabilities(0.52)

        self.assertAlmostEqual(
            comparison["exact_probability"],
            0.5072972343239857
        )

        self.assertAlmostEqual(
            comparison["absolute_error"],
            0.01270276567601436
        )

        self.assertAlmostEqual(
            comparison["percentage_error"],
            2.504008462206938
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)