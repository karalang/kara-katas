# 2968. Apply Operations to Maximize Frequency Score

You are given a **0-indexed** integer array `nums` and an integer `k`.

You can perform the following operation on the array **at most** `k`
times:

- Choose any index `i` from the array and **increase** or **decrease**
  `nums[i]` by `1`.

The score of the final array is the **frequency** of the most frequent
element in the array.

Return *the **maximum** score you can achieve*.

The frequency of an element is the number of occurences of that
element in the array.

```
nums = [1, 2, 6, 4], k = 3     ->  3
nums = [1, 4, 4, 2, 4], k = 0  ->  3
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`;
`0 <= k <= 10^14`.

## Approaches

| file | mechanism |
|---|---|
| `score.kara` ★ | the numbers sorted, since the elements made equal are best a run of neighbours, and the cheapest value for a run is its median; two pointers, the left moving in while the run costs more than k, each cost from prefix sums in a closure. O(n log n) |
| `score_length.kara` | binary search on the score: a run of L that fits means one of L - 1 does, so the largest L is bisected, each checked by sliding a window of that length. O(n log n) |
| `score_reach.kara` | for every left end, the farthest right end within k bisected, the cost paired off from both ends as the top half's sum less the bottom half's. O(n log n) |
| `score_grow.kara` | a window that never shrinks: it takes the next number each step and lets one go from the left when the run costs more than k, so its final length is the answer. O(n log n) |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut nums` sorted by `sort_unstable`, prefix sums in a `vec![0i64; n + 1]`, and two `usize` pointers with the median's cost spelled out inline in a `loop`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
numbers, LeetCode's most, up to 10^9 with k = 10^14, LeetCode's most,
and k = 10^9; then a total and a checksum over 20000 random cases of 1
to 60 numbers up to 10, 1000 or 10^9 with k up to 10, 1000 or 10^10.
`score.py` mirrors the ★ arm and its output is byte-identical.

```
3 3
100000 892
20000 random cases: 291562 in all, checksum 818317067
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every value from the least number to the largest tried
as the one to make common, the moves each number needs to reach it
sorted, and the cheapest taken while k lasts. It draws 2000 random
cases of 1 to 12 numbers up to 5, 12 or 30 with k up to 3, 12 or 60,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same score |
| P3 | every number plus 9: the same score |
| P4 | every number and k doubled: the same score |
| P5 | from the commonest number's count to n, and n when k covers moving everything to the median |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 8231 in all: checksum 618633181,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each run moved to its largest number | P1 556, P5 144, P6 556 |
| M2 | ★: each run measured one short | P1 2000, P5 1089, P6 2000 |
| M3 | length: the last window of each length never tried | P1 735, P5 593, P6 735 |
| M4 | length: each window moved to its least number, not its median | P1 575, P5 157, P6 575 |
| M5 | reach: the bottom half taken one too long | P1 1213, P3 836, P6 1213 |
| M6 | reach: the last number never reached | P1 735, P5 593, P6 735 |
| M7 | grow: a run costing exactly k let go | P1 646, P5 263, P6 646 |
| M8 | grow: the numbers above the median never paid for | P1 1334, P3 967, P5 732, P6 1334 |
| M9 | solution: a run costing k + 1 allowed | P1 481, P4 481, P6 481 |
| M10 | solution: each run moved to its least number | P1 178, P5 36, P6 178 |

## Benchmarks

The bench draws 2000 arrays of 1000 numbers up to 10^6 with k up to
10^8, all first, then answers each 5 times by the ★ arm in all five
languages, every score folded into the checksum. Every implementation
prints `2000 arrays of 1000 numbers, 5 rounds: checksum 973452356`.

BENCHTAB

## Verification

All five arms print the same output as `score.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
the cost closures over `sorted` and `prefix` returning an `i64` with no
annotation, `fits(sorted, prefix, mid, k)` passing both by plain
borrow, and the literal reading's `for m in moves.iter()` with a
`break`.

LeetCode's Rust template took 23 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the `mut
nums: Vec<i32>` parameter became `nums: own Vec[i32]` rebound by `let
mut nums = nums;`, and `sort_unstable()` became `sort()`; `vec![0i64;
n + 1]` became `Vec.filled(n + 1, 0)`; `let (mut ans, mut l) = (0,
0usize)` became `let mut (ans, l) = (0, 0)`, the `0usize` losing its
suffix; the widening `as i64`s on `nums[i]`, `(m - l)` and `(r - m)`
went; the `&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::`
took `.`, and `|&x|` lost its `&`. The `loop` with its `break`, `let x
= nums[m] as i64` and `ans as i32` passed as written.
