# 3161. Block Placement Queries

There is an infinite number line with its origin at 0, extending
towards the positive x-axis. You are given a 2D array `queries` of two
types. For a query of type 1, `queries[i] = [1, x]`: build an obstacle
at distance `x` from the origin; there is never already an obstacle at
`x` when it is asked. For a query of type 2, `queries[i] = [2, x, sz]`:
check whether a block of size `sz` can be placed anywhere in the range
`[0, x]`, lying entirely within it. A block cannot be placed where it
intersects an obstacle, but it may touch one. The block is not actually
placed; the queries are separate. Return a boolean array `results`, where
`results[i]` is true when the block of the i-th query of type 2 can be
placed.

```
queries = [[1,2],[2,3,3],[2,3,1],[2,2,2]]         ->  [false, true, true]
queries = [[1,7],[2,7,6],[1,2],[2,7,5],[2,7,6]]   ->  [true, true, false]
```

**Constraints:** `1 <= queries.length <= 15 * 10^4`, `1 <= x, sz <=
min(5 * 10^4, 3 * queries.length)`, no obstacle is built twice at one
place, and at least one query is of type 2.

## Approaches

With an obstacle at 0 as well, the room below `x` is the widest gap
between consecutive obstacles up to the last one at or below `x`, or the
open stretch from that last one to `x`, whichever is wider. A block of
`sz` fits when that room is at least `sz`. Building at `x` splits one
gap in two.

| file | mechanism |
|---|---|
| `blocks.kara` ★ | the obstacles in a `SortedMap` with a sentinel at 0, its `floor` and `higher` giving a build's neighbours, and a max segment tree over the line holding at each obstacle the gap back to the one before it. O(q log m) |
| `blocks_offline.kara` | every obstacle built first and the queries run backwards, so obstacles only come down: a union-find whose roots are the standing obstacles finds the last one at or below `x`, a linked list of neighbours gives the merged gap, and a Fenwick tree of prefix maxima only ever has a gap raised (a felled obstacle's stale gap never exceeds what is really there). O(q log m) |
| `blocks_sqrt.kara` | the line cut into blocks of 256 places, each with its first and last obstacle and widest inner gap, rebuilt by a scan after a build; a question walks whole blocks up to `x`'s own, then the places of that block. O(q (m / 256 + 256)) |
| `blocks_merge.kara` | a segment tree of spans, each knowing its first and last obstacle and widest inner gap, two halves merging through the gap between them; a question merges the spans of `0..=x` in order. No ordered set is kept. O(q log m) |
| `blocks_solution.kara` | a Rust solution as LeetCode's Rust users write it: a recursive `SegTree` struct over `usize` indices and a `BTreeSet` read with `range(..x).next_back()` and `range(x + 1..).next()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; three runs
of 150000 queries, the constraints' most, on the line to `5 * 10^4`
(the most), one query in 3, 4 and 40 building, with blocks up to
`5 * 10^4`, 100 and 10, the blocks that fit counted and their places
folded into a checksum; then 3000 random runs of 1 to 12 queries on the
line to 1 to 12, folded likewise. `blocks.py` mirrors the ★ arm, with a
list kept sorted by `bisect` in place of the `SortedMap`, and its output
is byte-identical.

```
[false, true, true] [true, true, false]
110 (414819138) 36474 (879848070) 146233 (735116109)
3000 random runs: 8194 fit, checksum 959064347
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the obstacles built so far are marked on the line, and a
block of `sz` below `x` fits when some start `a` from 0 to `x - sz` has
no obstacle strictly inside `a..a + sz`. It draws 2000 random runs of 1
to 12 queries on the line to 1 to 12, one query in 3 a build, all before
any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | every place and every size times 100: the same answers |
| P3 | every size one smaller (when above 1): every block that fitted still fits |
| P4 | an obstacle built first past every place asked about: the same answers |
| P5 | every size made 1: every block fits |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 runs, 5507 blocks fit: checksum 357436667,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same runs, every start tried against a set of
obstacles, gives the same count and checksum. On a failure it prints
the first ten and then the count by property.

P2 first doubled the places. With the line then never past 24, the
sqrt arm never left its first block, and two of its first mutants (the
whole blocks' inner gaps ignored, and a whole block left from its first
obstacle) survived. Scaling by 100 takes the line past 256, and both
are killed. The solution arm's first M10, a node whose span ends where
the query starts skipped, was equivalent: every query starts at 0, and
leaf 0 always holds gap 0. It was swapped for the M10 below.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. The first mutation run, its P2 then doubling
the places, and its first M10 are described under Differential above.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a block exactly as wide as the room refused | P1 1165, P5 1221, P6 1165 |
| M2 | ★: the next obstacle kept the gap from before the build | P1 118, P6 118 |
| M3 | offline: a felling's merged gap measured from the felled obstacle | P1 99, P6 99 |
| M4 | offline: a felled obstacle still found standing | P1 410, P6 410 |
| M5 | sqrt: the gaps inside a whole block ignored | P2 27 |
| M6 | sqrt: a whole block left from its first obstacle | P2 216 |
| M7 | merge: the gap across two halves lost | P1 691, P5 822, P6 691 |
| M8 | merge: the open stretch past the last obstacle ignored | P1 1709, P5 2000, P6 1709 |
| M9 | solution: each gap stored one short | P1 99, P6 99 |
| M10 | solution: a node's maximum taken from its left child alone | P1 119, P2 107, P4 97, P6 119 |

## Benchmarks

The bench runs the ★ arm on four runs of 150000 queries, the
constraints' most, on the line to `5 * 10^4`, one query in 3, 4, 8 and
40 building, with blocks up to `5 * 10^4`, 1000, 100 and 10, all drawn
before any is answered, in all five languages. C and Go keep the
obstacles in a sorted array with binary search and an insertion shift,
as the Python mirror does, and Rust in a `BTreeSet`. Every
implementation prints `4 runs of 150000 queries: 223924 fit, checksum
997808495`.

BENCHTAB

## Verification

All five arms print the same output as `blocks.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

`blocks_sqrt.kara` was written with `let block = blocks[k];` over a
`Vec[Block]`; `karac check` refused it with E_INDEX_MOVE_NON_COPY (a
`Block` cannot be moved out of an index), and `karac fix` made it `let
block = ref blocks[k];`. `blocks_merge.kara` drew an `unused_mut`
warning on `let mut place = |tree: mut ref Vec[Span], at: i64| { ... }`,
and `karac fix` dropped the `mut`. One fix each; a second run found
nothing left. The other arms and the differential checked clean as
written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 44 fixes; a second run found nothing left. The `use
std::collections::BTreeSet;` line was dropped and `struct Solution {}`
added; every `usize` became `i64` (the fields, the parameters, `as
usize` and `0usize`); `Vec<i32>`, `Vec<Vec<i32>>` and `Vec<bool>` became
`Vec[...]`; `vec![0; 4 * n]` became `Vec.filled(4 * n, 0)`; `&mut self`
became `mut ref self` and `&self` became `self`; `||` and `&&` became
`or` and `and`; `BTreeSet::new()`, `SegTree::new` and `Vec::new()`
became `SortedSet.new()`, `SegTree.new` and `Vec.new()`;
`obstacles.range(..x).next_back()` became `obstacles.range(i64.MIN,
x).next_back()`, and `if let Some(&next) = obstacles.range(x +
1..).next()` became `if let Some(next) = obstacles.range_inclusive(x +
1, i64.MAX).next().cloned()`; and in the glue `Solution::` became
`Solution.` and `|&v|` became `|v|`. The `*` on the `next_back()`
result, the `as i32` casts and the recursive segment tree were kept as
written.

The same run also gave `pub fn get_results` the effects `with
receives(Channel) suspends`, which it does not have: it touches no
channel. `karac check` passes with them, so nothing flags the
over-declaration. A 12-line function that walks an untyped
`BTreeSet::new()` with `range(x + 1..).next()` gets the same clause; with
the set's type written, or with `SortedSet.new()` written directly, it
does not. The effects seem to be worked out while the receiver's type is
still unknown, and `.next()` is taken for a channel receive. That is a
`karac fix` gap, held for the compiler. The arm keeps the clause as
`karac fix` left it, and every lane prints the right output with it.
