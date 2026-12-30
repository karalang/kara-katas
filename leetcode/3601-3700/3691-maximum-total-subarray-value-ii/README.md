# 3691. Maximum Total Subarray Value II

You are given an integer array `nums` and an
integer `k`. Choose `k` distinct subarrays of
`nums` -- distinct by their index ranges, so
the same values at different positions count
separately -- to maximize the sum of their
values, where the value of a subarray is its
maximum minus its minimum. Return that
maximum total value.

```
nums = [1, 3, 2], k = 2 -> 4
nums = [4, 2, 5, 1], k = 3 -> 12
```

In the first example the two largest subarray
values are 2 and 2, from `[1, 3]` and
`[1, 3, 2]`, summing to 4. In the second,
three subarrays have value 4 -- `[4, 2, 5, 1]`,
`[2, 5, 1]` and `[5, 1]` -- summing to 12.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are
`1 <= nums.length <= 5 * 10^4`,
`nums[i] <= 10^9`, and
`1 <= k <= min(10^5, n(n + 1) / 2)` where
`n = nums.length`. Each arm is
`fn max_total_value_ii(nums: ref Vec[i64],
k: i64) -> i64` (the solution arm as
`Solution.max_total_value_ii`; the brute arm
as `max_total_value_ii_brute`). The arms also
answer inputs outside the constraints: an
empty array or `k <= 0` gives 0, and a `k`
past the number of subarrays is clamped to
all of them.

Nothing couples the chosen subarrays -- they
may overlap freely -- so the answer is simply
the sum of the `k` largest subarray values.
The structure that makes those findable
without enumerating all `n(n + 1) / 2` of them
is monotonicity in the right end: for a fixed
left end `l`, extending `r` can only raise
the maximum and lower the minimum, so the
value of `[l, r]` is non-decreasing in `r`.
Each left end therefore contributes a list of
values in descending order as `r` shrinks from
`n - 1` down to `l`, and the `k` largest
values overall are a `k`-way merge of those
`n` lists. The whole array itself has the
largest single value, the global maximum
minus the global minimum, and the `n`
singleton subarrays have value 0, the smallest
there is. With values up to `10^9` and `k` up
to `10^5`, the answer fits comfortably in an
`i64`.

## Approaches

The star arm merges the per-left-end lists
through a max-heap of `(value, l, r)` tuples,
seeded with `[l, n - 1]` for every `l`; each
pop takes the largest remaining value and
pushes `[l, r - 1]` as that list's next head.
Range maximum/minimum queries are answered in
`O(1)` by sparse tables: `st_max[j][i]` is the
maximum of the `2^j` elements starting at `i`
(likewise `st_min`), and `[l, r]` is covered
by two overlapping blocks of the largest
power-of-two length that fits, which is safe
because max and min are idempotent. The
Solution arm runs the same heap merge but
answers the queries from iterative segment
trees -- leaves at `tree[size + i]` for `size`
the smallest power of two at least `n`, each
internal node holding the max (resp. min) of
its children, and a half-open walk merging the
`O(log n)` nodes a query meets, starting from
`nums[l]` so no identity element is needed.
The brute arm assumes none of the
monotonicity: it enumerates every subarray
value with a running maximum/minimum per left
end, sorts the values descending, and sums
the first `k`. The differential checks all
three against an independent oracle that
enumerates the values like the brute arm but
selects the `k` largest by quickselect-style
partitioning instead of sorting, with no heap
and no range-query structure.

| file | mechanism |
|---|---|
| `max_total_value_ii.kara` ★ | sparse tables for `O(1)` range max/min plus a max-heap merge of the per-left-end descending value lists; `O(n log n + (n + k) log n)` time, `O(n log n)` space |
| `max_total_value_ii_solution.kara` | the Solution template's arm: iterative segment trees for `O(log n)` range max/min plus the same heap merge; `O(n + (n + k) log n)` heap/query time, `O(n)` space |
| `max_total_value_ii_brute.kara` | enumerate every subarray value with a running max/min per left end, sort descending, sum the first `k`; `O(n^2 log n)` time, `O(n^2)` space |
| `differential.kara` | the three arms against an independent oracle (enumerate all values, then quickselect partition to isolate the `k` largest -- no sort, no heap, no sparse table, no segment tree), twenty-five properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes.
`PriorityQueue.max_first()` of `(value, l, r)`
tuples, `heap.push(...)`, and
`heap.pop().unwrap()` with `.0`/`.1`/`.2`
field access in the heap arms, nested
`Vec[Vec[i64]]` sparse tables indexed
`st[j][i]`, flat `Vec[i64]` segment trees
indexed by node, `values.sort()` then
`values.reverse()` in the brute arm, and i64
`.max()`/`.min()` throughout were all probed
with `karac check` and runs and work as
written. No gaps (classification: none).

All three arms print the same 3 lines. The
first line is the two examples plus extras,
separated by ` | `: the examples `[1, 3, 2]`
with `k = 2` and `[4, 2, 5, 1]` with `k = 3`;
the empty array; a lone 7; three 5s with
`k = 2`; ascending and descending runs of
four with `k = 1`; `[1, 2, 3, 4]` with
`k = 10`, all ten subarrays; the `10^9` bound
against a 0 with `k = 2`; alternating 3s and
1s with `k = 5`; `k = 0`; `[2, 2, 1]` with
`k = 3`; interleaved large and small values
with `k = 4`; alternating 10s and 0s with
`k = 6`; the first example with `k = 6`, all
six subarrays; the second example with
`k = 100`, clamped to its ten subarrays; the
`10^9` bound at both ends around a 0 with
`k = 3`; and `[6, 1, 6, 2, 6, 3]` with `k = 7`:
`4 | 12 | 0 | 0 | 0 | 3 | 3 | 10 | 1000000000
| 10 | 0 | 2 | 396 | 60 | 5 | 20 | 3000000000
| 35`; a big case of 200 deterministic cases,
case `t` of length `1 + t % 50` with element
`i` equal to `(37 * t + 53 * i) % 1000` and
`k = 1 + (29 * t) % total` where
`total = n(n + 1) / 2`, so `k` ranges over the
whole feasible span (`big case: checksum
747584573`); and 1000 random cases from the
LCG (seed `3691`: length uniform in `1..16`,
each element uniform in `1..20`, and `k`
uniform in `1..total`, so 52 cases are
singletons, 57 are all-equal and answer 0, 105
have `k = 1`, 119 ask for every subarray, 681
contain a duplicate, 65 reach length 16, and
721 have `k > n`) (`1000 random cases:
checksum 843051113`). Every checksum folds
each answer `x` as `check = (check * 131 + x)
% 1000000007`. `max_total_value_ii.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no selection mechanism with any arm:
it enumerates every subarray value with a
running maximum/minimum per left end, then
partitions the values quickselect-style around
a pivot until the first `k` positions hold the
`k` largest values and sums those positions --
so no sorting as in the brute arm, and no heap
merge fed by sparse-table or segment-tree
range queries as in the other arms. Cases are
1000 random cases from the LCG (seed `3691`,
the same generation as the harness), the 200
deterministic big cases, the structured
harness cases, and degenerate and
out-of-constraint inputs (the empty array,
`k <= 0`, `k` past the number of subarrays,
negative values, and the `10^9` bound). The
checksum folds each oracle answer as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the answer is never negative |
| P7 | the answer lies between the whole-array range and `k` times it |
| P8 | asking for one subarray answers exactly the whole-array range |
| P9 | one more subarray adds a value between 0 and the range, or at `k = total` the answer is already the sum of every value |
| P10 | the marginal values are non-increasing in `k` |
| P11 | asking for every subarray sums every subarray value |
| P12 | dropping the `n` singleton zeros from the ask changes nothing (`f(total - n) = f(total)`) |
| P13 | reversing the input changes nothing |
| P14 | shifting every value by a constant changes nothing |
| P15 | doubling every value doubles the answer |
| P16 | negating every value changes nothing |
| P17 | `k` past the number of subarrays clamps to all of them, and `k <= 0` answers 0 |
| P18 | the star arm is deterministic |
| P19 | each generated case is in the valid domain |
| P20 | the answer is 0 exactly when every element is equal |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | singleton, all-equal, `k = 1`, `k = total`, duplicate, zero-answer, length-16 and `k > n` inputs all actually occur among the random cases (52, 57, 105, 119, 681, 57, 65 and 721) |

All 19,697 checks pass: `1000 cases: checksum
843051113, 19697 checks over 3 arms: 0
failures`. The checksum folds each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases
generated in the loop. The LCG seeded `3691`
(`state = (state * 1103515245 + 12345) %
2147483648`) continues across cases, and each
case is 2500 elements, each element
`state % 1000000000` after one LCG step, so
values span `0..999999999`, with `k = 8000`
subarrays asked for. Each case builds the
sparse tables and merges the per-left-end
value lists through the heap; generation is
inside the timed region for every
implementation. The sink folds every answer
`x` as `check = (check * 131 + x) %
1000000007`. Every implementation prints
`20 cases: checksum 32009702`; that sink was
verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust mirror
(`rustc -O`, with and without overflow checks,
sparse tables plus `BinaryHeap`), the C mirror
(`clang -O3`, static sparse tables plus a
hand-rolled binary heap) and the Python mirror
(sparse tables plus `heapq`). The Kara bench
binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.5, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 27 ms |
| Rust (`rustc -O`) | 32 ms |
| Rust (`rustc -O`, overflow-checks) | 31 ms |
| C (`clang -O3`) | 23 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.81 s |
