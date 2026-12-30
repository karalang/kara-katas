# 3702. Longest Subsequence With Non-Zero Bitwise XOR

You are given an integer array `nums`.
Return the length of the longest
**subsequence** of `nums` whose bitwise
XOR is non-zero. If no such subsequence
exists, return `0`.

```
nums = [1, 2, 3] -> 2
nums = [2, 3, 4] -> 3
```

In the first example the whole array
XORs to `1 ^ 2 ^ 3 = 0`, so one element
must go, and any two of them XOR to a
non-zero value. In the second the whole
array XORs to `2 ^ 3 ^ 4 = 5`, so all
three elements can be taken.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are
`1 <= n <= 10^5` and
`0 <= nums[i] <= 10^9`. Each arm is
`fn longest_subsequence(nums: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.longest_subsequence`; the brute
arm as `longest_subsequence_brute`). The
arms also answer outside the constraints:
the empty array is `0`.

Only two lengths can ever win. If the XOR
of the whole array is non-zero, the whole
array is itself a valid subsequence and
nothing is longer, so the answer is `n`.
If the whole array XORs to `0`, length
`n` is ruled out -- but dropping any
single non-zero element `x` leaves a
subsequence XORing to `x` itself, because
the rest XOR to the total XOR `x`, which
is `x`; so `n - 1` is achieved whenever a
non-zero element exists. The trap is
dropping a zero instead: that leaves the
XOR at `0`, which is why `[5, 0, 5]`
answers `2` only by dropping a `5`. A
second trap is the all-zero array: every
subsequence XORs to `0`, so the answer is
`0`, not `n - 1` -- the `n - 1` formula
needs a non-zero element to drop. A lone
non-zero element is the first case
(total XOR non-zero, answer `1`); a lone
zero is the all-zero case (answer `0`).

## Approaches

The star arm folds the array to its total
XOR with `nums.iter().fold` and tests for
any non-zero element with
`nums.iter().any`, then answers `n`,
`n - 1` or `0` by the case split above.
The Solution arm is the template shape:
one explicit scan accumulating the total
XOR while counting the zeros, answering
`0` when the zero count equals `n`
(which also covers the empty array), `n`
when the total is non-zero, and `n - 1`
otherwise. The brute arm transcribes the
definition with no shortcut: it enumerates
every non-empty subset by bit mask,
reusing the mask with its lowest set bit
cleared (`xors[mask] = xors[prev] ^
nums[bit]`, `counts[mask] = counts[prev]
+ 1`), and keeps the largest population
count whose XOR is non-zero -- `O(2^n)`,
which is exactly why it cannot answer
`n = 10^5`. The differential checks all
three against an independent oracle that
tries the candidates in length order,
recomputing each XOR literally element by
element: first the full array, then the
array with each single element removed in
turn, answering `n`, `n - 1` or `0` by the
first candidate whose literal XOR is
non-zero.

| file | mechanism |
|---|---|
| `longest_nonzero_xor.kara` ★ | fold the array to its total XOR and test for any non-zero element; answer `n` if the total is non-zero, `n - 1` if a non-zero element can be dropped, else `0`; `O(n)` time, `O(1)` extra space |
| `longest_nonzero_xor_solution.kara` | the Solution template's arm: one explicit scan accumulating the total XOR while counting zeros; all-zero (or empty) answers `0`, non-zero total answers `n`, otherwise `n - 1`; `O(n)` time, `O(1)` extra space |
| `longest_nonzero_xor_brute.kara` | enumerate every subset by bit mask with lowbit DP (`xors`/`counts` tables indexed by mask), keeping the largest count with non-zero XOR; `O(2^n)` time and space |
| `differential.kara` | the three arms against an independent literal-removal oracle, eighteen properties in all, the structured harness cases, degenerate and out-of-constraint inputs, an exhaustive sweep of lengths 0..5 over values 0..3, the 200 big cases, constraint-scale cases at `n = 100000` (star and Solution only), and the 1000 random cases |

Idiomatic probing notes.
`nums.iter().fold(0, |acc, x| acc ^ *x)`,
`nums.iter().any(|x| *x != 0)`, a
`struct Solution {}` with
`impl Solution`, `Vec.filled(size, 0)`
tables indexed by mask, bit tests
`(mask >> bit) & 1`, shifts `1 << bit`
and `1 << n`, a `Vec[Vec[i64]]` of
harness cases, `shown.join(" ")`, and
`Vec.filled(100000, 1)` at constraint
scale in the differential were all probed
with `karac check` and runs and work as
written. No gaps (classification: none).

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (2, 3) plus extras, in
order: the empty array, answering 0; a
lone 0, answering 0, and a lone 1,
answering 1; `[0, 0]`, answering 0;
`[0, 5]`, answering 2; `[5, 5]`,
answering 1; `[5, 0, 5]`, answering 2;
`[1, 1, 1]`, answering 3; `[1, 2, 3, 4]`,
answering 4; `[7, 7, 7, 7]`, answering 3;
a lone `10^9`, answering 1, and two
copies of `10^9`, answering 1;
`[0, 0, 9, 0]`, answering 4; `[8, 9, 10]`,
answering 3; `[3, 3, 3]`, answering 3;
five copies of 2, answering 5; `[0, 1]`,
answering 2; and `[10, 20, 30, 40]`,
answering 4: `2 3 0 0 1 0 2 1 2 3 4 3 1 1
4 3 3 5 2 4`; a big case folding the
answers over 200 cases from the LCG (seed
`3702`, each of length 16 with values
`draw % 16`; 183 answer the full 16 and
17 answer 15) (`big case: checksum
578780903`); and 1000 random cases from
the LCG (seed `3702` fresh: length
uniform in 1..12, values uniform in
0..15; 72 cases have length 1, 68 have
length 12, 5 are all zero and answer 0,
944 answer the full length and 51 answer
one less) (`1000 random cases: checksum
552074103`). Every checksum folds an
answer as `check = (check * 131 + got) %
1000000007`. `longest_nonzero_xor.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and one independent oracle.
The oracle shares no mechanism with any
arm: it never folds the whole array into
a decision, never counts zeros and never
enumerates subsets. It tries the full
array first, recomputing its XOR
literally element by element, then the
array with each single element removed in
turn, recomputing each remainder's XOR
literally, and answers `n`, `n - 1` or
`0` according to the first candidate
whose XOR is non-zero. Cases are 1000
random cases from the LCG (seed `3702`,
the same generation as the harness), the
200 big harness cases, the structured
harness cases, degenerate and
out-of-constraint inputs, an exhaustive
sweep of every array of length 0..5 over
the values 0..3 (1365 arrays, star arm
against the oracle), and constraint-scale
cases where only the star and Solution
arms run: 100000 copies of 1 answering
99999 on both, 99999 copies of 1
answering 99999, and 100000 zeros
answering 0 (the brute arm would
enumerate `2^100000` masks there).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is a subsequence length, between 0 and `n` |
| P6 | the two examples, 2 and 3, on the star arm |
| P7 | the structured harness cases, all arms against the oracle |
| P8 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P9 | all-zero arrays of lengths 0..8 answer 0; one non-zero element among zeros answers the full length |
| P10 | exhaustive sweep, lengths 0..5 over values 0..3 (1365 arrays): star arm agrees with the oracle |
| P11 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P12 | reversing the array changes nothing |
| P13 | the star arm is deterministic |
| P14 | the characterisation: answer `n` exactly when the total XOR is non-zero, `0` exactly when every element is zero, `n - 1` otherwise |
| P15 | each generated case is in the valid domain |
| P16 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P17 | length-1, length-12, zero-answer, full-length and one-less inputs all actually occur among the random cases (72, 68, 5, 944 and 51) |
| P18 | constraint scale: 100000 copies of 1 answer 99999 on the star and Solution arms, 99999 copies answer 99999, 100000 zeros answer 0 |

All 13,536 checks pass: `1000 cases:
checksum 552074103, 13536 checks over 3
arms: 0 failures`. The checksum folds
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop. The LCG seeded
`3702` (`state = (state * 1103515245 +
12345) % 2147483648`, `draw = state /
65536`) continues across cases, and each
case builds an array of length 1000 with
values `draw * 30000`, below the `10^9`
ceiling since `draw < 32768`. Each case
runs the star arm -- fold to the total
XOR, test for any non-zero element,
answer 1000, 999 or 0 -- and generation
is inside the timed region for every
implementation. The sink folds each
answer with `fold(check, ans)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`. Every implementation prints
`20000 cases: checksum 687150283`; that
sink was verified on the Kara bench
source (`karac check` and
`karac __mir-run`), the Rust mirror
(`rustc -O`), the C mirror (`clang -O3`)
and the Python mirror. The Kara bench
binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror
is untested, no Go toolchain in this
environment.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 69 ms |
| Rust (`rustc -O`) | 72 ms |
| Rust (`rustc -O`, overflow-checks) | 71 ms |
| C (`clang -O3`) | 40 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 6.35 s |
