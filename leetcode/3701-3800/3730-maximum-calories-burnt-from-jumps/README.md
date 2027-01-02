# 3730. Maximum Calories Burnt from Jumps

Given an integer array `heights`,
where `heights[i]` is the height of
the i-th block, you start on the
ground (height 0) and must jump onto
each block exactly once, in any
order. A jump from height `a` to
height `b` burns `(a - b)^2`
calories, including the first jump
from the ground. Return the maximum
total calories you can burn. Once you
jump onto the first block, you cannot
return to the ground.

```
heights = [1, 7, 9] -> 181
heights = [5, 2, 4] -> 38
heights = [3, 3] -> 9
```

**Premium problem -- statement not
officially verified.** This is a
LeetCode premium problem; the
official statement, examples and
constraints were unreadable here, so
the statement above is the problem as
given to this kata from secondary
sources, the examples are the
secondary-source examples and are
mirror-verified (every arm and the
Python mirror produce them: `[9, 1, 7]`
burns 81 + 64 + 36 = 181, `[5, 2, 4]`
burns 25 + 9 + 4 = 38, `[3, 3]` burns
9 + 0 = 9), and no official
constraints are claimed or
fabricated. Secondary sources give
`1 <= n <= 10^5` and
`1 <= heights[i] <= 10^5`; at those
bounds the answer is at most
`10^5 * (10^5)^2 = 10^15`, comfortably
inside `i64`. Each arm takes
`heights: ref Vec[i64]` and returns
`i64` (the Solution arm as
`Solution.max_calories_burnt`, the
brute arm as
`max_calories_burnt_brute`). The arms
also answer outside those bounds:
the empty array answers 0.

The traps are forgetting the first
jump from the ground counts (`[3, 3]`
answers 9, not 0), returning to the
ground for a free extra large jump
(forbidden), and starting on the
smallest block: the ground jump is
then tiny and the largest block is
wasted mid-sequence, where both its
jumps are capped by its neighbours.
Starting on the largest block makes
the ground jump the longest possible
and sets up alternating extremes.
Duplicates are ordinary blocks:
`[1, 1, 1, 100]` answers 19801, the
same as `[1, 100]`, because the extra
height-1 blocks are jumped between at
zero cost.

## Approaches

The star arm sorts a copy ascending
and walks two pointers inward,
alternating the largest remaining
block with the smallest, starting with
the largest. Every jump then spans
nearly the whole remaining range,
which is what squared differences
reward. The Solution arm sums the
same order in closed form with no
sequence state: the ground-to-largest
jump plus, for each `k`, the jump
from the k-th largest `a[n-1-k]` down
to the k-th smallest `a[k]` and the
jump back up from `a[k]` to the next
largest `a[n-2-k]`, each term
included only while its endpoints are
still unused (`2k < n-1` and
`2k < n-2` respectively -- the second
guard is what stops the middle
element of an odd-length array, or
the last small element of an
even-length one, being jumped to
twice). The brute arm extracts
extremes naively with no sort: it
keeps the remaining blocks in a `Vec`,
linearly scans for the largest
(even steps) or smallest (odd steps)
remaining block, removes it, and adds
the squared jump. The differential
oracle is an exact subset DP over
(visited mask, last block)
maximising the squared-jump total
from the ground -- the definition of
the optimum with no greedy order
assumed, which is what verifies the
alternating-extremes greedy itself on
small cases.

| file | mechanism |
|---|---|
| `maximum_calories_burnt_from_jumps.kara` ★ | sort a copy, two pointers alternating largest/smallest remaining from the ground; `O(n log n)` |
| `maximum_calories_burnt_from_jumps_solution.kara` | paired-extremes transition formula over the sorted copy, no sequence state; `O(n log n)` time, `O(n)` space |
| `maximum_calories_burnt_from_jumps_brute.kara` | naive extreme extraction: linear scan and `remove` on the unsorted pool; `O(n^2)` |
| `differential.kara` | three arms against an exact subset-DP optimum oracle; structured cases, every array of length <= 7 over {1, 2, 5}, every array of length <= 8 over {1, 4}, 200 big cases, 1000 random cases, scale cases |

Idiomatic probing notes.
`heights.clone()`, `a.sort()`, a bool
toggle with `not`, `rest.remove(idx)`
returning the removed element, and
`1 << n` mask sizing in the oracle
were probed with `karac check` and
runs and work as written. The kata
needed no workaround
(classification: none).

Mend probing notes. There is no
`karac mend` subcommand in this karac
(kara-wt-bugs-a, checked `--help`
2027-01-01); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
in `/tmp` with likely user mistakes
introduced. Three probes were run.
(1) Python-style `heights.sorted()`
for the sorted copy: this checks and
runs byte-identical as written -- the
only diagnostic is a W0301
`unused_mut` lint warning on the
now-unneeded `mut`, and `karac fix`
applies that lint fix. (2) Python
power, `total += diff ** 2`:
`error[E0001]: '**' is Python's power
operator: Kara has none, and raises a
number to a power with 'x.pow(n)'`,
with a machine-applicable fix to
`diff.pow(2)`; `karac fix` applies it
and the fixed copy checks and runs
byte-identical. (3) Python length,
`len(a) - 1`: `error[E0100]:
undefined name 'len': 'len' is a
method: 'v.len()'`, with a
machine-applicable fix to
`a.len() - 1`; `karac fix` applies it
and the fixed copy checks and runs
byte-identical. All three mistakes
are either accepted or diagnosed
with the exact checking spelling and
a fix that lands it, so there are no
gap candidates. Gaps filed: none;
duplicate: none found in the prepared
kata-gap rows (checked 2027-01-01);
unfiled: none.

All three arms print the same 3
lines: the structured cases `181 38 9
1 100 5 5 19801 25 14 30 43
39998800014 49 19801 225 0 1764 55`,
a big case of 200 generated arrays
(n = 60, heights in 1..100000; LCG
seed 3730; answers range
15080272313..26891465761) (`big case:
checksum 443682444`), and 1000 random
cases (n in 1..10, heights in
1..1000, seed fresh; 305 cases have
n >= 8) (`1000 random cases: checksum
451690404`). The checksum fold is
`((check * 131 + ans) % 1000000007 +
1000000007) % 1000000007`, so every
language agrees.
`maximum_calories_burnt_from_jumps.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the exact subset-DP oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | `max^2 <= answer <= n * max^2`, and the answer is invariant under reversing the input |
| P6 | the mirror examples and structured cases: 181, 38, 9, 1, 100, 5, 5, 19801, 25, 14, 30, 43, 39998800014, 49, 19801, 225, 0, 1764, 55 |
| P7 | every array of length <= 7 over {1, 2, 5} and every array of length <= 8 over {1, 4}, greedy against the exact optimum |
| P8 | the 200 big cases fold to 443682444, answers ranging 15080272313..26891465761 (arms agree; no oracle at n = 60) |
| P9 | the 1000 random cases fold to 451690404 |
| P10 | 305 of the random cases have n >= 8 |
| P11 | the star arm is deterministic |
| P12-P15 | scale: 50000 blocks of height 1 and 50000 of height 100000 answer 999980000299999 (star and Solution), 1000 of each answer 19999600201999 (brute), and the oracle on `[100000, 1, 99999, 2]` answers 39998800014 |

All 35,483 checks pass: `1000 cases:
checksum 451690404, 35483 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 5000
cases generated in the loop, each 128
block heights in 1..100000, LCG
seeded 3730 continuing across cases;
generation is inside the timed
region. Every implementation prints
`5000 cases: checksum 382212680`,
verified on Kara (`karac check` and
`karac run`), Rust (with and without
overflow checks), C and Python.
`bench.sh` is generated by
`scripts/new-bench.sh`; Go untested,
no Go toolchain here.

BENCHTAB

Measured whole-process medians 2027-01-01 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.4-3.5, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 22 ms |
| Rust (`rustc -O`) | 20 ms |
| Rust (`rustc -O`, overflow-checks) | 28 ms |
| C (`clang -O3`) | 88 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.79 s |
