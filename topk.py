"""Top k with a heap of size k: the largest values, the most frequent items, and a running median.

Keeping a min-heap of only k values means the smallest of the current top k is always on top,
so each new value costs one comparison and at most one O(log k) replacement.
"""
import heapq
from collections import Counter


def k_largest(values, k):
    """The k largest values, largest first, in O(n log k) time and O(k) space."""
    if k <= 0:
        return []
    heap = []
    for v in values:
        if len(heap) < k:
            heapq.heappush(heap, v)
        elif v > heap[0]:                      # beats the smallest of the current top k
            heapq.heapreplace(heap, v)
    return sorted(heap, reverse=True)


def kth_largest(values, k):
    """The k-th largest value (k = 1 is the maximum). Raises if there are fewer than k values."""
    top = k_largest(values, k)
    if k <= 0 or len(top) < k:
        raise ValueError("need at least k values and k >= 1")
    return top[-1]


def top_k_frequent(items, k):
    """The k most common items, most common first; ties go to the smaller item."""
    if k <= 0:
        return []
    heap = []
    for item, n in Counter(items).items():
        entry = (n, _Reversed(item))           # on equal counts the larger item is the one to drop
        if len(heap) < k:
            heapq.heappush(heap, entry)
        elif entry > heap[0]:
            heapq.heapreplace(heap, entry)
    return [e[1].item for e in sorted(heap, reverse=True)]


class _Reversed:
    """Wraps an item so that a smaller item compares as larger."""
    __slots__ = ("item",)

    def __init__(self, item):
        self.item = item

    def __lt__(self, other):
        return self.item > other.item

    def __eq__(self, other):
        return self.item == other.item


class RunningMedian:
    """Median of everything added so far: a max-heap for the lower half and a min-heap for the upper."""

    def __init__(self):
        self.low, self.high = [], []           # low holds negated values

    def add(self, v):
        heapq.heappush(self.low, -v)
        heapq.heappush(self.high, -heapq.heappop(self.low))      # the largest of the low half moves up
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))  # low keeps the extra one

    def median(self):
        if not self.low:
            raise ValueError("no values yet")
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2


if __name__ == "__main__":
    print(k_largest([3, 2, 1, 5, 6, 4], 2))                 # [6, 5]
    print(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))      # 4
    print(top_k_frequent("abracadabra", 2))                 # ['a', 'b']
    m = RunningMedian()
    for v in (5, 15, 1, 3):
        m.add(v)
    print(m.median())                                       # 4.0
