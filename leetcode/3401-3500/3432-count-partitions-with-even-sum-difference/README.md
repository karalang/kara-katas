# 3432. Count Partitions with Even Sum Difference

Given an array `nums` of length `n`, count the
partitions of it into a non-empty left part
`nums[0..=i]` and a non-empty right part
`nums[i + 1..n]`, for `i` in `0..n - 1`, such
that the difference between the sum of the left
part and the sum of the right part is even.

```
nums = [10,10,3,7,6]  ->  4
nums = [1,2,2]        ->  0
nums = [1,2,3,4]      ->  3
```

In the first example the total is 36, and every
one of the four splits has an even difference
(10 - 26, 20 - 16, 23 - 13, 30 - 6). In the
second the total is 5 and neither split works
(1 - 4, 3 - 2). In the third the total is 10
and all three splits work. That is the whole
problem: for a split after index `i`,
`left - right` equals `2 * left - total`, which
is even exactly when the total is even. The
split point never matters -- either every one
of the `n - 1` splits counts or none of them
does, decided by the total's parity alone.

**Constraints:** `2 <= n <= 100`;
`1 <= nums[i] <= 100`. Each arm is
`fn count_partitions(nums: Vec[i64]) -> i64`
(the solution arm as
`Solution.count_partitions`; the brute arm as
`count_partitions_brute`). The empty and
single-element arrays (outside the constraints)
answer 0 on all three arms, since they have no
splits.

The three arms are three ways of reaching that
count: read it off the total's parity in one
iterator sum, walk the split point with a
running prefix and test `2 * left - total` at
each split, or recompute both side sums from
scratch at every split and test the difference
itself.

## Approaches

| file | mechanism |
|---|---|
| `count_partitions_with_even_sum_difference.kara` ★ | total parity: `nums.iter().sum() % 2 == 0` answers `n - 1`, otherwise 0 (with `n < 2` answering 0). Since `left - right = 2 * left - total`, the total's parity decides every split at once. O(n) time, O(1) extra space |
| `count_partitions_with_even_sum_difference_solution.kara` | the Solution template's arm: prefix scan. Total the array once, then carry the left sum across the split points and count each split where `(2 * left - total) % 2 == 0`, testing every split on its own terms without using the fact that the verdict is the same at all of them. O(n) time, O(1) extra space |
| `count_partitions_with_even_sum_difference_brute.kara` | the definition literally: for each split point, recompute the left sum and the right sum from scratch with their own loops and count the split when `(left - right) % 2 == 0`. No total, no prefix, no parity shortcut. O(n^2) time, O(1) extra space |
| `differential.kara` | the three arms against a literal oracle (each side's parity recomputed separately per split; a split counts exactly when the two parities agree), fifteen more properties, and fixed example / empty / single-element cases |

Idiomatic probing notes. The natural iterator
spelling works: `nums.iter().sum()` checks and
runs as written (probed, including the empty
array summing to 0), so the star arm needs no
hand-rolled total loop. The natural parity
spellings do not: `total.is_even()`,
`x.is_odd()`, `x.even()` and `x.parity()` all
fail with `error[E0236]: no method 'is_even' on
type 'i64'` (and likewise for the other three
names, probed), so parity is spelled
`total % 2 == 0` in every arm. Negative
differences need no care: an even negative
difference is `0` mod 2 and an odd one is not,
so the solution and brute arms' `% 2 == 0`
tests are exact as written.
`karac fmt --check` would collapse the harness's
shown-case list onto one line and expand the
differential's `Tally` struct, exactly as it
would for the neighbouring katas; they stay in
the pattern's shape.

All three arms print the same 3 lines: the
examples above plus `[]`, `[5]`, `[2,2]`,
`[1,1]`, `[1,2]`, `[100,100]`, `[1,100]`,
`[3,3,3]`, `[2,4,6,8]`, `[1,3,5]` and
`[7,7,7,7]`
(`4 0 3 0 0 1 1 0 1 0 0 3 0 3`); a big case of
10000 values, the first example
`[10,10,3,7,6]` repeated 2000 times, so the
total is even and every split counts
(`big case: 9999`) -- the expensive case for
the brute arm, which resums both sides at each
of the 9999 splits; and 2000 random cases from
the LCG (`n` in 2..12, values in 1..100)
(`2000 random cases: checksum 711842447`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`count_partitions_with_even_sum_difference.py`
mirrors the ★ arm (total parity by `sum`) and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle: at each split the
left parity and the right parity are each
recomputed from scratch, and the split counts
exactly when the two parities agree. No arm
phrases it this way: the star looks only at the
total, the solution at `2 * left - total`, and
the brute at `left - right` itself. 1500 random
cases from the LCG (`n` in 0..12, values in
1..100, so the empty and single-element arrays
and both total parities all occur), plus fixed
example, empty, single-element and smallest
even / odd total cases on all three arms and
the oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | bounds: between 0 and the number of splits, 0 when there are none |
| P3 | all-or-nothing: no answer strictly between 0 and `n - 1` |
| P4 | with at least one split, every split counts exactly when the total is even |
| P5 | reversal changes nothing |
| P6 | adding 2 to one element changes nothing |
| P7 | adding 1 to one element flips the answer between 0 and `n - 1` |
| P8 | appending an even value adds a split that counts exactly when the old ones did |
| P9 | appending an odd value flips the total parity: full `n` splits when the old total was odd, else 0 |
| P10 | doubling every element makes every split count |
| P11 | rotating left changes nothing |
| P12 | sorting changes nothing |
| P13 | only the odd elements matter: full answer exactly when their count is even |
| P14 | concatenating the array with itself makes all `2n - 1` splits count |
| P15 | the arms agree |

All 25,970 checks pass: `1500 cases: checksum
310478454, 25970 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 arrays from the
LCG, each 25000 values in 1..100, folding each
answer into the checksum. Every implementation
prints `200 queries: checksum 129161120`; that
sink was verified identical across the Kara,
Rust, C and Python mirrors. Generation is
inside the timed region for every
implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 1.7 with sibling katas running,
so the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
24 ms, Rust 22 ms, C 18 ms, Python 3.80 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
