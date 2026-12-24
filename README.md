# Top k with a heap in Python: k largest, most frequent and a running median

When somebody asks you for the ten largest values out of a few million, sorting everything is the answer most of us give first, and it works. However, you don't need the other values in order at all, so I think it's a waste to sort them. If you keep a min-heap that never holds more than k values, the smallest of your current top k is always sitting on top of it. Each new value then costs you one comparison, and it only gets pushed in when it beats that one (which, after the first few thousand values, is rare).

```python
from topk import k_largest, kth_largest, top_k_frequent, RunningMedian

k_largest([3, 2, 1, 5, 6, 4], 2)                  # [6, 5]
kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4)       # 4
top_k_frequent("abracadabra", 2)                  # ['a', 'b']

m = RunningMedian()
for v in (5, 15, 1, 3):
    m.add(v)
m.median()                                        # 4.0
```

## What I'd watch for

The part that people find backwards is that you want a min-heap for the largest values. I got this wrong myself the first time, because a max-heap felt like the obvious choice. What you need to know at each step is which of your k values is the one to throw away, and that's the smallest of them.

`top_k_frequent` is the same loop run over the counts. When two items have the same count I keep the smaller one, so that you get the same answer every time you run it. I may be wrong, but I think an interviewer would probably ask you what happens on a tie, and it's better to have decided than to leave it to chance.

The running median uses two heaps, with a max-heap for the lower half of the values and a min-heap for the upper half. Every new value goes into the lower half first and the largest of that half then moves up, so that nothing in the lower half is ever above anything in the upper half. After that I move one back if the upper half has become the bigger of the two.

## Tests

You can run them with `python3 -m unittest test_topk` and you'll only need the standard library. The main test builds 10,000 random lists and checks all three functions against simply sorting the list. The running median is compared with `statistics.median` after every single value on 500 random streams. There's also a test that pushes a million values through a generator, to show that nothing is stored apart from the k values kept.

I timed the ten largest of two million random numbers on my laptop as well. The heap took 0.03 seconds whereas sorting took 0.29 seconds, though you'd probably get different numbers on your own machine.

## More practice

If you'd like the picture that goes with this, I've drawn the heap step by step (with problems in six languages) at https://academicquant.co.uk/coding-heap-top-k?utm_source=github&utm_medium=post&utm_campaign=github-top-k-heap

MIT licence.
