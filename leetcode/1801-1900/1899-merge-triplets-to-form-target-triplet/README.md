# 1899. Merge Triplets to Form Target Triplet

A triplet is an array of three integers. You are given a 2D integer
array `triplets`, where `triplets[i] = [ai, bi, ci]` describes the `i`th
triplet. You are also given an integer array `target = [x, y, z]` that
describes the triplet you want to obtain.

To obtain `target`, you may apply the following operation on `triplets`
any number of times (possibly zero): choose two indices (0-indexed) `i`
and `j` (`i != j`) and update `triplets[j]` to become `[max(ai, aj),
max(bi, bj), max(ci, cj)]`. For example, if `triplets[i] = [2, 5, 3]`
and `triplets[j] = [1, 7, 5]`, `triplets[j]` will be updated to `[max(2,
1), max(5, 7), max(3, 5)] = [2, 7, 5]`.

Return `true` if it is possible to obtain the `target` triplet `[x, y,
z]` as an element of `triplets`, or `false` otherwise.

```
triplets = [[2,5,3],[1,8,4],[1,7,5]],          target = [2,7,5]  ->  true
triplets = [[3,4,5],[4,5,6]],                  target = [3,2,5]  ->  false
triplets = [[2,5,3],[2,3,4],[1,2,5],[5,2,3]],  target = [5,5,5]  ->  true
```

**Constraints:** `1 <= triplets.length <= 10^5`, `triplets[i].length ==
target.length == 3`, `1 <= ai, bi, ci, x, y, z <= 1000`.

The arms are `fn merge_triplets(triplets: Vec[Vec[i64]], target:
Vec[i64]) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `merge_triplets.kara` ★ | a merge takes the larger of each place, so a triplet above the target in any place can never be used, and every other one can be merged in freely; the target is reached when each of its places is met by one of those. O(n) |
| `merge_triplets_fold.kara` | every triplet within the target merged in, as the operation itself merges, and the merge compared with the target. O(n) |
| `merge_triplets_iter.kara` | for each of the target's places, one iterator chain asking whether a triplet within the target meets it. O(n) |
| `merge_triplets_bits.kara` | a bit for each of the target's places that a usable triplet meets, or-ed over every triplet, and all three needed. O(n) |
| `merge_triplets_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ walk, the places met in a `[false; 3]`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`true
false true`); seven edges, one triplet that is the target, one above it
in a place, each place met by a different triplet, a place met only by a
triplet above the target elsewhere, every triplet below, two places met
by a triplet above in the third, and the target twice (`true false true
false false false true`); the constraints' most, 10^5 triplets of 1000s
with the target of 1000s, 10^5 random triplets with the merge of every
thousandth as the target, and 10^5 random triplets below 1000 with the
target of 1000s (`the most: true true false`); and 3000 random cases of
1 to 8 triplets, each place and the target's drawn from 1 to 4 (`3000
random cases: 366 reached, checksum 455582278`). `merge_triplets.py`
mirrors the ★ arm, and its output is byte-identical; Python's search of
every sequence of operations, each state a whole list of triplets,
agrees with it on 3000 more random cases of 1 to 4 triplets. Every arm
gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: every Kāra arm and the harness check clean as first
written. The Rust solution takes 20 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `Vec<Vec<i32>>` and `Vec<i32>`
to `Vec[..]`; `&&` to `and` twice; `|&x| x` to `|x| x`; and in the
harness, `Vec<Vec<i64>>`, `Vec<i64>` and `Vec<Vec<i32>>` to `Vec[..]`,
`|&x|` to `|x|` twice, and `Solution::` to `Solution.`. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: an operation merges one triplet into another, so repeated
operations can merge any set of the triplets into one of them, and a
triplet can only ever become such a merge; every non-empty set of the
triplets is merged, and the target is reached when one of the merges is
it. It runs 2000 random cases of 1 to 6 triplets, each place and the
target's drawn from 1 to 3. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the triplets in reverse order give the same answer |
| P3 | every triplet's places and the target's rotated alike give the same answer |
| P4 | the target itself among the triplets is reached |
| P5 | a triplet above the target in one place, added, changes nothing |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 906829565, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The first M5
tried, the place being met excused from the test that the triplet stays
within the target, `or j == i`, survived, and is equivalent: that place
equals the target's, so it is within it anyway. It was replaced by the
edit below.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a triplet above the target in its last place taken as usable | P1 108, P3 175, P6 432 |
| M2 | ★: the target's last place never needed | P1 176, P3 348, P6 704 |
| M3 | fold: a triplet within the target in one place taken as usable | P1 272, P4 1736, P5 86, P6 272 |
| M4 | fold: the last place never merged | P1 358, P4 2000, P6 358 |
| M5 | iter: a place merely within the target taken as met | P1 790, P6 790 |
| M6 | iter: one place met taken as enough | P1 741, P6 741 |
| M7 | bits: every place met counted as the first | P1 358, P4 2000, P6 358 |
| M8 | bits: every triplet taken as usable | P1 458, P5 569, P6 458 |
| M9 | solution: a place met twice taken as unmet again | P1 195, P4 1019, P6 195 |
| M10 | solution: the first triplet never looked at | P1 101, P2 156, P6 101 |

## Benchmarks

The bench builds 20 lists of 10^5 triplets of 1 to 1000 once, each
list's target the merge of every thousandth triplet, and for every
second list one place of it raised by one. It makes 500 calls of the ★
arm, each call's list drawn from the checksum so far. Each call is
handed the list itself, not a copy. Kāra, Rust and Go keep each triplet
in a list of its own, as the signature has it; C keeps them in one flat
array. It checks clean as first written. Every implementation prints
`500 calls: checksum 940355508`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.49 s against Rust's 0.62 s (0.59 s with
overflow checks on), C's 0.28 s and Go's 0.54 s; Python takes 17.5 s.
