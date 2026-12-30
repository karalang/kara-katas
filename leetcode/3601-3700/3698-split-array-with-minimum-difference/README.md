# 3698. Split Array With Minimum Difference

You are given an integer array `nums`.
Split the array into **exactly** two
subarrays, `left` and `right`, such that
`left` is **strictly increasing** and
`right` is **strictly decreasing**. Return
the **minimum possible absolute difference**
between the sums of `left` and `right`. If
no valid split exists, return `-1`.

The statement, examples and constraints
below are as reported by public secondary
sources, which agree with each other; no
premium lock was indicated for this problem
in those sources. If the real constraints
differ, the arms still answer the literal
question on any input.

```
nums = [1, 3, 2] -> 2
nums = [1, 2, 4, 3] -> 4
nums = [3, 1, 2] -> -1
```

In the first example both splits are valid:
`[1] | [3, 2]` differs by `4` and
`[1, 3] | [2]` by `2`. In the second the
valid splits are `[1, 2] | [4, 3]` and
`[1, 2, 4] | [3]`, both differing by `4`.
In the third no split works: `[3] | [1, 2]`
has a rising right side and `[3, 1] | [2]`
a falling left side.

Constraints: `2 <= nums.length <= 10^5`,
`1 <= nums[i] <= 10^5`. The total can reach
`10^10`, so the answer is `i64`, not `i32`.

Each arm is
`fn split_array(nums: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.split_array`; the brute arm as
`split_array_brute`). The arms also answer
the empty array and a singleton, outside the
constraints, with `-1`, and zero or negative
values by the same comparisons and sums.

The valid splits are few. A left side of
length `len` is strictly increasing exactly
when `len` does not pass the first non-rise,
and a right side starting at `s` is strictly
decreasing exactly when `s` is not before
the last non-fall, so the valid left lengths
form one interval -- and it holds at most
two lengths: lengths `len` and `len + 2`
would force `nums[len] < nums[len + 1]` from
the longer left side and
`nums[len] > nums[len + 1]` from the shorter
split's right side. When two splits are
valid they are adjacent, the peak element
assigned to one side or the other. Two traps
follow. A singleton side is trivially
monotone, so every pair splits validly, even
`[2, 2]`, answering `0`; but an equal
adjacent pair inside a side poisons it, so
`[1, 1, 1]` answers `-1` while the twin
peaks `[1, 3, 3, 1]` answer `0`, the equal
pair straddling the split. And the answer
has the total's parity, being
`|total - 2*pref|` for some prefix, so a
zero answer needs an even total split
exactly in half.

## Approaches

The star arm walks the rising run from the
start for the largest feasible left length
and the falling run from the end for the
smallest feasible right start, clamps the
interval between them to `[1, n - 1]`, and
prices its at most two candidates from the
total and a prefix sum. The Solution arm is
the canonical editorial mechanism: prefix
sums price every split, a flag array marks
strictly increasing prefixes, another marks
strictly decreasing suffixes, and every
split passing both flags competes. The brute
arm transcribes the definition: every split
point has both sides checked pair by pair
and summed element by element. The
differential checks all three against an
independent oracle that enumerates peak
positions (single or equal twins), derives
the candidate splits around each peak,
prices them by literal side sums, and takes
the smallest sorted difference.

| file | mechanism |
|---|---|
| `split_array.kara` ★ | run bounds: rising run from the start and falling run from the end bound the valid left lengths to an interval of at most two, priced as `\|total - 2*pref\|`; `O(n)` time, `O(1)` extra space |
| `split_array_solution.kara` | the Solution template's arm: prefix sums (via `iter().scan`) plus strictly-increasing-prefix and strictly-decreasing-suffix flag arrays (`Vec.filled`), every split passing both flags priced in `O(1)`; `O(n)` time and space |
| `split_array_brute.kara` | every split point, both sides checked adjacent-pair by adjacent-pair and summed literally; `O(n^2)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (peak enumeration, single and twin, candidate splits priced by literal sums and sorted -- no run bounds, no prefix sums or flags, no per-split pair checking), twenty-six properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, large inputs at the `10^5` ceiling, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes.
`nums.iter().sum()`, a slice sum
`nums[0..lo].iter().sum()`, `x.abs()`,
`a.min(b)` / `a.max(b)`, `nums.first()` /
`nums.last()` returning `Some(v)`,
`nums.contains(v)`,
`nums.iter().enumerate()`, `zip` with
`skip(1)`, `take_while(...).count()`,
`(0..n).position(...)`, `Vec.filled(n, true)`,
`v.sort()`, `i64.MAX`, and the inclusive
range `lo + 1..=hi` were all probed with
`karac check` and runs and work as written.
Three gaps. `nums.windows(2)` materializes a
`Vec[Vec[i64]]` and needs `.into_iter()`
before `.all(...)` -- without it, error
`E0236`, "iterator adaptors/terminals require
an explicit `.into_iter()`" (classification:
iterator surface; the materialized windows
also make it the wrong tool for a per-split
check). A `Range` has `position` but no
`rposition` (`E0236`, "no method `rposition`
on type `Range`"), so the falling run is
walked with a manual reverse `while` loop
(classification: missing iterator terminal;
the manual loop is the natural spelling, not
a contortion). And `iter().scan`'s closure
must return `Option[(state, out)]`, not a
plain value (`E0200`) -- the Solution arm's
prefix sums spell it
`|acc, x| { let s = acc + x; Some((s, s)) }`
(classification: iterator API surface). A
`[true; n]` literal builds an `Array`, not a
`Vec`, and is rejected with a pointer at
`Vec.filled`, which the Solution arm uses.
No other gaps.

All three arms print the same 3 lines. The
first line is the three examples plus
extras, answers space-separated: the
examples `[1, 3, 2]`, `[1, 2, 4, 3]` and
`[3, 1, 2]`; the empty array; a singleton;
pairs `[2, 1]`, `[1, 2]` and `[2, 2]`;
`[1, 1, 1]`; strictly decreasing
`[3, 2, 1]` and strictly increasing
`[1, 2, 3]`; `[1, 4, 6, 3, 1]`; `[2, 5, 1, 3]`;
twin peaks `[1, 3, 3, 1]`; `[1, 3, 2, 2]`;
`[2, 2, 1]`; `[1, 2, 2, 1]`; monotone runs
of five both ways; the symmetric mountain
`[1, 2, 3, 2, 1]`; valleys `[10, 1, 2]` and
`[2, 1, 2]`; `[100000, 1]`, at the value
ceiling; `[1, 10000000000, 1]`, past `i32`;
`[0, 0]`; `[-5, -1, -3]`; `[4, 4, 4, 4]`;
`[1, 5, 4, 3, 2]`; `[2, 3, 4, 3, 2, 1]`; and
`[7, 7, 6, 5]`:
`2 4 -1 -1 -1 1 1 0 -1 0 0 5 -1 0 -1 1 0 5 5
3 -1 -1 99999 10000000000 0 1 -1 3 3 11`;
a big case of 200 mountain arrays of length
200, peak in the middle third chosen by the
LCG (seed `3698`), rising by 3 plus a jitter
bit to the peak and falling the same way, so
exactly the two splits around the peak are
valid (`big case: checksum 370004722`); and
1000 random cases from the LCG (seed `3698`,
fresh: length uniform in `2..12`, values
uniform in `1..6`, so 831 answer `-1`, 169
are valid -- 126 with exactly one valid
split, 43 with two -- 18 answer `0`, 87 are
pairs, 595 contain an equal adjacent pair,
40 are strictly increasing, 58 strictly
decreasing, and 94 have length 12) (`1000
random cases: checksum 77374740`). Every
checksum folds each answer + 1 with
`fold(check, v)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`; the + 1 keeps the folded value
non-negative when the answer is `-1`.
`split_array.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it
enumerates peak positions -- a single index
the array rises to and falls from, or an
equal twin pair it rises to and falls from
-- derives the candidate splits around each
peak (peak to the right side, peak to the
left side, or twins straddling), prices each
by literal side sums, sorts the differences
and takes the smallest -- so no run-bound
interval as in the star arm, no prefix sums
or monotonicity flags as in the Solution
arm, and no per-split pair checking as in
the brute arm. Cases are 1000 random cases
from the LCG (seed `3698`, the same
generation as the harness), the 200 big
mountain cases, the structured harness
cases, degenerate and out-of-constraint
inputs (the empty array, a singleton, 100
equal values, strictly monotone arrays of
length 1000, a 999-length mountain, an equal
pair), and large deterministic inputs at the
`10^5` ceiling (all ones, strictly
increasing, strictly decreasing, and a
mountain; star against Solution there, the
oracle and brute being quadratic). The
checksum folds each oracle answer + 1 as in
the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the LeetCode examples |
| P6 | bounds and parity: a valid answer lies in `0..total` and has the total's parity |
| P7 | achievability: a valid answer is some literally valid split's difference; `-1` means no valid split |
| P8 | optimality, literally: no valid split beats the answer |
| P9 | at most two valid splits, and two are adjacent |
| P10 | a pair always splits, answering the absolute difference |
| P11 | a strictly monotone array answers its one end split's difference |
| P12 | the run-bound interval, recomputed: its size is the valid-split count, empty exactly when the answer is `-1` |
| P13 | scaling by 3 scales a valid answer, keeps `-1` |
| P14 | reversing the array changes nothing |
| P15 | shifting every value by 10 keeps validity and the valid-split count |
| P16 | the answer is `0` exactly when some valid split balances |
| P17 | `-1` exactly when no split is valid |
| P18 | the star arm is deterministic |
| P19 | each generated case is in the valid domain |
| P20 | with two valid splits, the element between them is a strict peak over its neighbours |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | invalid, one-split, two-split, zero-answer, pair, equal-adjacent, increasing, decreasing and length-12 inputs all actually occur among the random cases (831, 126, 43, 18, 87, 595, 40, 58 and 94) |
| P26 | large deterministic inputs at the `10^5` ceiling (all ones answering `-1`, monotone arrays answering 4999850000, a mountain), star against Solution |

All 19,732 checks pass: `1000 cases:
checksum 77374740, 19732 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer + 1 as in the harness.

## Benchmarks

The bench runs the ★ arm on 5000 cases
generated in the loop. The LCG seeded `3698`
(`state = (state * 1103515245 + 12345) %
2147483648`, `draw = state / 65536`)
continues across cases, and each case is a
mountain array of length 2000: the peak sits
in the middle third (chosen by a draw), the
array rises by 3 plus a jitter bit per step
to the peak and falls the same way after it,
so exactly the two splits around the peak
are valid (answers run from 0 to 1997351).
Each case walks the rising run from the
start and the falling run from the end to
bound the valid left lengths, sums the
array, and prices the at most two
candidates; generation is inside the timed
region for every implementation. The sink
folds each answer + 1 with `fold(check, v)`,
where `fold(check, v) = (check * 131 + v) %
1000000007`. Every implementation prints
`5000 cases: checksum 902624430`; that sink
was verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust
mirror (`rustc -O`, with and without overflow
checks), the C mirror (`clang -O3`) and the
Python mirror. The Kara bench binary is
built and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.3-2.6, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 52 ms |
| Rust (`rustc -O`) | 102 ms |
| Rust (`rustc -O`, overflow-checks) | 102 ms |
| C (`clang -O3`) | 48 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 4.29 s |
