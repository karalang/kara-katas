# 3160. Find the Number of Distinct Colors Among the Balls

You are given an integer `limit` and a 2D array `queries` of size
`n x 2`. There are `limit + 1` balls with distinct labels in the range
`[0, limit]`, and initially all balls are uncoloured. For every query
`[x, y]`, you mark ball `x` with the colour `y`. After each query, you
need to find the number of distinct colours among the balls. Return an
array `result` of length `n`, where `result[i]` denotes the number of
distinct colours after the i-th query. Uncoloured balls do not count as
a colour.

```
limit = 4, queries = [[1,4],[2,5],[1,3],[3,4]]        ->  [1, 2, 2, 3]
limit = 4, queries = [[0,1],[1,2],[2,2],[3,4],[4,5]]  ->  [1, 2, 2, 3, 4]
```

**Constraints:** `1 <= limit <= 10^9`, `1 <= n <= 10^5`,
`0 <= queries[i][0] <= limit`, `1 <= queries[i][1] <= 10^9`.

## Approaches

With up to 10^9 balls and colours nothing can be indexed by label
directly; only the balls and colours the queries name matter. A
colour's count of balls is all that says whether it is still present.

| file | mechanism |
|---|---|
| `colours.kara` ★ | two `Map`s, each ball's colour and each colour's count of balls; a recoloured ball gives its old colour back first, the colour removed when its count reaches 0, so the answer is the second map's length. O(q) |
| `colours_compress.kara` | every ball and colour the queries name sorted, deduplicated and replaced by its rank through `binary_search`, so plain vectors stand in for the maps and the distinct colours are a running total. O(q log q) |
| `colours_sets.kara` | each colour holds the `Set` of balls painted it, taken out of the `Map` and put back after each change; a recoloured ball leaves its old colour's set, an emptied set is dropped, and the answer is the colours still holding a set. O(q) |
| `colours_sorted.kara` | the ★ arm's bookkeeping on `SortedMap`s, the counts changed in place through `get_mut`, and the old colour taken from what `insert` returns. O(q log q) |
| `colours_solution.kara` | a Rust solution as LeetCode's Rust users write it: two `HashMap`s, `*cnt.entry(y).or_insert(0) += 1`, the old colour's count lowered through `get_mut` and removed at 0; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; four runs
of 100000 queries, the constraints' most (balls and colours up to 10^9;
balls up to 10^9 and 10 colours; 10 balls and colours up to 10^9; 100
balls and 100 colours), each run's answers summed and folded into a
checksum; then 3000 random runs of 1 to 10 queries over 1 to 5 balls
and colours, folded likewise. `colours.py` mirrors the ★ arm, and its
output is byte-identical.

```
[1, 2, 2, 3] [1, 2, 2, 3, 4]
4999867512 (302994460) 999904 (114018359) 999904 (922172193) 6345948 (349366042)
3000 random runs: 23791 in all, checksum 256257887
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: after each query, every ball's colour is its last paint
among the queries so far, found by scanning them back from the newest,
and the colours found are sorted, deduplicated and counted. It draws
2000 random runs of 1 to 10 queries over 1 to 5 balls and 1 to 5
colours, all before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | every colour raised by 7: the same answers |
| P3 | every ball `b` renamed `3 b + 1`: the same answers |
| P4 | every query asked twice in a row: every answer twice in a row |
| P5 | every answer at least 1, at most one more than the one before, and at most the balls painted so far |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 runs, answer sum 16008: checksum
413999341, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same runs, each prefix of queries
replayed into a dict and its distinct values counted, gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. Two first mutants stopped the differential with
an unwrap of None under both backends and were swapped for the M2 and M7
listed below: the ★ arm's count reset to 1 by each new ball, and the
sorted arm's leaving ball taking two off its colour, each removed a
colour while balls still held it, and the next ball to leave that
colour found no count to lower.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a colour kept when its last ball leaves | P1 1064, P5 809, P6 1064 |
| M2 | ★: the balls painted counted instead of the colours | P1 1154, P6 1154 |
| M3 | compress: a colour left empty still counted | P1 1368, P4 2000, P5 1222, P6 1368 |
| M4 | compress: every ball painted counted as a new colour | P1 1154, P4 1154, P5 923, P6 1154 |
| M5 | sets: an emptied colour kept | P1 1064, P5 809, P6 1064 |
| M6 | sets: a recoloured ball left in its old colour | P1 1064, P5 809, P6 1064 |
| M7 | sorted: a colour kept when its last ball leaves | P1 1064, P5 809, P6 1064 |
| M8 | sorted: a new colour counted with two balls | P1 1064, P5 809, P6 1064 |
| M9 | solution: the balls painted counted instead of the colours | P1 1154, P6 1154 |
| M10 | solution: a new colour counted with two balls | P1 1064, P5 809, P6 1064 |

## Benchmarks

The bench runs the ★ arm on the four runs of 100000 queries above, all
drawn before any is answered, each answered 30 rounds over, in all five
languages (C over a hand-written open-addressing map, Rust and Go over
their standard hash maps). Every implementation prints `4 runs of 100000
queries, 30 rounds: 150246398040 in all, checksum 591040596`.

BENCHTAB

## Verification

All five arms print the same output as `colours.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. No arm prints a `Map` walk, so the
output does not depend on hash order. `karac check` reports nothing on
any of them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

`colours_sorted.kara` was written with a statement `match` whose `None`
arm was a bare `balls_of.insert(colour, 1)`, an `Option[i64]` against
the `Some` arm's `()`; `karac check` refused it with E0212 (type mismatch
in branches), saying the value is not used and the call can be made a
block, and `karac fix` made the arm `None => { balls_of.insert(colour,
1); }`, reporting 2 fixes; a second run found nothing left. The other
arms and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 23 fixes; a second run found nothing left. The `use
std::collections::HashMap;` line was dropped and `struct Solution {}`
added; `Vec<Vec<i32>>` and `Vec<i32>` became `Vec[Vec[i32]]` and
`Vec[i32]`; `HashMap::new()` became `Map.new()` and `Vec::new()` became
`Vec.new()`; `if let Some(&v) = g.get(&x)` became `if let Some(v) =
g.get(x).cloned()`, and `cnt.get_mut(&v)` and `cnt.remove(&v)` lost
their `&`; and in the glue `Vec<Vec<i32>>` became `Vec[Vec[i32]]`, each
`|&v|` and `|&a|` became `|v|` and `|a|`, and `Solution::` became
`Solution.`. The `*cnt.entry(y).or_insert(0) += 1`, the `cnt.len() as
i32`, and the casts in the glue were kept as written.
