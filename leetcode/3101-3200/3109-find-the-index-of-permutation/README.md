# 3109. Find the Index of Permutation

Given an array `perm` of length `n` which is a permutation of `[1, 2,
..., n]`, return the index of `perm` in the lexicographically sorted
array of all the permutations of `[1, 2, ..., n]`.

Since the answer may be very large, return it **modulo** `10^9 + 7`.

```
perm = [1,2]    ->  0
perm = [3,1,2]  ->  4
```

**Constraints:** `1 <= n == perm.length <= 10^5`; `perm` is a
permutation of `[1, 2, ..., n]`.

## Approaches

The permutations before `perm` are counted place by place: at place
`i`, every value smaller than `perm[i]` that is not already used to
its left could stand there instead, and each is followed by any order
of the `n - 1 - i` values after it. Those unused smaller values are
exactly the smaller values to the right of `i`, so the index is the
sum of that count times `(n - 1 - i)!`.

| file | mechanism |
|---|---|
| `perm.kara` ★ | the factorials first, then a Fenwick tree over the values counting the smaller ones already used; the unused ones are `perm[i] - 1` minus that. O(n log n) |
| `perm_merge.kara` | the smaller values to each place's right counted by a recursive merge sort of the positions: a left value taken adds every right value already taken. O(n log n) |
| `perm_insert.kara` | from the right, the values seen kept in a sorted `Vec`: `partition_point` gives how many are smaller, then `insert` there; the weight grows by one factor per place. O(n^2) moves at worst, O(n log n) comparisons |
| `perm_brute.kara` | every pair counted: a slice `perm[i + 1..]` filtered for the smaller values, folded in by Horner's rule over the factorial base. O(n^2) |
| `perm_solution.kara` | a Rust solution as LeetCode's Rust users write it: a Fenwick tree in `usize` indices with `j & j.wrapping_neg()`, the factorials in `vec![1i64; n + 1]`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 2000
values shuffled, and 2000 values from 2000 down to 1, the last
permutation of all, whose index is `2000! - 1` modulo `10^9 + 7`
(Python's `math.factorial` gives the same 100292592); then 20000 random
permutations of 1 to 12 values, the indices summed and a checksum.
`perm.py` mirrors the ★ arm, and its output is byte-identical.

```
0 4
102772929 100292592
20000 random permutations: index sum 435101284514, checksum 941546682
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every permutation of `1..=n` is walked in
lexicographic order with the next-permutation step, counting, until
it equals `perm`. It draws 2000 random permutations of 1 to 6 values,
all before any arm answers.

| | property |
|---|---|
| P1 | the index is the literal reading's |
| P2 | every value `v` turned into `n + 1 - v`: the index `n! - 1 - index` |
| P3 | 1 put in front and every other value raised by one: the same index |
| P4 | `n + 1` put in front: `n * n!` more |
| P5 | the last two values swapped: one more if they were rising, one less if falling |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 permutations, index sum 148974: checksum
880727653, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same permutations, the
position in `itertools.permutations`, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the smaller values already used counted too | P1 1423, P2 1673, P3 2000, P5 1673, P6 1423 |
| M2 | ★: each place weighted one factorial too high | P1 1455, P2 1673, P4 2000, P5 1673, P6 1455 |
| M3 | merge: the halves merged largest first | P1 1673, P3 2000, P4 2000, P5 1673, P6 1673 |
| M4 | merge: the merged order never written back | P1 684, P2 864, P3 423, P4 1133, P5 561, P6 684 |
| M5 | insert: each value pushed at the end, the seen values unsorted | P1 668, P2 894, P5 673, P6 668 |
| M6 | insert: the weight one factor ahead | P1 1455, P2 1673, P4 2000, P5 1673, P6 1455 |
| M7 | brute: the larger values to the right counted | P1 1673, P3 2000, P4 2000, P5 1673, P6 1673 |
| M8 | brute: Horner's rule one factor short | P1 1455, P2 1673, P4 2000, P5 1673, P6 1455 |
| M9 | solution: the update climbs by one, not by the lowest bit | P1 774, P2 1030, P3 1219, P5 349, P6 774 |
| M10 | solution: the factorials one step ahead | P1 1455, P2 1673, P4 2000, P5 1673, P6 1455 |

## Benchmarks

The bench runs the ★ arm on 8 permutations of 200000 values, shuffled
first, in all five languages, every index folded into the checksum.
Every implementation prints `8 permutations of 200000 values: checksum
902707558`.

BENCHTAB

## Verification

All five arms print the same output as `perm.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The merge arm was first written with `let (mut l, mut r) = (low,
middle);`, as Rust writes it. `karac check` names it with E0001 (`mut`
goes before the whole pattern) and `karac fix` rewrote it to `let mut
(l, r) = (low, middle);`. The other three arms of my own and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run of
21 fixes; a second run found nothing left. `struct Solution {}` was
added; `Vec<i32>` became `Vec[i32]`; `vec![1i64; n + 1]` and `vec![0i64;
n + 1]` became `Vec.filled(n + 1, 1)` and `Vec.filled(n + 1, 0)`; the
`0i64` suffixes, the `i as i64` cast and the `v as i64` in the sum were
dropped, the pattern `&v` became `v` and `v as usize` became `v as i64`;
in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&x|` became `|x|`,
and `Solution::get_permutation_index(p) as i64` became
`Solution.get_permutation_index(p)`, the `i32` result widened without a
cast. `j & j.wrapping_neg()` was kept as written.
