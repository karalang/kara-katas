# 3420. Count Non-Decreasing Subarrays After K Operations

Given an array `nums` and a budget `k`, count the
subarrays that can be made non-decreasing using at
most `k` operations, where one operation increments
a single element by 1. The budget is per subarray:
each subarray is judged on its own, not sharing
operations with the others.

```
nums = [6,3,1,2,4,4], k = 7  ->  17
nums = [6,3,1,3,6],   k = 4  ->  12
```

For a fixed subarray the cheapest repair is greedy
left to right: each element is raised to the
maximum seen so far in the subarray, never higher,
so the cost is the sum of the deficits below the
running prefix maximum. The whole first example
costs `0 + 3 + 5 + 4 + 2 + 2 = 16`, over budget,
while 17 of its 21 subarrays fit within 7.

**Constraints:** `n <= 10^5` (the arms also handle
the empty array, answering 0);
`1 <= nums[i] <= 10^9`, `0 <= k <= 10^9` (the arms
also handle zero values). Each arm is
`fn count_non_decreasing_subarrays_after_k_operations(nums: Vec[i64], k: i64) -> i64`
(the solution arm as
`Solution.count_non_decreasing_subarrays_after_k_operations`; the brute arm as
`count_non_decreasing_subarrays_after_k_operations_brute`). The answer
reaches `n(n + 1) / 2`, about `5 * 10^9` at the
constraint maximum, and a subarray's cost reaches
about `10^5 * 10^9 = 10^14`, so i64 is used
throughout.

The prefix-maximum cost is the quantity every arm
tracks, in three different shapes: a sliding
window swept from the right, per-start costs swept
from the left, and a literal enumeration. The two
sweeps are mirror images -- the star fixes the
left end and shrinks the right, the solution arm
fixes the right end and updates every start.

## Approaches

| file | mechanism |
|---|---|
| `count_non_decreasing_subarrays_after_k_operations.kara` ★ | sliding window from the right: for each left end `l`, the furthest affordable right end `r` never moves right as `l` decreases, because prepending an element only raises prefix maxima. The window `[l, r]` is held as monotonic blocks `(value, count)` in a deque, front to back its strictly increasing prefix-maximum levels, with the window cost maintained alongside. Prepending `x = nums[l]` merges every front block at level `<= x` into one block at level `x`, charging `(x - level) * count`; shrinking from the right drops the last element's deficit below the back block's level. Every right end in `[l, r]` counts. O(n) time, O(n) blocks worst case |
| `count_non_decreasing_subarrays_after_k_operations_solution.kara` | the Solution template's arm: sweep the right end, maintaining for every start `l` the cost of `[l, r]` and its subarray maximum `M`. Extending by `x = nums[r]` charges each start `max(0, M - x)` and raises `M` to `max(M, x)`. A monotonic stack of `(value, count)` blocks of equal `M` locates the boundary between starts that pay `M - x` and starts whose `M` is assigned up to `x`; a lazy segment tree over starts applies both as range updates (an add of the form `da * M + db`, and an `M` assignment) and counts the starts within budget by pruning nodes whose minimum cost is over `k` and taking whole nodes whose maximum cost is within it. O(n log n) time, O(n) space |
| `count_non_decreasing_subarrays_after_k_operations_brute.kara` | enumerate literally: for each start `l`, walk the right end outward carrying the running maximum and the accumulated deficit sum, counting the subarray whenever the cost is within `k`. Nothing is shared between starts, so O(n^2) time and O(1) extra space; the harness arrays stay small |
| `differential.kara` | the three arms against a literal oracle (copy each subarray and simulate the increments element by element), ten more properties, and 100000-long decreasing and increasing corridors on the two fast arms |

Idiomatic probing notes. The star's block deque is
a real `VecDeque[(i64, i64)]`: `push_front`,
`pop_front`, `pop_back`, indexing `blocks[0].0` /
`blocks[back].1` and whole-tuple assignment
`blocks[back] = (value, count - 1)` all check as
written, discarding the `Option` that `pop_front`
and `pop_back` return is accepted as a statement,
and `(0..n).rev()` drives the right-to-left sweep.
The gaps are at the edges of that API:
`blocks.front().0` is
`error[E0214]: tuple index on non-tuple type
'Option[ref (i64, i64)]'`, since `front()` returns
an `Option`, so the front block is read by index
instead; and on a plain `Vec`, `v.push_front(1)` is
`error[E0236]: no method 'push_front' on type
'Vec': \`push_front\` is a \`VecDeque\` method; on a
\`Vec\` write \`insert(0, x)\`, which moves every
element, or use a \`VecDeque\`` (with the matching
`pop_front` / `remove(0)` diagnostic). Ledger row
B-2026-12-05-8 cites this kata. Mutating a
tuple field in place also checks (probed):
`blocks[0].1 -= 1` decrements a block count
directly. The solution arm's segment tree is a
struct of parallel `Vec[i64]` fields (`mn`, `mx`,
`mn_m`, `mx_m`, the two lazy tags, the assignment
tag and its flag) with recursive `mut ref self`
methods that call each other as `self.push(node)`;
`Vec.filled(size, inf)` builds each field, and the
monotonic stack is a `Vec[(i64, i64)]` read at
`stack[stack.len() - 1]` and popped with the
returned `Option` discarded. `karac fmt --check`
would collapse the harness's shown-case list and
the multi-line segment-tree signatures onto single
lines, exactly as it would for the neighbouring
katas; they stay in the pattern's
one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `([], 0)`, `([5], 0)`, `([5,5,5], 0)`,
`([1,2,3,4], 0)`, `([4,3,2,1], 0)`,
`([4,3,2,1], 10)`, `([2,1], 1)`, `([3,1,2], 1)`,
`([1,3,2], 1)`, `([10,1,1,1], 9)`,
`([1000000000,1], 999999998)`, `([2,2,1,2], 1)`,
`([5,4,3,2,1], 3)` and `([1,1,2,1,2], 0)`
(`17 12 0 1 6 10 4 10 3 4 6 8 2 10 12 9`); a big
case of 500 values `v = (37i + 11) % 100` with
`k = 500` (`big case: 6340`) -- 500 keeps the brute
arm's 125250 subarrays feasible; and 2000 random
cases from the LCG (`n` in 1..12, `k` in 0..10,
values in 0..6, small enough for the brute arm to
enumerate) (`2000 random cases: checksum
554850462`). The checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`count_non_decreasing_subarrays_after_k_operations.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: every subarray is copied and
the operations simulated on the copy, walking left
to right and incrementing each element up to its
predecessor whenever it falls below, counting the
increments spent. No arm materializes the raised
array this way: the star sweeps a block deque from
the right, the solution arm maintains per-start
costs in a lazy segment tree, and the brute sums
prefix-maximum deficits. 1500 random cases from
the LCG (`n` in 1..12, `k` in 0..10, values in
0..6), plus two corridors before the loop at the
constraint maximum: 100000 strictly decreasing
values at `k = 0`, answering 100000 (only the
singletons), and 100000 increasing values at
`k = 0`, answering 5000050000 (every subarray), on
the two fast arms; the brute arm is not asked, its
enumeration there is quadratic.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | bounds: at least the `n` singletons, at most all `n(n + 1) / 2` subarrays |
| P3 | a larger budget (`k + 3`) counts no fewer, and no more than all |
| P4 | a huge budget affords every subarray |
| P5 | at `k = 0` exactly the subarrays inside maximal non-decreasing runs count |
| P6 | scaling every value and the budget by 3 changes nothing |
| P7 | shifting every value up by 5 changes nothing |
| P8 | the same values sorted ascending count every subarray |
| P9 | a constant array counts every subarray |
| P10 | a smaller budget counts no more |
| P11 | the arms agree |

All 21,004 checks pass: `1500 cases: checksum
936525691, 21004 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 arrays from the LCG,
each 100000 long (the constraint maximum) with
values in 0..999 and `k = 5000`, folding each
answer into the checksum. Every implementation
prints `20 queries: checksum 713942601`; that sink
was verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 0.9-1.4, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 69 ms, Rust 80 ms, C 54 ms, Python 2.43 s. The Go mirror is written but untested -- no Go toolchain on this machine.
