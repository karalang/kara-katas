# 2938. Separate Black and White Balls

There are `n` balls on a table, each ball has a color black or white.

You are given a **0-indexed** binary string `s` of length `n`, where `1`
and `0` represent black and white balls, respectively.

In each step, you can choose two adjacent balls and swap them.

Return *the **minimum** number of steps to group all the black balls to
the right and all the white balls to the left*.

```
s = "101"   ->  1  (swap s[0] and s[1]: "011")
s = "100"   ->  2  ("010", then "001")
s = "0111"  ->  0  (already apart)
```

**Constraints:** `1 <= n == s.length <= 10^5`; `s[i]` is either `'0'`
or `'1'`.

A swap of two different balls moves one white ball past one black ball,
and each white ball must pass every black ball to its left, so the
answer is the number of those pairs. At 10^5 balls it reaches 2.5 ·
10^9, past `i32`: LeetCode returns a `long long`.

## Approaches

| file | mechanism |
|---|---|
| `steps.kara` ★ | walking the row over `chars()`, each `0` adds the `1`s seen so far. O(n) |
| `steps_targets.kara` | by destinations: the white balls keep their order, so the `k`-th white ball ends at place `k`, and the answer is the distance each travels left, read over the lent `bytes()` with `enumerate`. O(n) |
| `steps_fold.kara` | the pairs as one `fold` over the characters, the black balls seen and the steps carried as a tuple. O(n) |
| `steps_merge.kara` | the steps as the inversions of the row read as 0s and 1s, counted by a merge sort over `mut ref Vec[i64]` with a shared buffer: an adjacent swap removes exactly one inversion. O(n log n) |
| `steps_solution.kara` | a Rust solution as LeetCode's Rust users write it: the bytes walked from the right, each `b'1'` sent to the next free place from the end and its `usize` distance added as an `i64`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
balls, LeetCode's most, first every black ball before every white one
and then the two alternating; then a count of the rows already apart and
a checksum over 20003 random rows, 20000 of 1 to 100 balls and 3 of
10^5, each ball black with a chance drawn per row. `steps.py` mirrors
the ★ arm and its output is byte-identical.

```
1 2 0
2500000000 1250025000
20003 random rows: 2104 already apart, checksum 465078292
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a breadth-first search over every row reachable by
swapping two neighbouring balls, the answer the fewest swaps to a row
with every white ball left of every black one. It draws 1200 random
rows of 1 to 10 balls, each ball black with a chance drawn per row, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the row reversed with the colours swapped: the same answer |
| P3 | a white ball put at the end: the answer grows by the black balls |
| P4 | a white ball put first and a black ball last: the same answer |
| P5 | the answer is from 0 to black times white, and 0 only when the row is already apart |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1200 rows, 586 already apart: checksum
821385147, 36000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same rows gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each white ball counted as one step | P1 796, P2 1100, P3 953, P4 1200, P5 327, P6 796 |
| M2 | ★: the colours read the other way round | P1 604, P3 952, P4 1200, P5 182, P6 604 |
| M3 | targets: the white places two apart | P1 715, P2 978, P3 941, P4 941, P5 485, P6 715 |
| M4 | targets: the black balls sent left | P1 604, P3 952, P4 1200, P5 182, P6 604 |
| M5 | fold: each white ball one step too many | P1 941, P2 1100, P3 1200, P4 1200, P5 556, P6 941 |
| M6 | fold: the black balls never counted | P1 614, P3 952, P5 614, P6 614 |
| M7 | merge: equal elements counted as inverted | P1 1036, P3 941, P4 1200, P5 981, P6 1036 |
| M8 | merge: one inversion a merge step | P1 1040, P3 935, P4 1200, P5 811, P6 1040 |
| M9 | solution: the place taken after the distance is read | P1 952, P2 1100, P4 1200, P5 588, P6 952 |
| M10 | solution: the white balls moved instead | P1 604, P3 952, P4 1200, P5 182, P6 604 |

The first M9 walked the solution's row from the left instead. It
survived, and it is equivalent: the black balls are then matched to the
end places in the opposite order, but the sum of the distances is the
end places' sum less the black balls' places either way. It was
replaced by the M9 above.

## Benchmarks

The bench draws 40 rows of 10^5 balls, LeetCode's most, each black with
a chance from 1 to 99 in 100 drawn per row, all first, then answers each
30 times by the ★ arm in all five languages. Every implementation
prints `40 rows of 100000, 30 rounds: checksum 668099244`.

BENCHTAB

## Verification

All five arms print the same output as `steps.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four own arms checked clean as written.

LeetCode's Rust template took 4 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`s.as_bytes()` became `s.bytes()`; the `as i64` on the `usize` distance
was dropped, since Kāra's lengths and indices are already `i64`; and
`Solution::` took `.`.
