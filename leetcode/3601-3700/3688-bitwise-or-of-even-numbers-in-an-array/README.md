# 3688. Bitwise OR of Even Numbers in an Array

You are given an integer array `nums`. Return
the bitwise OR of all the even numbers in
`nums`, or `0` if there are no even numbers.

```
nums = [1, 2, 3, 4, 5, 6] -> 6
nums = [7, 9, 11] -> 0
nums = [1, 8, 16] -> 24
```

In the first example the even numbers are 2, 4
and 6, and `2 | 4 | 6 = 6`. In the second
there are no even numbers, so the answer is
0. In the third the evens are 8 and 16, and
`8 | 16 = 24`.

This is a public (Easy) problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are `1 <=
nums.length <= 100` and `1 <= nums[i] <= 100`.
Each arm is `fn even_or(nums: ref Vec[i64]) ->
i64` (the solution arm as `Solution.even_or`;
the brute arm as `even_or_brute`). The arms
also answer the empty array, outside the
constraints, with 0.

There is nothing to optimize: bitwise OR is
associative and commutative with identity 0,
so the answer is just every even element OR-ed
together, in any order, duplicates counting
once since OR-ing a value twice changes
nothing. The only trap is the all-odd case,
and it needs no special handling -- folding
from the identity 0 over an empty selection of
evens already gives the required 0. Since
values are at most 100 and even, the answer is
always even and below 128, with 126 (every bit
but bit 0) the largest possible.

## Approaches

The star arm is the definition as an iterator
pipeline: `nums.iter().filter(|x| *x % 2 == 0)`
keeps the evens and `.fold(0, |acc, x| acc |
*x)` ORs them into an accumulator starting at
the identity. The Solution arm spells the same
pass out as a loop: `ans` starts at 0 and each
even element is folded in with `ans |= *x`.
The brute arm maintains no accumulator at all:
it recurses over the array by index, answering
0 past the end and otherwise OR-ing `nums[i]`
into the answer for the rest exactly when
`nums[i]` is even. The differential checks all
three against an independent oracle that never
ORs a whole value: for each bit position it
scans for any even number carrying that bit
and adds `1 << bit` to the answer exactly when
one exists, building the result bit by bit.

| file | mechanism |
|---|---|
| `even_or.kara` ★ | `nums.iter().filter(\|x\| *x % 2 == 0).fold(0, \|acc, x\| acc \| *x)`; `O(n)` time, `O(1)` extra space |
| `even_or_solution.kara` | the Solution template's arm: one explicit loop, `ans \|= *x` for each even `*x`, starting from `ans = 0`; `O(n)` time, `O(1)` extra space |
| `even_or_brute.kara` | literal recursion by index: 0 past the end, otherwise the rest's answer with `nums[i]` OR-ed in iff it is even; `O(n)` time, `O(n)` call-stack space |
| `differential.kara` | the three arms against an independent oracle (per-bit existence scan building the answer bit by bit -- no filter-fold, no accumulator loop, no recursion), twenty-five properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `nums.iter().filter(|x|
*x % 2 == 0).fold(0, |acc, x| acc | *x)` in the
star arm, the plain `nums.iter()` scan with
`ans |= *x` in the Solution arm, the
index-carrying recursive helper over a `ref
Vec[i64]` in the brute arm, and `(*x >> bit) &
1`, `1 << bit`, `nums.clone()` and
`nums.iter().fold(0, |acc, x| acc | *x)` in the
differential were all probed with `karac check`
and runs and work as written. One gap: there is
no `is_even()` method on `i64` -- `8.is_even()`
is error E0236, "no method 'is_even' on type
'i64'" -- so every arm spells evenness as the
modulo test `x % 2 == 0` (classification:
stdlib surface, worked around with the modulo
test; no other gaps).

All three arms print the same 3 lines. The first
line is the three examples plus extras,
separated by ` | `: the examples `[1, 2, 3, 4,
5, 6]`, `[7, 9, 11]` and `[1, 8, 16]`; the empty
array; a lone even 2 and a lone odd 1; a lone 0;
the constraint ceiling 100 alone and after a 99;
the powers 2, 4, 8, 16, 32, 64; 64 and 32; three
6s; five odds; 10 and 12; 90 with an odd 85; 96
and 80; 50, 51, 52; and 98 with a 99: `6 | 0 |
24 | 0 | 2 | 0 | 0 | 100 | 100 | 126 | 96 | 6 |
0 | 14 | 90 | 112 | 54 | 98`; a big case of 200
deterministic cases, case `t` of length `1 + t %
100` (reaching the constraint ceiling) with
element `i` equal to `1 + (37 * t + 53 * i) %
100`, spanning the full `1..100` constraint range
(`big case: checksum 31998799`); and 1000 random
cases from the LCG (seed `3688`: length uniform
in `1..20`, each element uniform in `1..100`, so
57 cases have no even number, 56 are all even,
54 are singletons, 776 answers have bit 6 set,
554 answers are the full 126, and 405 cases
contain a duplicate) (`1000 random cases:
checksum 911148861`). Every checksum folds each
answer `x` as `check = (check * 131 + x) %
1000000007`. `even_or.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it never ORs
a whole value into an accumulator, but builds
the answer bit by bit -- for each bit position
from 0 to 30 it scans the array for any even
number with that bit set and adds `1 << bit`
exactly when one exists -- so no filter-fold as
in the star arm, no accumulator loop as in the
Solution arm, and no recursion as in the brute
arm. Cases are 1000 random cases from the LCG
(seed `3688`, the same generation as the
harness), the 200 deterministic big cases, the
structured harness cases, and degenerate and
out-of-constraint inputs (the empty array, 0, the
100 ceiling, and values past it up to `2^30`).
The checksum folds each oracle answer as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the answer is even |
| P7 | the answer is within the bits values up to 100 can set (`0 <= ans < 128`, bit 0 clear) |
| P8 | every even element's bits are all present in the answer |
| P9 | every bit set in the answer is witnessed by some even element |
| P10 | the answer is 0 exactly when there is no even element |
| P11 | reversing the input changes nothing |
| P12 | appending an odd number changes nothing |
| P13 | appending an even number ORs exactly its bits in |
| P14 | duplicating the whole input changes nothing |
| P15 | dropping the odd numbers changes nothing |
| P16 | the odd numbers alone answer 0 |
| P17 | doubling every value answers twice the OR of everything |
| P18 | the answer's bits are a subset of the OR of everything, and with the odds' OR they rebuild it |
| P19 | the star arm is deterministic |
| P20 | each generated case is in the valid domain |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | no-even, all-even, singleton, bit-6, full-126 and duplicate inputs all actually occur among the random cases (57, 56, 54, 776, 554 and 405) |

All 19,693 checks pass: `1000 cases: checksum
911148861, 19693 checks over 3 arms: 0
failures`. The checksum folds each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop. The LCG seeded `3688`
(`state = (state * 1103515245 + 12345) %
2147483648`) continues across cases, and each
case is 100 elements -- the constraint ceiling
-- each element `state % 100 + 1` after one LCG
step, so values span `1..100`. Each case ORs its
even elements together (filter, then fold from
0); generation is inside the timed region for
every implementation. The sink folds every answer
`x` as `check = (check * 131 + x) % 1000000007`.
Every implementation prints `20000 cases:
checksum 992580942`; that sink was verified on
the Kara bench source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc -O`, with
and without overflow checks, iterator
filter/fold), the C mirror (`clang -O3`, explicit
loop over a stack array) and the Python mirror.
The Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac build
--release`); the Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1-2.8, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 13 ms |
| Rust (`rustc -O`) | 14 ms |
| Rust (`rustc -O`, overflow-checks) | 15 ms |
| C (`clang -O3`) | 8 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.87 s |
