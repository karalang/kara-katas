# 2657. Find the Prefix Common Array of Two Arrays

You are given two 0-indexed integer permutations `A` and `B` of length
`n`. A prefix common array of `A` and `B` is an array `C` such that
`C[i]` is equal to the count of numbers that are present at or before
the index `i` in both `A` and `B`. Return the prefix common array of `A`
and `B`.

```
A = [1,3,2,4], B = [3,1,2,4]  ->  [0,2,3,4]
A = [2,3,1], B = [3,1,2]      ->  [0,1,3]
```

**Constraints:** `1 <= A.length == B.length == n <= 50`;
`1 <= A[i], B[i] <= n`; `A` and `B` are both permutations of `n`
integers.

## Approaches

| file | mechanism |
|---|---|
| `common.kara` ★ | each number is counted as it appears in either array; the second time a number is seen it is in both prefixes, and the common count grows by one. O(n) |
| `common_sets.kara` | each prefix's numbers kept in a `Set`: a new number of A is common when B's set holds it, a new number of B when A's set does, and a number new to both at once counts once. O(n) |
| `common_naive.kara` | for each prefix length, every number of A's prefix looked for in B's prefix by a scan, and those found counted. O(n^3) |
| `common_rec.kara` | recursion: a recursion over the places carries the counts seen so far and the common count, pushing each prefix's answer and recursing on the next. Depth: n |
| `common_iter.kara` | iterators: each prefix length `map`ped to the count of A's first numbers that `any` of B's first numbers matches, both taken with `take`. O(n^3) |
| `common_solution.kara` | LeetCode's Rust template: two `Vec<i32>` in, `Vec<i32>` out, `let (mut ma, mut mb) = (0u64, 0u64)`, each prefix a bit mask in a `u64` (n is at most 50), `Vec::with_capacity` and `(ma & mb).count_ones()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(one number, two numbers swapped, the same permutation twice, and one
the other reversed), then 2000 random pairs of permutations of 1 to n,
n from 1 to 10, and 3 of 50, as a total of the counts and a checksum.
`common.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against the size of the intersection of the two
prefixes' sets, on 5000 random pairs of permutations of 1 to 9 numbers,
and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds nothing
on them.

The template wrote `Vec<i32>` five times, `let (mut ma, mut mb)`,
`Vec::with_capacity`, `struct Solution;`, three `|&x|` closures and a
`Solution::` call. `check` reports 13 errors and `karac fix` carries the
arm in one call, reporting 19 edits. The generic brackets take Kāra's
spelling; the two `mut`s leave the pattern for one `let mut (ma, mb)`,
as Kāra's `mut` goes before the whole pattern; the `::` paths become
`.`; the struct gets its braces; and the `&`s leave the closures. The
`u64` masks, `1 << a[i]` with an `i32` shift and `count_ones() as i32`
stand as Rust wrote them, as does the adapter's `as i64`, since the
result is a `Vec[i32]`. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for each prefix length, every number from 1 to n looked for
in both prefixes, and those in both counted. It checks 400 random pairs
of permutations of 1 to n, n from 1 to 8, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | A and B swapped: the same answer |
| P3 | every number x renamed n + 1 - x in both: the same answer |
| P4 | A against itself: 1, 2, ..., n |
| P5 | n + 1 placed after both: the answer, then n + 1 |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 pairs, total 4498: checksum 21437333, 14400
checks over 6 arms: 0 failures` under every lane in Verification; the
total and checksum of the literal answers were checked against the
intersection of sets in Python. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a number counted when first seen | P1 322, P6 322 |
| M3 | ★: each common number counted twice | P1 400, P4 400, P5 400, P6 400 |
| M5 | ★: the first place answered 0 | P1 143, P4 400, P6 143 |
| M7 | sets: a number new to both at once counted twice | P1 264, P4 400, P5 400, P6 264 |
| M8 | sets: a's number looked for in its own set | P1 322, P2 212, P5 322, P6 322 |
| M10 | sets: a's set never grown past six numbers | P1 5, P2 9, P5 5, P6 5 |
| M12 | naive: b's prefix one short | P1 400, P2 212, P4 400, P5 400, P6 400 |
| M14 | naive: the pairs that differ counted | P1 400, P4 400, P5 357, P6 400 |
| M15 | naive: only matching places counted | P1 357, P4 357, P5 264, P6 357 |
| M17 | rec: a's number counted when first seen | P1 400, P2 212, P4 400, P5 371, P6 400 |
| M19 | rec: the common count restarted at each place | P1 338, P4 357, P5 400, P6 338 |
| M21 | rec: the walk stopped after seven places | P1 51, P4 51, P5 99, P6 51 |
| M23 | iter: at most six lengths answered | P1 99, P4 99, P5 154, P6 99 |
| M24 | iter: all asked, not any | P1 357, P4 357, P5 400, P6 357 |
| M25 | iter: b's prefix at most five long | P1 154, P2 36, P4 154, P5 214, P6 154 |
| M30 | solution: b's mask holding only the last number | P1 357, P2 212, P4 357, P5 400, P6 357 |
| M31 | solution: a's bits one place low | P1 400, P2 289, P3 289, P4 400, P5 400, P6 400 |

P1 and P6 kill all seventeen, P5 fifteen, P4 fourteen, P2 seven and P3
one.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
each failing with the same counts as a kept edit, because the same slip
fails alike in every arm. An edit that counts a number before it is in
both prefixes is wrong on exactly the 322 pairs whose answer is not 1,
2, ..., n, the pairs that are not one permutation twice: b never read, a's numbers seen twice, all of A
scanned, and B's numbers put in A's mask or the masks joined (M2, M6,
M13, M27, M28, as M1). An edit off by one or more at every place fails
everywhere: the last place never answered, the count capped one below
the length, the last length never answered, and the masks differenced
(M4, M16, M20, M26, M29, as M3). The sets arm's A's numbers put in B's
set and B's new number never looked for in A's set fail as M8 (M9,
M11), and B's numbers never completing a pair in the rec arm and A's
prefix one short in the iter arm fail as M12 (M18, M22).

Four edits were replaced before the merged run, as each failed like an
edit kept elsewhere and left its arm short of three distinct failures:
the sets arm's size of A's set answered (as M1), the rec arm's count
started at 1 (as M3), and the iter arm's all of B looked in (as M1) and
lengths counted from 0 (as M3). Two first replacements for the sets arm
failed alike too, a number new to both at once not counted (as M7) and
B's number looked for in its own set (as M8), before M10. These
permutations are small and most slips break every prefix, so an edit
with a count of its own has to fail on fewer arrays, as M10, M21, M23
and M25 do.

## Verification

Every arm prints the same output as `common.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.28 to 0.66 s under every lane (compile included where there is one),
and the differential 0.53 to 0.91 s.

## Benchmarks

The bench shuffles two permutations of 1 to 500000 once with its own
generator, then makes 40 passes, each swapping 1000 pairs of places the
generator picks in each permutation and asking for the prefix common
array, and folds the total of each answer plus the pass into the
checksum. It uses the ★ arm's counting in all five languages. Every
implementation prints `40 passes over two permutations of 500000:
checksum 109455979`, under both a `KARAC_AUTO_PAR=0` build and a default
one.

BENCHTAB
