# 3423. Maximum Difference Between Adjacent Elements in a Circular Array

Given a circular array `nums`, return the maximum
absolute difference between adjacent elements.
Adjacency wraps: the first and last elements are
adjacent too, so there are as many adjacent pairs
as elements.

```
nums = [1,2,4]     ->  3
nums = [-5,-10,-5] ->  5
```

In the first example the pairs are `|1-2| = 1`,
`|2-4| = 2` and the wrap pair `|4-1| = 3`, and the
wrap pair is the answer. In the second the pairs
are 5, 5 and the wrap pair 0.

**Constraints:** `2 <= n <= 100`;
`-100 <= nums[i] <= 100`. Each arm is
`fn max_adjacent_distance(nums: Vec[i64]) -> i64`
(the solution arm as `Solution.max_adjacent_distance`;
the brute arm as `max_adjacent_distance_brute`).
The arms also handle arrays beyond the constraints:
empty and single-element arrays answer 0 (there is
no pair, or only an element against itself), and
larger values are fine in i64 -- the harness big
case runs 10000 values in -1000..1000 and the
differential checks `[1000000,-1000000,0] -> 2000000`.
Under the constraints the answer is at most 200.
For `n = 2` the wrap pair is the same pair as the
one inner pair, scored twice, which changes nothing.

The whole problem is the wrap pair: every arm is a
way of enumerating the `n` circular pairs exactly
once (twice for `n = 2`) and taking the largest
absolute difference, and they differ only in how
the enumeration is spelled -- windows, a modulo
index fold, and a collected list that gets sorted.

## Approaches

| file | mechanism |
|---|---|
| `maximum_difference_between_adjacent_elements_in_a_circular_array.kara` ★ | the windows iterator: `nums.windows(2)` yields every inner adjacent pair once, each window is mapped to `(w[1] - w[0]).abs()` and the maximum taken, then the one pair windows cannot see, last against first, is folded in with a final `.max(...)`. O(n) time, O(1) extra space |
| `maximum_difference_between_adjacent_elements_in_a_circular_array_solution.kara` | the Solution template's arm: an index scan folded into a running maximum, `(0..n).fold(0, \|best, i\| best.max((nums[(i + 1) % n] - nums[i]).abs()))`. The modulo successor is what makes the array circular -- at `i = n - 1` it wraps to 0, so the wrap pair needs no special case. O(n) time, O(1) space |
| `maximum_difference_between_adjacent_elements_in_a_circular_array_brute.kara` | collect every circular difference literally -- one `\|nums[(i + 1) % n] - nums[i]\|` per index -- sort the list, and read the answer off the end with `diffs.last().unwrap_or(0)`. No running maximum is kept, so the largest difference is found by ordering all of them: O(n log n) time, O(n) space |
| `differential.kara` | the three arms against a literal all-pairs oracle (every ordered pair examined, kept only when the second index is the circular successor of the first), ten more properties, and fixed empty / single-element / large-value cases |

Idiomatic probing notes. The windows spelling
works as written:
`nums.windows(2).iter().map(|w| (w[1] - w[0]).abs()).max().unwrap_or(0)`
checks and runs, as does the shifted-slice zip
spelling of the same inner pairs,
`nums[0..n - 1].iter().zip(nums[1..n].iter()).map(|(a, b)| (b - a).abs()).max().unwrap_or(0)`
(probed; the star arm keeps windows, since a pair
is exactly a window). Folding the wrap pair into
the iterator with `.chain([wrap].iter())` does not
check as written: it is
`error[E_WHERE_CLAUSE_ASSOC_TYPE_EQ_NOT_SATISFIED]`,
associated-type bound `J.Item = i64` is not
satisfied because `VecIter[i64]` has
`Item = ref i64`, with the compiler suggesting
`.cloned()` -- and `.chain([wrap].iter().cloned())`
does check and run (probed). The star arm folds
the wrap in with `inner.max(wrap)` instead, which
needs no second iterator. The solution arm's
`(0..n).fold(0, |best, i| ...)` over a range, the
brute arm's `diffs.sort()` followed by
`diffs.last().unwrap_or(0)`, and `(x).abs()` on
i64 all check as written. `karac fmt --check` would
collapse the harness's shown-case list and the
star arm's multi-line windows chain onto single
lines, exactly as it would for the neighbouring
katas; they stay in the pattern's
one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `[]`, `[7]`, `[5,5]`, `[1,10]`,
`[1,2,3,4]`, `[4,3,2,1]`, `[100,-100]`,
`[-100,100,0]`, `[3,1,4,1,5]`, `[2,9,4,7]`,
`[-100,-99,100]` and `[0,0,0,0]`
(`3 5 0 0 0 9 3 3 200 200 4 7 200 0`); a big case
beyond both constraints, 10000 values
`((i * i) % 2001) - 1000` ranging over -1000..1000
so the differences vary with the quadratic steps
and their modulo wraps (`big case: 1957`); and 2000
random cases from the LCG (`n` in 2..100, values in
-100..100, the constraint box exactly)
(`2000 random cases: checksum 496171635`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`; answers
are never negative, so no range fix-up is needed.
`maximum_difference_between_adjacent_elements_in_a_circular_array.py`
mirrors the ★ arm (adjacent pairs from `zip` over
the array and its tail, plus the wrap pair) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal all-pairs oracle: every ordered pair
`(i, j)` is examined and kept only when `j` is the
circular successor of `i` (`j = i + 1`, or `i` is
the last index and `j = 0`), and the answer is the
largest absolute difference among the kept pairs.
No arm searches the pair space this way: the star
reads windows, the solution folds a modulo index
scan, and the brute collects and sorts the
differences. 1500 random cases from the LCG
(`n` in 0..12, values in -100..100, so the empty
and single-element shapes occur too), plus fixed
empty, single-element and
`[1000000,-1000000,0] -> 2000000` cases on all
three arms and the oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the all-pairs oracle |
| P2 | bounds: never negative, never more than the value range `hi - lo` |
| P3 | rotation invariance (the circle has no starting point) |
| P4 | reversal invariance |
| P5 | scaling every value by 3 scales the answer by 3 |
| P6 | negation invariance |
| P7 | translation invariance (adding 7 to every value) |
| P8 | sorted ascending, the answer is exactly the range `hi - lo` (the wrap pair) |
| P9 | doubling every element changes nothing |
| P10 | a two-element array answers its pair's difference |
| P11 | the arms agree |

All 21,012 checks pass: `1500 cases: checksum
999950225, 21012 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 arrays from the
LCG, each 100000 values in -1000..1000 -- far
beyond the constraint box (`n <= 100`, values
+-100), where a single scan would be unmeasurable
-- folding each answer into the checksum. Every
implementation prints
`100 queries: checksum 940477802`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 0.9-1.4, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 67 ms, Rust 49 ms, C 41 ms, Python 6.47 s. The Go mirror is written but untested -- no Go toolchain on this machine.
