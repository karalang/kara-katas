# 3245. Alternating Groups III

There are some red and blue tiles arranged circularly. You are given
an array of integers `colors` and a 2D integers array `queries`. The
color of tile `i` is represented by `colors[i]`: `colors[i] == 0` means
that tile `i` is **red**, and `colors[i] == 1` means that tile `i` is
**blue**. An **alternating** group is a contiguous subset of tiles in
the circle with **alternating** colors (each tile in the group except
the first and last one has a different color from its **adjacent**
tiles in the group). You have to process queries of two types:
`queries[i] = [1, size_i]`, determine the count of **alternating**
groups with size `size_i`; `queries[i] = [2, index_i, color_i]`, change
`colors[index_i]` to `color_i`. Return an array `answer` containing the
results of the queries of the first type in order. Since `colors`
represents a **circle**, the **first** and the **last** tiles are
considered to be next to each other.

```
colors = [0, 1, 1, 0, 1], queries = [[2, 1, 0], [1, 4]]              ->  [2]
colors = [0, 0, 1, 0, 1, 1], queries = [[1, 3], [2, 3, 0], [1, 5]]   ->  [2, 0]
```

**Constraints:** `4 <= colors.length <= 5 * 10^4`, `0 <= colors[i] <=
1`, `1 <= queries.length <= 5 * 10^4`, `queries[i][0] == 1` or
`queries[i][0] == 2`; for `queries[i][0] == 1`: `queries[i].length ==
2`, `3 <= queries[i][1] <= colors.length - 1`; for `queries[i][0] ==
2`: `queries[i].length == 3`, `0 <= queries[i][1] <= colors.length -
1`, `0 <= queries[i][2] <= 1`.

## Approaches

Call edge `i` the pair of tiles `i` and `i + 1` round the circle, and
a break an edge whose two tiles share a colour. Between two breaks
lies a run of alternating tiles, and a run of length `L` holds `L - s +
1` groups of size `s` when `L >= s`. With no break the whole circle
alternates and every tile starts a group. Recolouring a tile flips the
two edges at it, and each flip splits one run in two or joins two.

| file | mechanism |
|---|---|
| `groups.kara` ★ | the breaks in a `SortedSet`, the breaks either side of an edge by `range(0, p).next_back()` and `range_from(p + 1).next()`; two Fenwick trees over run lengths count the runs of each length and their total, so a count is two suffix sums. O((n + q) log n) |
| `groups_tree.kara` | a `SortedMap` from each break to the length of the run after it, so a new break cuts the run of the break before it (`lower`) and a removed one hands its run back; the lengths in a recursive segment tree. O((n + q) log n) |
| `groups_blocks.kara` | the breaks in a plain sorted `Vec`, placed by `partition_point` and shifted by `insert` and `remove`; the lengths in square-root blocks. O(n) a change at worst, O(sqrt n) a count |
| `groups_rank.kara` | no sorted container: the breaks are 1s in a Fenwick tree over the edges, and the break before or after an edge is found by rank, descending the tree for the k-th 1; the lengths in two more Fenwick trees. O((n + q) log n) |
| `groups_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `BTreeSet<usize>` of breaks and a `Fenwick` struct with `i & i.wrapping_neg()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's two examples and two more
(an alternating circle, whole, broken and mended, and a circle all of
one colour recoloured), one line each; 50000 tiles and 50000 queries,
the constraints' most (random colours and queries, an alternating
circle with every tenth query a recolouring, and the same circle with
one tile recoloured back and forth between counts), each folded to the
number of counts and a checksum; then 3000 random cases of 4 to 20
tiles and 1 to 30 queries, folded into a checksum. `groups.py` mirrors
the ★ arm, with a sorted list and `bisect` for the set, and its output
is byte-identical.

```
[2]
[2, 0]
[6, 6, 3, 6]
[0, 1, 0]
(25011, 427150840) (45000, 78007266) (25000, 823700685)
3000 random cases: 23094 counts, sum 16609, checksum 818640627
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each count of groups of size `s`, every tile in
turn is tried as the first of `s` contiguous tiles round the circle,
and kept when each neighbouring pair among them differs. It draws 2000
random cases of 4 to 12 tiles and 1 to 10 queries, a count or a
recolouring on a coin flip, at least one count in each, all before any
arm answers.

| | property |
|---|---|
| P1 | the counts are the literal reading's |
| P2 | every count between 0 and `n` |
| P3 | the last count asked for one size larger: no more groups |
| P4 | every colour swapped, in the tiles and the recolourings: the same counts |
| P5 | the circle turned one tile on, the recolourings following it: the same counts |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, count sum 5002: checksum
791181981, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cases gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each run one group short | P1 1185, P6 1185 |
| M2 | ★: runs exactly as long as the group left out | P1 837, P6 837 |
| M3 | tree: a new break handed the whole run it cuts | P1 1504, P2 1307, P3 48, P5 604, P6 1504 |
| M4 | tree: a node ending at the size skipped | P1 464, P6 464 |
| M5 | blocks: the last length's block counted from its start | P1 10, P6 10 |
| M6 | blocks: a break before all others taking the first as the one before it | P1 263, P2 244, P3 6, P5 310, P6 263 |
| M7 | rank: a run never taken back out of the count | P1 1948, P2 1946, P3 464, P5 559, P6 1948 |
| M8 | rank: a lone break taken for none | P1 1980, P2 649, P5 505, P6 1980 |
| M9 | solution: an unbroken circle counted as no groups | P1 60, P6 60 |
| M10 | solution: the new colour stored before the old breaks are taken away | P1 721, P2 21, P3 5, P6 721 |

Two mutants of the first draft were replaced because they could not
answer. Counting a lone break's run as no tiles at all made the ★ arm
add a run of length 0 to its Fenwick tree, whose `i += i & -i` never
moves from 0; the run hung and was stopped. Finding the k-th break one
place late could do the same in the rank arm, through a gap of 0
between a break and the place past the last edge, so it was swapped
before it ran.

## Benchmarks

The bench runs the ★ arm on 10 cases of 50000 tiles and 50000 queries,
the constraints' most: a nearly alternating circle (about one tile in
64 flipped), then a count of groups of size 3 to 202 or a recolouring
on a coin flip, all drawn before any is answered, in all five
languages. The sorted set of breaks is a `BTreeSet` in Rust, as Kāra's
`SortedSet` is a B-tree, and a sorted array or slice found by binary
search and shifted on each change in C, Go and Python, which have no
sorted set; every language keeps the two Fenwick trees. Every
implementation prints `10 cases of 50000 tiles and 50000 queries:
250333 counts, sum 1574975473, checksum 858745250`.

BENCHTAB

## Verification

All five arms print the same output as `groups.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written: `let mut (c, t) = (0,
0)`, `i & -i` on an `i64`, `range(0, p).next_back()` and `range_from(p +
1).next()` on a `SortedSet`, `lower(p)` and `last()` on a `SortedMap`
and `runs[b] = first` into it, `partition_point`, `insert` and `remove`
on a sorted `Vec`, methods on `mut ref self` that call other methods of
`self` in their arguments, and a `match` with a block arm. Before
writing the ★ arm I tried `s.lower(p)` on a `SortedSet`, which
`SortedMap` has: `karac check` refused it with E0236 "no method 'lower'
on type 'SortedSet'" and no hint, and the `range(..).next_back()` form
Rust users write is what works. The blocks arm's first draft was wrong,
my own bug: when a count's lengths ran past `n` before reaching a block
boundary, it added the last block again. The harness caught it against
the ★ arm (sum 16610 against 16609), and a guard on the block loop fixed
it.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 73 fixes; a second run found nothing left. `use
std::collections::BTreeSet;` was deleted and `BTreeSet<usize>` became
`SortedSet[i64]`; every `usize` became `i64`, and the `as usize` and `as
i64` casts between them were dropped; `vec![0; n + 1]` became
`Vec.filled(n + 1, 0)` and `vec![]` became `Vec.new()`; `&mut self` and
`&self` became `mut ref self` and `self`; a `mut i: usize` parameter
became `i: i64` and a `let mut i = i;`, and `mut colors: Vec<i32>`
became `colors: own Vec[i32]` and a `let mut colors = colors;`;
`self.set.range(..p)` became `range(i64.MIN, p)` and `range(p + 1..)`
became `range_inclusive(p + 1, i64.MAX)`; `remove(&p)` lost its `&`;
`BTreeSet::new()` and `Fenwick::new` became `SortedSet.new()` and
`Fenwick.new`; and in the glue `&Vec<..>` became `ref Vec[..]`, `|&c|`
and `|&v|` lost their `&` and `Solution::` became `Solution.`.
`i.wrapping_neg()`, `.unwrap_or_else(|| ..)`, `if a == b { .. } else {
.. }` as a tail and the `continue` passed as written. The fix also wrote
`with receives(Channel) suspends` on the public
`number_of_alternating_groups`, which the finished function does not do:
on an earlier pass, while `range(p + 1..)` was still refused, the
`.next()` after it was charged a channel receive. The finished program
checks clean with the clause or without it, so nothing takes it out; I
deleted it by hand.
