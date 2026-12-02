# 2924. Find Champion II

There are `n` teams numbered from `0` to `n - 1` in a tournament; each
team is also a node in a **DAG**.

You are given the integer `n` and a **0-indexed** 2D integer array
`edges` of length `m` representing the **DAG**, where `edges[i] = [ui,
vi]` indicates that there is a directed edge from team `ui` to team
`vi` in the graph.

A directed edge from `a` to `b` in the graph means that team `a` is
**stronger** than team `b` and team `b` is **weaker** than team `a`.

Team `a` will be the **champion** of the tournament if there is no team
`b` that is **stronger** than team `a`.

Return *the team that will be the **champion** of the tournament if
there is a **unique** champion, otherwise, return* `-1`*.*

```
n = 3, edges = [[0, 1], [1, 2]]          ->  0
n = 4, edges = [[0, 2], [1, 3], [1, 2]]  ->  -1
```

**Constraints:** `1 <= n <= 100`; `m == edges.length`; `0 <= m <= n *
(n - 1) / 2`; `edges[i].length == 2`; `0 <= edges[i][j] <= n - 1`;
`edges[i][0] != edges[i][1]`; the input is generated such that if team
`a` is stronger than team `b`, team `b` is not stronger than team `a`,
and such that if team `a` is stronger than team `b` and team `b` is
stronger than team `c`, then team `a` is stronger than team `c`.

## Approaches

| file | mechanism |
|---|---|
| `champion.kara` ★ | a team is beaten exactly when an edge comes into it, so the champion is the only team of in-degree 0, counted in one pass; a second such team means none. O(n + m) |
| `champion_set.kara` | the beaten teams gathered in a `Set` straight from the edges' second ends by `collect`, the teams outside it collected; exactly one makes a champion. O(n + m) |
| `champion_reach.kara` | by reach: in a DAG the champion is the team from which every team can be reached, and with two unbeaten teams none reaches both; a breadth-first walk from each team over a `VecDeque`. O(n (n + m)) |
| `champion_fold.kara` | one `fold` over the edges marks the beaten teams in a `Vec[bool]`, then the unbeaten ones are read with `filter` and `take(2)` and matched on how many came. O(n + m) |
| `champion_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![false; n as usize]` of beaten teams, the unbeaten collected with `collect::<Vec<_>>()` and matched on the slice pattern `[x]`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and a single
team; then how many of 20000 random DAGs of 1 to 100 teams, LeetCode's
most, have no champion, and a checksum. Each DAG is a random order of
strengths with each pair joined from the stronger to the weaker with a
chance of 1 in 1, 3, 20 or 200, its edges shuffled. `champion.py`
mirrors the ★ arm and its output is byte-identical.

```
0 -1 0
20000 random DAGs: 14465 with no champion, checksum 191524131
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each team asked, against every other, whether the edge
list holds an edge from that one to it; the teams with no stronger team
are gathered, and exactly one is the champion. It draws 1800 random
DAGs of 1 to 12 teams, each pair joined with a chance of 1 in 1 to 1 in
4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the edges listed backwards: the same answer |
| P3 | every team `i` relabelled `n - 1 - i`: the champion `n - 1 - c`, or -1 |
| P4 | a team stronger than every other added: that team, `n` |
| P5 | a team with no edges added: -1; and an answer that is not -1 has no edge into it |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 DAGs, 1039 with no champion: checksum
223227980, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the unbeaten teams from the same
draws gives the same count and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a second unbeaten team replaces the first | P1 1039, P3 1039, P5 1800, P6 1039 |
| M2 | ★: the edges counted at their first end | P1 711, P4 1800, P5 587, P6 711 |
| M3 | set: the winners gathered as beaten | P1 711, P4 1800, P5 587, P6 711 |
| M4 | set: any unbeaten team is enough | P1 1039, P3 1039, P5 1800, P6 1039 |
| M5 | reach: reaching all but one is enough | P1 665, P3 627, P4 761, P5 761, P6 665 |
| M6 | reach: the edges walked backwards | P1 711, P4 1800, P5 587, P6 711 |
| M7 | fold: the winners marked as beaten | P1 711, P4 1800, P5 587, P6 711 |
| M8 | fold: only the first unbeaten team looked for | P1 1039, P3 1039, P5 1800, P6 1039 |
| M9 | solution: the slice pattern takes the first of many | P1 1039, P3 1039, P5 1800, P6 1039 |
| M10 | solution: the last team never considered | P1 491, P3 564, P4 1800, P5 761, P6 491 |

## Benchmarks

The bench draws 2000 random DAGs of 100 teams, LeetCode's most, each
pair joined with a chance of 1 in 1, 3, 20 or 200, all first, then
answers each 100 times by the ★ arm in all five languages. Every
implementation prints `2000 DAGs of 100, 100 rounds: checksum 482971`.

BENCHTAB

## Verification

All five arms print the same output as `champion.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written. The differential did
not: its P2 copy of the edges, `edges.iter().rev().collect()`, would
move each `Vec` out of the list it only borrows. The check refused it
(`borrow_projection_copy`), named core semantics §5.10, and its fix
inserted `.cloned()` before `collect`.

LeetCode's Rust template took 17 `karac fix` edits in one run, the
wrapper included. `vec![false; n as usize]` became `Vec.filled(n,
false)`, the cast dropped; `collect::<Vec<_>>()` became a `Vec[i32]`
annotation on the `let`; `[x] => *x` lost its `*`, and `!` became
`not`. The `as usize` on the indices stayed, as did `as_slice()`.
`Vec<..>` became `Vec[..]`, `|&i|` and `|&x|` lost their `&`,
`Solution::` took `.`, the `as i64` widening the answer was dropped,
and `struct Solution {}` came for the `impl`.
