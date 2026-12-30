# 3701. Compute Alternating Sum

You are given an array `nums`. The
**alternating sum** of `nums` is `nums[0] -
nums[1] + nums[2] - nums[3] + ...`. Return
the alternating sum of `nums`.

```
nums = [1, 3, 5, 7] -> -4
nums = [100] -> 100
```

In the first example `1 - 3 + 5 - 7 = -4`.
In the second the single element is its own
alternating sum.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are `1 <=
n <= 100` and `1 <= nums[i] <= 100`. Each
arm is `fn alternating_sum(nums: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.alternating_sum`; the brute arm as
`alternating_sum_brute`). The arms also
answer outside the constraints: the empty
array is `0`.

The sign of an element is decided by its
index alone, never by its value, so the
whole problem is keeping the parity
straight. Two consequences shape the arms
and the differential: appending an equal
pair `[v, v]` never changes the answer,
because the pair lands in opposite parities
whatever the current length, and reversing
the array keeps the answer at odd length but
negates it at even length, because reversal
flips every index's parity exactly when the
length is even. The bounds are generous: at
most 50 elements carry each sign and each is
at most 100, so the answer lies in `[-5000,
5000]` and no arm needs anything wider than
`i64`. The trap, such as it is, is the
unpaired last element at odd length: it
keeps its positive sign, so `[5, 5, 5]`
answers `5`, not `0`.

## Approaches

The star arm is the definition as one
iterator chain: `enumerate` pairs each value
with its index, `map` signs it by the
index's parity, and `sum` folds the signed
values -- no sign variable is carried and no
index is advanced by hand. The Solution arm
splits the array into its two parity piles:
a step-2 walk from index 0 totals the even-
indexed values, a step-2 walk from index 1
totals the odd-indexed values, and the
answer is the difference of the piles; no
element is ever signed individually. The
brute arm consumes the array one `(+, -)`
pair at a time by recursion: at index `i` it
answers `nums[i] - nums[i + 1]` plus the
recursion from `i + 2`, an unpaired last
element answers itself, and running off the
end answers `0`, so an element's sign is
decided by which slot of its pair it lands
in. The differential checks all three
against an oracle that totals every element
and answers `total - 2 * odd`, where `odd`
is the sum of the odd-indexed elements -- an
algebraic rearrangement sharing no mechanism
with any arm.

| file | mechanism |
|---|---|
| `alternating_sum.kara` ★ | one iterator chain: `nums.iter().enumerate().map(|(i, x)| if i % 2 == 0 { *x } else { -*x }).sum()`; `O(n)` time, `O(1)` extra space |
| `alternating_sum_solution.kara` | the Solution template's arm: two parity piles by step-2 walks from indices 0 and 1, answer `even - odd`; `O(n)` time, `O(1)` extra space |
| `alternating_sum_brute.kara` | recursion over pairs: `nums[i] - nums[i + 1]` plus the recursion from `i + 2`, unpaired last element answers itself; `O(n)` time, `O(n)` call stack |
| `differential.kara` | the three arms against an independent `total - 2 * odd` oracle, twenty-two properties in all, the structured harness cases, degenerate and out-of-constraint inputs, constraint-scale cases, the 200 big cases and the 1000 random cases with metamorphic properties |

Idiomatic probing notes.
`nums.iter().enumerate().map(|(i, x)| if i %
2 == 0 { *x } else { -*x }).sum()` on a `ref
Vec[i64]`, a `Vec[Vec[i64]]` of literal
harness cases (including an empty inner
array) passed element-wise to a `ref`
parameter, `shown.join(" ")`, a `struct
Solution {}` with `impl Solution`, step-2
`while` loops bounded by `nums.len()`,
recursion forwarding a `ref Vec[i64]`
parameter, and building transformed copies
by push loops in the differential were all
probed with `karac check` and runs and work
as written. No gaps (classification: none).

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (-4, 100) plus extras, in
order: `[1]` answering 1; the equal pair
`[1, 1]` answering 0; `[2, 1]` answering 1
and `[1, 2]` answering -1, so order matters;
`[5, 5, 5]` answering 5, the last unpaired
element surviving; `[10, 1, 10, 1, 10]`
answering 28; four 100s answering 0; `[1,
100]` answering -99 and `[100, 1]` answering
99, the value ceiling in both parities; the
rising `[1, 2, 3, 4, 5]` and the falling
`[5, 4, 3, 2, 1]` both answering 3; six 7s
answering 0; the empty array answering 0,
out of constraint; `[42, 42, 42]` answering
42; five 1s answering 1; and `[99, 1, 99, 1,
99, 1]` answering 294: `-4 100 1 0 1 -1 5 28
0 -99 99 3 3 0 0 42 1 294`; a big case
folding the answers over 200 cases from the
LCG (seed `3701`, each of length 100, the
length ceiling, values uniform in 1..100)
(`big case: checksum 34263123`); and 1000
random cases from the LCG (seed `3701`
fresh: length uniform in 1..12, values
uniform in 1..20) (`1000 random cases:
checksum 308945340`). Every checksum folds
an answer as `fold(check, ans + 10000)`,
where `fold(check, v) = (check * 131 + v) %
1000000007`; the shift keeps every folded
value positive, since no answer here is
below -5000. `alternating_sum.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and one independent oracle. The
oracle shares no mechanism with any arm: it
totals every element, totals the odd-indexed
elements in a step-2 walk, and answers
`total - 2 * odd` -- no signed stream, no
even pile, no pairing recursion. Cases are
1000 random cases from the LCG (seed `3701`,
the same generation as the harness), the 200
big harness cases, the structured harness
cases, degenerate and out-of-constraint
inputs, and constraint-scale cases run on
every arm: 100 copies of 100 answering 0,
100 alternating 100/1 answering 4950, 99
copies of 1 answering 1 and 100 copies of 1
answering 0. The random cases also carry
metamorphic properties (appended equal pair,
doubling, shifting, tail, reversal).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is bounded by the total of the values |
| P6 | the two examples, -4 and 100, on the star arm |
| P7 | a singleton answers itself (values sampled across 1..100) |
| P8 | a pair answers first minus second (sampled pairs) |
| P9 | the empty array answers 0 on every arm |
| P10 | appending an equal pair `[7, 7]` never changes the answer |
| P11 | doubling every value doubles the answer |
| P12 | shifting every value by 3 moves the answer by 3 exactly at odd length |
| P13 | the answer is `nums[0]` minus the tail's answer |
| P14 | reversing keeps the answer at odd length and negates it at even length |
| P15 | the star arm is deterministic |
| P16 | each generated case is in the valid domain |
| P17 | the structured harness cases, all arms against the oracle |
| P18 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P19 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P20 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P21 | length-1, length-12, negative, zero and odd-length inputs all actually occur among the random cases (61, 84, 352, 25 and 500) |
| P22 | constraint scale: 100 copies of 100 answer 0, 100 alternating 100/1 answer 4950, 99 copies of 1 answer 1, 100 copies of 1 answer 0, on every arm |

All 13,182 checks pass: `1000 cases:
checksum 308945340, 13182 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 5000 cases
generated in the loop. The LCG seeded `3701`
(`state = (state * 1103515245 + 12345) %
2147483648`, `draw = state / 65536`)
continues across cases, and each case is
1000 values, each `draw % 100 + 1`, uniform
in 1..100. Each case runs the
enumerate/map/sum chain over its 1000
values, and generation is inside the timed
region for every implementation. The sink
folds each answer with `fold(check, ans +
100000)`, where `fold(check, v) = (check *
131 + v) % 1000000007`. Every implementation
prints `5000 cases: checksum 74116271`; that
sink was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror. The Go
mirror is untested, no Go toolchain in this
environment. The Kara bench binary is built
and measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds
with `karac build --release`).

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 20 ms |
| Rust (`rustc -O`) | 20 ms |
| Rust (`rustc -O`, overflow-checks) | 22 ms |
| C (`clang -O3`) | 18 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.94 s |
