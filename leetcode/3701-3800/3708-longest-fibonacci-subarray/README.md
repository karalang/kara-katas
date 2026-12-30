# 3708. Longest Fibonacci Subarray

Given an array `nums` of positive
integers, return the length of the
longest contiguous subarray in which
every element from the third onward
equals the sum of the two elements
before it. Subarrays of length 1 or 2
are always Fibonacci.

```
nums = [1, 1, 1, 1, 2, 3, 5, 1] -> 5
nums = [5, 2, 7, 9, 16] -> 5
nums = [1000000000, 1000000000,
        1000000000] -> 2
```

In the first example the longest
Fibonacci subarray is `[1, 1, 2, 3, 5]`
starting at index 2. In the second the
whole array works: `5 + 2 = 7`,
`2 + 7 = 9`, `7 + 9 = 16`. In the
third, the third element is not
`2 * 10^9`, so only a pair qualifies.

This is a public problem; the
statement, examples and constraints
here follow the LeetCode problem. The
constraints are `3 <= n <= 10^5` and
`1 <= nums[i] <= 10^9`. Each arm is
`fn longest_fibonacci_subarray(nums:
ref Vec[i64]) -> i64` (the solution arm
as `Solution.longest_fibonacci_subarray`;
the brute arm as
`longest_fibonacci_subarray_brute`).
The arms also answer outside the
constraints: the empty array is `0`, a
singleton is `1`, and zero or negative
values follow the same equality -- so
four zeros answer 4, since `0 = 0 + 0`.
There is no modulus; a sum of two
elements is at most `2 * 10^9` under
the constraints and fits `i64` easily.

The condition is local: whether
`nums[i]` extends a Fibonacci subarray
depends only on `nums[i - 1]` and
`nums[i - 2]`. The trap is the reset.
When the triple fails, the run does
not reset to 1 or 0 -- the pair
`(nums[i - 1], nums[i])` is always a
valid Fibonacci subarray of length 2,
and the next element can extend that
pair, which is exactly how the winning
run in the first example starts right
after a break. A second trap is
reading "Fibonacci" as the classic
sequence: any starting pair works, so
`[5, 2, 7, 9, 16]` and `[4, 7, 11, 18,
29]` are Fibonacci subarrays. And a
constant array only extends past 2
when the constant is 0, since
`c = c + c` forces `c = 0`.

## Approaches

The star arm makes one scan keeping
`cur`, the length of the longest
Fibonacci subarray ending at the
previous index: a matching triple
extends it by one, a failing triple
resets it to 2, and `best` tracks the
largest `cur` seen. The Solution arm
is the template shape, a DP table
`dp[i]` for the longest Fibonacci
subarray ending exactly at `i` --
`dp[0] = 1`, `dp[1] = 2`, and for
`i >= 2`, `dp[i] = dp[i - 1] + 1` on a
matching triple and 2 otherwise --
answering the largest entry. The brute
arm transcribes the definition
literally: enumerate every subarray by
start and end, test every element from
the third onward, keep the longest
length that passes, `O(n^3)` worst
case, which is exactly why it cannot
answer `n = 10^5`. The differential
checks all three against an independent
oracle that tries candidate lengths
from `n` down to 1 and returns the
first length with a passing window --
no rolling run, no DP table, no
maximum over all subarrays.

| file | mechanism |
|---|---|
| `longest_fibonacci_subarray.kara` ★ | one scan, rolling run length `cur` extending on a matching triple and resetting to 2 otherwise; `O(n)` time, `O(1)` extra space |
| `longest_fibonacci_subarray_solution.kara` | the Solution template's arm: DP table `dp[i]` of longest Fibonacci subarray ending at `i`; `O(n)` time and space |
| `longest_fibonacci_subarray_brute.kara` | enumerate every subarray by start and end, literal triple test inside; `O(n^3)` worst-case time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent length-descending oracle, twenty-two properties in all, the structured harness cases, degenerate and out-of-constraint inputs, an exhaustive sweep of every array of length 0..5 over values 0..3, the 200 big cases, constraint-scale cases at `n = 10^5` (star and Solution only), and the 1000 random cases |

Idiomatic probing notes. A
`Vec[Vec[i64]]` of harness cases,
`nums[i - 1] + nums[i - 2]` indexing in
a range loop, building cases by `push`,
`shown.join(" ")`, a `struct Solution
{}` with `impl Solution`,
`Vec.filled(n, 2)` DP tables and
`Vec.filled(100000, 0)` at constraint
scale, nested range loops with a `bool`
flag and `break`, and building scaled
and prefix copies by `push` in the
differential were all probed with
`karac check` and runs and work as
written. No gaps (classification:
none).

All three arms print the same 3 lines.
The first line is the answers of the
three examples above (5, 5, 2) plus
extras, in order: the empty array and
a singleton, answering 0 and 1; a pair
answering 2; `[1, 2, 3]` answering 3
and `[1, 2, 4]` answering 2; the
classic run `[1, 1, 2, 3, 5, 8, 13]`
answering 7 and `[2, 2, 4, 6, 10, 16]`
answering 6; four zeros answering 4
and `[0, 1, 1, 2, 3, 5]` answering 6;
`[3, 1, 4, 5, 9, 14, 1, 1, 2]`
answering 6; `[1, 2, 3, 5, 9]`
answering 4; `[10, 1, 11, 12, 23, 35]`
answering 6; `[10^9, 10^9, 2 * 10^9]`
answering 3; `[-1, 1, 0, 1, 1, 2]`
answering 6; `[5, 5, 10, 15, 25, 40,
65]` answering 7; `[1, 3, 4, 7, 11,
18, 29, 47]` and `[8, 13, 21, 34, 55,
89, 144, 233]` answering 8; powers of
two answering 2; `[2, 3, 5, 8, 12]`
answering 4; `[1, 1, 2, 3, 5, 8, 12,
20, 32]` answering 6; and `[4, 7, 11,
18, 29]` answering 5: `5 5 2 0 1 2 3 2
7 6 4 6 6 4 6 3 6 7 8 8 2 4 6 5`; a
big case folding the answers over 200
cases of length 48 from the LCG (seed
`3708`) (`big case: checksum
195835388`); and 1000 random cases
from the LCG (seed `3708` fresh:
length uniform in 1..16) (`1000 random
cases: checksum 696151649`). Generated
cases plant Fibonacci extensions: at
each position `i >= 2`, one draw
decides -- if `draw % 3 == 0` and the
sum of the previous two is at most
`10^9`, that sum is pushed, otherwise
a fresh value `1 + (draw / 3) % 6` in
1..6 is pushed, so values stay within
the constraints while longer runs
occur often enough to exercise the
reset. Every checksum folds an answer
as `check = (check * 131 + got) %
1000000007`.
`longest_fibonacci_subarray.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no search mechanism
with any arm: it tries candidate
lengths from `n` down to 1 and returns
the first length for which some window
passes the literal triple test. Cases
are the 1000 random harness cases, the
200 big harness cases, the structured
harness cases, degenerate and
out-of-constraint inputs, an exhaustive
sweep of every array of length 0..5
over values 0..3 (1365 arrays), and
constraint-scale cases where only the
star and Solution arms run: 100000
zeros answering 100000, 100000 ones
and 100000 alternating 1, 2 answering
2, a generated length-100000 case
answering 13, and the `10^9` boundary
triples `[10^9, 10^9, 2 * 10^9]`
answering 3 and `[10^9, 10^9, 10^9]`
answering 2 (the brute arm and the
oracle are cubic at that scale).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is between 0 and `n`, equals `n` when `n < 2`, and is at least 2 when `n >= 2` |
| P6 | the three examples, 5, 5 and 2, on the star arm |
| P7 | a whole-array Fibonacci run answers its full length |
| P8 | constant arrays: only all-zero extends past 2 |
| P9 | exhaustive sweep, every array of length 0..5 over values 0..3, all arms against the oracle |
| P10 | scaling every element by 7 leaves the answer unchanged |
| P11 | the star arm is deterministic |
| P12 | appending an element never lowers the answer (prefix answers at most the whole) |
| P13 | each generated case is in the valid domain |
| P14 | the structured harness cases, all arms against the oracle |
| P15 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P16 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P17 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P18 | length-1, length-16, answer-1, answer-2, answer-at-least-5 and full-length inputs all actually occur among the random cases (74, 56, 74, 158, 139 and 170) |
| P19 | constraint scale: 100000 zeros answer 100000 on the star and Solution arms |
| P20 | constraint scale: 100000 ones and 100000 alternating 1, 2 answer 2 on the star and Solution arms |
| P21 | constraint scale: a generated length-100000 case answers 13 on the star and Solution arms |
| P22 | boundary triples `[10^9, 10^9, 2 * 10^9]` answer 3 and `[10^9, 10^9, 10^9]` answer 2 on the star and Solution arms |

All 17,007 checks pass: `1000 cases:
checksum 696151649, 17007 checks over
3 arms: 0 failures`. The checksum
folds each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 20000
cases generated in the loop. The LCG
seeded `3708` (`state = (state *
1103515245 + 12345) % 2147483648`,
`draw = state / 65536`) continues
across cases, and each case builds an
array of length 500 planting Fibonacci
extensions as in the harness: at each
position `i >= 2`, if `draw % 3 == 0`
and the sum of the previous two is at
most `10^9`, that sum is pushed,
otherwise a fresh value `1 + (draw /
3) % 6` in 1..6 is pushed, so values
stay within the constraints and
answers run from 5 to 16. Each case
runs the rolling run scan, extending
on a matching triple and resetting to
2 otherwise, and generation is inside
the timed region for every
implementation. The sink folds each
answer with `fold(check, ans)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`. Every implementation
prints `20000 cases: checksum
489482114`; that sink was verified on
the Kara bench source (`karac check`
and `karac __mir-run`), the Rust mirror
(`rustc -O`, with and without overflow
checks), the C mirror (`clang -O3`)
and the Python mirror. The Kara bench
binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go
mirror is untested, no Go toolchain in
this environment.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.5-0.9, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 173 ms |
| Rust (`rustc -O`) | 114 ms |
| Rust (`rustc -O`, overflow-checks) | 173 ms |
| C (`clang -O3`) | 108 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 5.10 s |
