# 3404. Count Special Subsequences

Given an array `nums` of positive integers, count the
index quadruples `p < q < r < s` with each consecutive
gap greater than 1 (`q - p > 1`, `r - q > 1`,
`s - r > 1`) such that
`nums[p] * nums[r] == nums[q] * nums[s]`.

```
nums = [1,2,3,4,3,6,1]    ->  1
nums = [3,4,3,4,3,4,3,4]  ->  3
```

**Constraints:** `7 <= nums.length <= 1000`;
`1 <= nums[i] <= 1000`. The arms also honour shorter
arrays (no spaced quadruple fits below length 7, so
`0`), which the harness exercises. Each arm is
`fn number_of_subsequences(nums: Vec[i64]) -> i64`
(the solution arm as `Solution.number_of_subsequences`;
the brute arm as `number_of_subsequences_brute`).

## Approaches

| file | mechanism |
|---|---|
| `count_special_subsequences.kara` ★ | sweep `r` left to right with a `Map[(i64, i64), i64]` from each reduced ratio `nums[p] / nums[q]` to its left-pair count: the equation rearranges to `nums[p] / nums[q] == nums[s] / nums[r]`, so before probing index `r` the newly eligible `q = r - 2` folds in its pairs `(p, q)`, `p <= q - 2`, and every `s >= r + 2` then contributes the stored count of the reduced tuple key for `nums[s] / nums[r]` |
| `count_special_subsequences_solution.kara` | the Solution template's arm: the same sweep of `r`, but ratios keyed by their float value in a `Map[F64, i64]` (`F64.from((nums[p] as f64) / (nums[q] as f64))`); exact at these bounds, since equal rationals divide to the same correctly rounded `f64` and distinct ratios of values in `1..=1000` differ by at least `1 / (1000 * 999)`, far above `f64` spacing |
| `count_special_subsequences_brute.kara` | the definition literally: four nested loops, each starting two past the previous index so every gap exceeds 1, testing `nums[p] * nums[r] == nums[q] * nums[s]` |
| `differential.kara` | the three arms against a pair-product-grouping oracle (right pairs `(q, s)` grouped by `nums[q] * nums[s]`, left pairs `(p, r)` counted against the same-product list where the indices interleave with gaps), nine more properties |

Idiomatic probing notes. Tuple keys work exactly as
hoped: `Map[(i64, i64), i64]` accepts the reduced
`(numerator, denominator)` pair, and
`ratios.get(key).unwrap_or(0)` both tallies and probes
without a match; the oracle's
`Map[i64, Vec[(i64, i64)]]` with
`entry(product).or_insert([]).push((q, s))` and
destructuring `for (q, s) in list.iter()` also work as
written. Two gaps are worth recording for the ledger
rather than working around silently. First, there is
no standard-library `gcd`: a bare `gcd(12, 18)` is an
undefined name, so the star arm carries its own
three-line recursive helper (as earlier katas also do).
Second, a bare `f64` cannot key a `Map` -- the checker
rejects `Map[f64, i64]` with E0232 (`f64` implements
neither `Hash` nor `Eq`, since `NaN != NaN`) and points
at `F64`, the total-order float; the solution arm
follows that pointer with `import std.cmp.{F64}` and
`F64.from(...)` keys, which then work as written. No
other feature gap is filed.

All three arms print the same 3 lines: the examples
above plus `[]`, `[5]`, six, seven and eight `1`s,
`[2,9,3,9,6,9,4]`, `[1,2,1,2,1,2,1]`, alternating
`3,4` of length 9, ten `1`s, `[1,2,3,4,5,6,7]`,
`[6,9,2,9,3,9,9]`, `[1000,1,500,1,2,1,1]`, and eight
`4`s (`1 3 0 0 0 1 5 1 1 9 35 0 1 0 5`); a big case,
60 copies of `7`, where every spaced quadruple counts
-- substituting `p`, `q - 1`, `r - 2`, `s - 3` turns
the gaps into a plain 4-subset of `0..57`, so the
answer is `C(57, 4)` (`big case: 395010`; length 60
keeps the brute arm's quadruple loop at that same
~395k iterations, where the constraint-maximum length
1000 would be ~4e10); and 2000 random cases from the
LCG (length 1..14, small enough for the brute arm,
values from `1..=m` for `m` in 1..6, so equal ratios
are frequent) (`2000 random cases: checksum
791807033`). The checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`count_special_subsequences.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a pair-product-grouping oracle: group the right pairs
`(q, s)` by their product `nums[q] * nums[s]`, then
walk the left pairs `(p, r)` and count the
same-product right pairs interleaving as
`p < q < r < s` with every gap > 1 -- no arm groups by
product. 1500 random cases from the LCG (length 1..16,
values from `1..=m` for `m` in 1..6).

| | property |
|---|---|
| P1 | the three arms equal the pair-product-grouping oracle |
| P2 | scaling every value by 7 preserves the answer |
| P3 | reversing the array preserves the answer |
| P4 | a constant array counts every spaced quadruple, `C(n - 3, 4)` |
| P5 | bounds: the answer lies in `0..=C(n - 3, 4)` |
| P6 | appending an element does not decrease the answer |
| P7 | prepending an element does not decrease the answer |
| P8 | squaring every value preserves the answer |
| P9 | spacing the array out with filler between elements does not decrease the answer |
| P10 | the arms agree |

All 21,000 checks pass: `1500 cases: checksum
529618639, 21000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 10 random arrays from the
LCG (length 1000, values in 1..10, so reduced ratios
repeat constantly and most of the ~1M map operations
per case hit), folding each case's answer into the
checksum. Every implementation prints
`10 random cases: checksum 928222420`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for
every implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 1.6 at the start and 1.8 at the end, with
sibling katas benching on the same VM, so the medians
are soft), one warmup run then medians of 5 runs:
Kara 1.32 s, Rust 346 ms (342 ms with overflow checks
on), C 176 ms, and Python 3.2 s (median of 3). The Go
mirror is written but untested -- no Go toolchain on
this machine.
