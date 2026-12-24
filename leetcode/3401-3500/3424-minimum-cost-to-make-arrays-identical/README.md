# 3424. Minimum Cost to Make Arrays Identical

Given two arrays `arr` and `brr` of the same
length and an integer `k`, you may split `arr`
into subarrays and rearrange the pieces, paying
`k` for the split, and then change elements at a
cost of the absolute difference per element. Return
the minimum total cost of making the arrays
identical.

```
arr = [-7,9,5], brr = [7,-2,-5], k = 2  ->  13
arr = [2,1],     brr = [2,1],     k = 0  ->  0
```

In the first example staying in place costs
`|-7-7| + |9-(-2)| + |5-(-5)| = 35`. Paying `k = 2`
and rearranging `arr` to `[-7,5,9]` against `brr`
sorted to `[-5,-2,7]` costs `2 + 7 + 2 = 11` more,
13 in all. In the second the arrays already match.

**Constraints:** `1 <= n <= 100000`;
`-100000 <= arr[i], brr[i] <= 100000`;
`0 <= k <= 20000000000`. Each arm is
`fn min_cost(arr: Vec[i64], brr: Vec[i64], k: i64) -> i64`
(the solution arm as `Solution.min_cost`; the brute
arm as `min_cost_brute`). Under the constraints the
in-place cost is at most `n * 200000 = 2 * 10^10`
and `k` plus the sorted cost at most `4 * 10^10`,
both comfortable in i64. The arms also handle the
empty pair (outside the constraints), answering 0
for `k >= 0`: there are no pairs to pay for in
place, and paying `k` to rearrange nothing is
never cheaper.

Only two candidates can be optimal. Not splitting
fixes the pairing, at the in-place cost. Splitting
at all costs `k` however fine the split, and every
rearrangement it allows costs at least the sorted
pairing -- pairing the two arrays in the same
sorted order, since any crossed pair can be
uncrossed without raising the sum -- while
splitting into singletons achieves that pairing.
So the answer is the smaller of the in-place sum
and `k` plus the sorted sum, and the arms differ
in how they obtain the cheapest rearrangement:
sorting ascending, sorting descending, or trying
every permutation.

## Approaches

| file | mechanism |
|---|---|
| `minimum_cost_to_make_arrays_identical.kara` ★ | both candidates as zip sums: `arr.iter().zip(brr.iter()).map(\|(a, b)\| (a - b).abs()).sum()` in place, and the same zip over `arr.sorted()` and `brr.sorted()` for the rearrangement, answered as `inplace.min(k + sorted)`. O(n log n) time, O(n) space |
| `minimum_cost_to_make_arrays_identical_solution.kara` | the Solution template's arm: index folds `(0..n).fold(0, \|acc, i\| acc + (x[i] - y[i]).abs())` for both candidates, the rearrangement over clones sorted descending with `sort_by(\|x, y\| y.cmp(x))` -- largest against largest, the ascending pairing read backwards -- and an explicit comparison for the minimum. O(n log n) time, O(n) space |
| `minimum_cost_to_make_arrays_identical_brute.kara` | every rearrangement of `brr` by recursive swapping, keeping the smallest pairing sum, answered as the smaller of in place and `k` plus that minimum. Nothing is assumed about sorted order being optimal. O(n! * n) time, O(n) space |
| `differential.kara` | the three arms against a literal permutations oracle (rearrangements enumerated position by position with a used-flag array, where the brute arm swaps), twelve more properties, and fixed example / empty / single-element / huge-k cases |

Idiomatic probing notes. The star spelling works
as written: the zip-of-iterators sum, `.sorted()`
returning a sorted copy that can be zipped
straight off the temporary
(`arr.sorted().iter().zip(brr.sorted().iter())`),
and `inplace.min(k + sorted)` on i64 all check
and run, as do the solution arm's
`sort_by(|x, y| y.cmp(x))` descending sort and
its `(0..n).fold(...)` index folds. The one
spelling that does not check is the Rust-style
mutable parameter, `fn min_cost(mut arr: Vec[i64], ...)`
for sorting in place: it is `error[E0002]`, "a
parameter's mode is written in its type, not
before its name", with the compiler suggesting
`arr: own Vec[i64]` plus `let mut arr = arr;` at
the body's start -- and that spelling does check
and run (probed). The star arm keeps plain
parameters and `.sorted()` copies instead, since
the in-place candidate needs the original order
anyway. `karac fmt --check` is clean on the star
arm as written.

The star and solution arms print the same 3 lines:
the examples above plus `[]/[] k=5`, `[5]/[-5] k=3`,
`[1,100]/[100,1]` at `k=10` and `k=1000`,
`[1,2,3]/[3,2,1]` at `k=4` (a tie) and `k=3`,
`[0,0]/[5,-5] k=1`,
`[-100000,100000]/[100000,-100000] k=20000000000`,
`[3,1,2]/[2,3,1] k=0`, `[10,-10,10]/[-10,10,-10] k=7`,
`[4,4,4]/[4,4,5] k=100` and `[1,5,9]/[9,1,5] k=6`
(`13 0 0 10 10 198 4 3 10 400000 0 27 1 6`); a big
case of 10000 values in the constraint value range,
`arr` from `((i * i) % 200001) - 100000` and `brr`
from `((7 * i * i + 13 * i) % 200001) - 100000` at
`k = 1000`, where reordering wins by a wide margin
(`big case: 9409033`); and 2000 random cases from
the LCG (`n` in 1..8, small enough for the brute
arm's permutations so every arm runs the same
harness, values in -100000..100000, the constraint
value range exactly, and `k` in 0..1000000 drawn
after the two arrays, so both regimes occur)
(`2000 random cases: checksum 921226001`). The
brute arm prints the same first and third lines,
but its big line runs the same draws and the same
`k` on their first 8 values only, since it cannot
permute 10000 values (`big case, first 8: 1204`).
The checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`; answers
are never negative, so no range fix-up is needed.
`minimum_cost_to_make_arrays_identical.py` mirrors
the ★ arm (zip sums in place and over `sorted(...)`)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal permutations oracle: staying in
place costs the given pairing's sum, paying `k`
allows any rearrangement, and every rearrangement
is enumerated by choosing, position by position,
which still-unused element of `brr` goes there,
tracked with a used-flag array. No arm searches
the rearrangements this way: the star sorts
ascending, the solution sorts descending, and the
brute enumerates by swapping. 1500 random cases
from the LCG (`n` in 0..7, so the empty shape
occurs too, values in -50..50, `k` in 0..300, small
enough that both regimes occur), plus fixed
example, empty, single-element and
`k = 20000000000` cases on all three arms and the
oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the permutations oracle |
| P2 | bounds: never negative, never worse than staying in place |
| P3 | swapping `arr` and `brr` changes nothing |
| P4 | rotating both arrays by one changes nothing |
| P5 | at `k = 0` the order of `arr` alone is irrelevant |
| P6 | a huge `k` is never paid: the answer is the in-place cost |
| P7 | monotone in `k`, rising by at most the rise in `k` |
| P8 | scaling every value and `k` by 3 scales the answer by 3 |
| P9 | translation invariance (adding 7 to both arrays) |
| P10 | negation invariance (flipping both arrays' signs) |
| P11 | identical arrays answer 0 |
| P12 | a single element answers its pair's difference |
| P13 | the arms agree |

All 24,020 checks pass: `1500 cases: checksum
41005262, 24020 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 queries from the
LCG, each two arrays of 20000 values in
-100000..100000 with `k` drawn first per query as
`(draw % 2001) * 1000000`, so both regimes --
paying `k` and staying in place -- occur across
the queries, folding each answer into the
checksum. Every implementation prints
`100 queries: checksum 678368733`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 2.1-2.4, so the medians are soft), one warmup run then medians of 5 interleaved runs (Python median of 3): Kara 114 ms, Rust 231 ms, C 721 ms, Python 3.29 s. The Go mirror is written but untested -- no Go toolchain on this machine.
