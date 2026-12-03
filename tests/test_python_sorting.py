"""Unit tests for the Python sorting implementations."""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "sorting", "python"))

from bubble_sort import bubble_sort  # noqa: E402
from heap_sort import heap_sort  # noqa: E402
from insertion_sort import insertion_sort  # noqa: E402
from merge_sort import merge_sort  # noqa: E402
from quicksort import quicksort  # noqa: E402
from radix_sort import radix_sort  # noqa: E402
from selection_sort import selection_sort  # noqa: E402

GENERAL_ALGORITHMS = (
    bubble_sort,
    heap_sort,
    insertion_sort,
    merge_sort,
    quicksort,
    selection_sort,
)


class PythonSortingTest(unittest.TestCase):
    def test_sorts_integers_ascending_and_descending(self):
        sample = [64, 34, 25, 12, 22, 11, 90]
        expected = sorted(sample)
        expected_desc = sorted(sample, reverse=True)
        for algorithm in GENERAL_ALGORITHMS + (radix_sort,):
            with self.subTest(algorithm=algorithm.__name__):
                self.assertEqual(algorithm(sample), expected)
                self.assertEqual(algorithm(sample, reverse=True), expected_desc)
                self.assertEqual(sample, [64, 34, 25, 12, 22, 11, 90])

    def test_handles_empty_single_and_already_sorted(self):
        cases = (
            [],
            [7],
            [1, 2, 3, 4],
            [4, 4, 1, 4, 1],
        )
        for algorithm in GENERAL_ALGORITHMS:
            for sample in cases:
                with self.subTest(algorithm=algorithm.__name__, sample=sample):
                    self.assertEqual(algorithm(sample), sorted(sample))
                    self.assertEqual(
                        algorithm(sample, reverse=True),
                        sorted(sample, reverse=True),
                    )

    def test_sorts_strings(self):
        sample = ["banana", "apple", "orange", "pineapple", "grape"]
        for algorithm in GENERAL_ALGORITHMS:
            with self.subTest(algorithm=algorithm.__name__):
                self.assertEqual(algorithm(sample), sorted(sample))
                self.assertEqual(
                    algorithm(sample, reverse=True),
                    sorted(sample, reverse=True),
                )

    def test_radix_sort_rejects_empty_input(self):
        with self.assertRaises(ValueError):
            radix_sort([])


if __name__ == "__main__":
    unittest.main()
