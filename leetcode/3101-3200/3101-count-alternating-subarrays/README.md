# 3101. Count Alternating Subarrays

You are given a binary array `nums`.

We call a subarray **alternating** if **no** two **adjacent** elements
in the subarray have the **same** value.

Return *the number of alternating subarrays in* `nums`.

```
nums = [0,1,1,1]  ->  5
nums = [1,0,1,0]  ->  10
```

**Constraints:** `1 <= nums.length <= 10^5`; `nums[i]` is either `0` or
`1`.

## Approaches

A subarray alternates exactly when it lies inside one maximal
alternating run, so the array's matching neighbours cut it into runs
and nothing crosses a cut.

| file | mechanism |
|---|---|
| `alternating.kara` ★ | the alternating subarrays ending at i are those starting inside the run that ends there, so a running run length, reset to 1 wherever two neighbours match, is added up. O(n) |
| `alternating_brute.kara` | from every start, the subarray grown one value at a time while it still alternates, each length counted. O(n^2) |
| `alternating_runs.kara` | the cuts collected where two neighbours match, and each run of length L between neighbouring cuts, from `windows(2)`, adds L(L + 1)/2. O(n) |
| `alternating_fold.kara` | one `fold` over `windows(2)`, carrying the run length and the total as a tuple from `(1, 1)`. O(n) |
| `alternating_solution.kara` | a Rust solution as LeetCode's Rust users write it: `for w in nums.windows(2)` with the run and the answer in `i64`s from 1; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 4000 values
alternating throughout, and 4000 with every fifth value repeated; then
20000 random arrays of 1 to 60 values, each value flipped from the last
with chance 1/4, 1/2 or 3/4, the counts summed and a checksum.
`alternating.py` mirrors the ★ arm, and its output is byte-identical.

```
5 10
8002000 12000
20000 random arrays: count sum 1398686, checksum 517093986
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray `nums[i..=j]` taken and checked from
scratch for two equal neighbours, the ones with none counted. It draws
2000 random arrays of 1 to 12 values, each 0 or 1 at even odds, all
before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the array reversed: the same count |
| P3 | every value flipped: the same count |
| P4 | between n and n(n + 1)/2 |
| P5 | the last value appended again: one more |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, count sum 21899: checksum
793050386, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, `all` over each
subarray's neighbours, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a run grown by two | P1 1638, P4 208, P6 1638 |
| M2 | ★: a match resetting the run to 0 | P1 2000, P4 1606, P5 2000, P6 2000 |
| M3 | brute: each value compared with the start, not its neighbour | P1 1309, P2 1015, P5 1638, P6 1309 |
| M4 | brute: the first start never tried | P1 2000, P2 1011, P4 517, P6 2000 |
| M5 | runs: a cut one place late | P1 1391, P2 1011, P5 1029, P6 1391 |
| M6 | runs: a run counted without its single values | P1 2000, P4 1606, P5 2000, P6 2000 |
| M7 | fold: the first run starting at 0 | P1 911, P2 1011, P6 911 |
| M8 | fold: a match not resetting the run | P1 1330, P2 1311, P5 1638, P6 1330 |
| M9 | solution: the first value not counted | P1 2000, P4 362, P6 2000 |
| M10 | solution: each value counted once only | P1 1638, P6 1638 |

## Benchmarks

The bench runs the ★ arm far past the statement's 10^5. It builds 16
arrays of 1000000 values, array r with each value flipped from the last
with chance (90 + r) in 100, all first, then counts each, in all five
languages, every count folded into the checksum. Every implementation
prints `16 arrays of 1000000 values: checksum 877919168`.

BENCHTAB

## Verification

All five arms print the same output as `alternating.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

`windows(2)` gives a `Vec` of the windows, not an iterator, so the runs
arm's `.windows(2).map(..)` and the fold arm's `.windows(2).fold(..)`
were refused with E0236, which names `.into_iter()`; `karac fix` wrote
it in both. The fold arm's first check also reported E0200 on its
tuple pattern `|(run, total), pair|` against a type not yet inferred;
that went with the `.into_iter()` fix. The ★ and brute arms and the
differential checked clean as written.

LeetCode's Rust template took 10 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `Vec<..>` became `Vec[..]`;
and in the glue `&Vec<i64>` became `ref Vec[i64]`, the closure's `|&x|`
became `|x|` and `Solution::` became `Solution.`. Its `for w in
nums.windows(2)` took no edit: a `for` walks the `Vec` directly.
