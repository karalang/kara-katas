# 3686. Number of Stable Subsequences

You are given an integer array `nums`. A
subsequence is called stable if it does not
contain three consecutive elements with the
same parity. Return the number of stable
subsequences. Since the answer may be very
large, return it modulo `10^9 + 7`.

```
nums = [1, 3, 5] -> 6
nums = [2, 3, 4, 2] -> 14
```

In the first example every nonempty
subsequence except `[1, 3, 5]` itself is
stable: three odds in a row is the one
forbidden pattern, so 7 - 1 = 6. In the
second, the parities are even, odd, even,
even, and the only unstable subsequence is
the even triple `[2, 4, 2]` formed by the
first, third and fourth elements, so 15 - 1 =
14. Note that consecutiveness is within the
subsequence, not the original array: skipping
elements can bring equal parities together.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are `1 <=
nums.length <= 10^5` and `1 <= nums[i] <=
10^5`. Each arm is `fn
stable_subsequences(nums: ref Vec[i64]) ->
i64` (the solution arm as
`Solution.stable_subsequences`; the brute arm
as `stable_subsequences_brute`). The arms
also answer the empty array, outside the
constraints, with 0.

Only parity matters, never magnitude, so the
whole problem is counting subsequences of a
binary string with no three equal bits in a
row. The trap is that a subsequence's
trailing run is what decides whether it may
be extended: a subsequence ending in two odds
can still take an even, but never another
odd, however far away that odd sits in the
array. So the count has to remember, for the
subsequences built so far, the parity of the
last element and whether the trailing run of
that parity has length 1 or 2 -- four
numbers, updated per element, with the
forbidden extension simply omitted.

## Approaches

The star arm keeps exactly those four counts
-- `odd1`, `odd2`, `even1`, `even2` -- and
steps through the array once. A new odd
element starts run-1 subsequences from its
singleton plus every even-ending subsequence,
and run-2 subsequences from every run-1 odd-
ending one; run-2 odd-ending subsequences are
not extended at all. Both additions use the
counts from before the element, so no element
is used twice, and the answer is the sum of
the four counts. The Solution arm compresses
the array into maximal blocks of equal parity
and treats one element's effect as a fixed
linear map on the state `[odd1, odd2, even1,
even2, 1]`, the constant feeding the
singleton term; a block of length `L` applies
its parity's 5x5 matrix to the `L`-th power
by binary exponentiation, so a parity run of
length 100000 costs about 17 matrix
multiplications instead of 100000 steps. The
brute arm maintains nothing: it recurses over
skip/take decisions carrying the last taken
parity and its run length, refuses a take
that would make three equal parities in a
row, and counts each completed nonempty
subsequence as 1. The differential checks all
three against an independent oracle that
neither steps the DP, exponentiates matrices
nor enumerates: it recurses over `(index,
last parity, trailing run)` counting suffix
completions -- the empty completion included,
then subtracted -- with memoization on that
state.

| file | mechanism |
|---|---|
| `stable_subsequences.kara` ★ | four-state DP over last parity x trailing run length 1/2, one pass, forbidden extension omitted; `O(n)` time, `O(1)` space |
| `stable_subsequences_solution.kara` | the Solution template's arm: maximal parity blocks, each block applying its parity's 5x5 transition matrix (state plus constant 1) raised to the block length by binary exponentiation; `O(blocks * 5^3 * log block)` time, `O(1)` space |
| `stable_subsequences_brute.kara` | literal skip/take enumeration of subsequences, refusing a take that completes three equal parities, no aggregation or memoization; exponential time, `O(n)` recursion space |
| `differential.kara` | the three arms against an independent oracle (recursion with memoization over index/last parity/trailing run, counting suffix completions minus the empty one), twenty-six properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, large deterministic inputs at the `10^5` ceiling, and the 1000 random cases |

Idiomatic probing notes. Iterating a `ref
Vec[i64]` with `nums.iter()` and testing `*x
% 2 == 1` in the star arm; nested
`Vec[Vec[i64]]` matrix literals, `a[i][k]`
indexing, reassigning a matrix variable to a
fresh literal, and while loops over block
boundaries in the Solution arm; plain
recursion with `i64` state arguments in the
brute arm; and `Vec.filled((n + 1) * 9, -1)`
with an indexed memo table,
`Vec.filled(100000, 1)`, `nums.clone()` and
boolean equivalence with `==` in the
differential were all probed with `karac
check` and runs and work as written. No gaps
(classification: none).

All three arms print the same 3 lines. The
first line is the two examples plus extras,
each answer separated by ` | `: the examples
`[1, 3, 5]` and `[2, 3, 4, 2]`; the empty
array; lone odd and even singletons; `[1,
3]`; four odds and four evens, each answering
10 since only subsequences of length at most
2 survive; `[1, 2, 3, 4]` answering 15, since
neither parity occurs three times; `[1, 2, 1,
2, 1]` answering 30, only the odd triple
excluded; the `10^5` bound beside 99999;
three copies of 100000; paired blocks `[1, 1,
2, 2, 1, 1]`; `[2, 2, 2, 1]`; `[1, 2, 2, 2,
1]`; five 5s answering 15; `[1, 2, 3]`
answering 7; `[2, 1, 2, 1, 2]` answering 30;
and `[3, 6, 9, 12, 15, 18]`: `6 | 14 | 0 | 1
| 1 | 3 | 10 | 10 | 15 | 30 | 3 | 6 | 58 | 13
| 27 | 15 | 7 | 30 | 59`; a big case of 200
deterministic cases, case `t` of length `1 +
t % 16` with element `i` equal to `1 + (37 *
t + 53 * i) % 99`, spanning `1..99` with 187
cases mixing both parities (the length stays
small because the brute arm enumerates
subsequences) (`big case: checksum
244754171`); and 1000 random cases from the
LCG (seed `3686`: length uniform in `1..12`,
each element uniform in `1..10`, so both
parities are common -- 85 cases are all odd,
89 all even, 826 mix both parities, 94 are
singletons, 84 have length 12, 89 alternate
parity throughout and 544 contain three
consecutive equal parities in the input
itself) (`1000 random cases: checksum
992974727`). Every checksum folds each answer
`x` in order as `check = (check * 131 + x) %
1000000007`. `stable_subsequences.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it recurses
over `(index, last parity, trailing run)`
counting completions of the suffix -- the
empty completion included, then subtracted --
with memoization on that state, so no four-
state DP is stepped as in the star arm, no
block matrix is exponentiated as in the
Solution arm, and no subsequence is
enumerated one by one as in the brute arm.
Cases are 1000 random cases from the LCG
(seed `3686`, the same generation as the
harness), the 200 deterministic big cases,
the structured harness cases, degenerate and
out-of-constraint inputs (the empty array and
values at the `10^5` bound), and large
deterministic inputs at the `10^5` ceiling --
all-odd, two blocks of 50000, and alternating
parity -- checked between the star and
Solution arms, since the exponential brute
arm and the recursive oracle stay on small
inputs. The checksum folds each oracle answer
as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | at least the `n` singletons, at most every nonempty subsequence |
| P7 | flipping every parity changes nothing |
| P8 | only parity matters: replacing each element by 1 or 2 changes nothing |
| P9 | reversing the input changes nothing |
| P10 | all one parity answers `n * (n + 1) / 2` (only lengths at most 2 survive) |
| P11 | the full count `2^n - 1` is reached exactly when neither parity occurs more than twice |
| P12 | appending an element adds at least its singleton and at most one extension per old subsequence plus the singleton |
| P13 | the appended input's answer is the oracle's answer on that longer input |
| P14 | the answer lies between the suffix answer + 1 and twice that + 1 |
| P15 | scaling by an odd factor preserves every parity and the answer |
| P16 | doubling makes every element even, answering `n * (n + 1) / 2` |
| P17 | a lone element answers 1 and any two elements answer 3 |
| P18 | three equal parities answer 6, not 7 |
| P19 | the star arm is deterministic |
| P20 | each generated case is in the valid domain |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | all-odd, all-even, mixed, singleton, length-12, alternating and input-run-of-3 inputs all actually occur among the random cases (85, 89, 826, 94, 84, 89 and 544) |
| P26 | large deterministic inputs at the `10^5` ceiling (all-odd answering 49965, 50000 odds then 50000 evens answering 187112556, alternating answering 886397989), star against Solution |

All 21,696 checks pass: `1000 cases: checksum
992974727, 21696 checks over 3 arms: 0
failures`. The checksum folds each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 200 cases
generated in the loop. The LCG seeded `3686`
(`state = (state * 1103515245 + 12345) %
2147483648`) continues across cases, and each
case is 5000 elements, each element `state %
100000 + 1` after one LCG step, so values
span the full `1..100000` constraint range
with both parities common. Each case counts
its stable subsequences by the four-state DP;
generation is inside the timed region for
every implementation. The sink folds every
answer `x` as `check = (check * 131 + x) %
1000000007`. Every implementation prints `200
cases: checksum 874306415`; that sink was
verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust
mirror (`rustc -O`, with and without overflow
checks), the C mirror (`clang -O3`, stack
array) and the Python mirror, all compiled or
run outside the kata directory. The Kara
bench binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1-2.8, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 17 ms |
| Rust (`rustc -O`) | 21 ms |
| Rust (`rustc -O`, overflow-checks) | 21 ms |
| C (`clang -O3`) | 20 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.66 s |
