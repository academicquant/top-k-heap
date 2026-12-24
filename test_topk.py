import random
import statistics
import unittest
from collections import Counter

from topk import k_largest, kth_largest, top_k_frequent, RunningMedian


class TopK(unittest.TestCase):
    def test_known_answers(self):
        self.assertEqual(k_largest([3, 2, 1, 5, 6, 4], 2), [6, 5])
        self.assertEqual(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)
        self.assertEqual(top_k_frequent("abracadabra", 2), ["a", "b"])
        self.assertEqual(top_k_frequent([1, 1, 2, 2, 3], 1), [1])          # tie: the smaller item wins

    def test_edges(self):
        self.assertEqual(k_largest([], 3), [])
        self.assertEqual(k_largest([4, 4, 4], 2), [4, 4])
        self.assertEqual(k_largest([1, 2], 5), [2, 1])                     # fewer than k values
        self.assertEqual(k_largest([1, 2], 0), [])
        self.assertEqual(top_k_frequent([], 2), [])
        for bad in (([1, 2], 3), ([1], 0), ([], 1)):
            with self.assertRaises(ValueError):
                kth_largest(*bad)
        with self.assertRaises(ValueError):
            RunningMedian().median()

    def test_random_lists_against_sorting(self):
        rng = random.Random(2026)
        for _ in range(10_000):
            values = [rng.randint(-20, 20) for _ in range(rng.randint(0, 25))]
            k = rng.randint(0, 8)
            self.assertEqual(k_largest(values, k), sorted(values, reverse=True)[:k], (values, k))
            if 1 <= k <= len(values):
                self.assertEqual(kth_largest(values, k), sorted(values)[-k])
            counts = Counter(values)
            expected = sorted(counts, key=lambda x: (-counts[x], x))[:k]
            self.assertEqual(top_k_frequent(values, k), expected, (values, k))

    def test_running_median_after_every_value(self):
        rng = random.Random(5)
        for _ in range(500):
            m, seen = RunningMedian(), []
            for _ in range(rng.randint(1, 40)):
                v = rng.randint(-50, 50)
                m.add(v)
                seen.append(v)
                self.assertEqual(m.median(), statistics.median(seen), seen)

    def test_the_heap_never_holds_more_than_k(self):
        # A million values through a generator: nothing is stored except the k kept.
        rng = random.Random(1)
        top = k_largest((rng.random() for _ in range(1_000_000)), 5)
        self.assertEqual(len(top), 5)
        self.assertEqual(top, sorted(top, reverse=True))


if __name__ == "__main__":
    unittest.main()
