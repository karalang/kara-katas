# 2959. Number of Possible Sets of Closing Branches

There is a company with `n` branches across the country, some of which
are connected by roads. Initially, all branches are reachable from
each other by traveling some roads.

The company has realized that they are spending an excessive amount of
time traveling between their branches. As a result, they have decided
to close down some of these branches (**possibly none**). However, they
want to ensure that the remaining branches have a distance of at most
`maxDistance` from each other.

The **distance** between two branches is the **minimum** total
traveled length needed to reach one branch from another.

You are given integers `n`, `maxDistance`, and a **0-indexed** 2D array
`roads`, where `roads[i] = [u_i, v_i, w_i]` represents the
**undirected** road between branches `u_i` and `v_i` with length `w_i`.

Return *the number of possible sets of closing branches, so that any
branch has a distance of at most* `maxDistance` *from any other*.

**Note** that, after closing a branch, the company will no longer have
access to any roads connected to it.

**Note** that, multiple roads are allowed.

```
n = 3, maxDistance = 5, roads = [[0,1,2],[1,2,10],[0,2,10]]          ->  5
n = 3, maxDistance = 5, roads = [[0,1,20],[0,1,10],[1,2,2],[0,2,2]]  ->  7
n = 1, maxDistance = 10, roads = []                                  ->  2
```

**Constraints:** `1 <= n <= 10`; `1 <= maxDistance <= 10^5`; `0 <=
roads.length <= 1000`; `roads[i].length == 3`; `0 <= u_i, v_i <= n -
1`; `u_i != v_i`; `1 <= w_i <= 1000`; all branches are reachable from
each other by traveling some roads.

The harness's random roads need not connect every branch; the arms
read a set whose kept branches cannot reach each other as not fitting,
which is what the distance limit says.

## Approaches

| file | mechanism |
|---|---|
| `branches.kara` ★ | every set of branches kept, as a bitmask, and Floyd-Warshall over the roads between kept branches, through kept branches only; the set counts when every kept pair is within the limit. O(2^n (n^3 + m)) |
| `branches_dijkstra.kara` | an adjacency list, and for each set a Dijkstra search with a `PriorityQueue` from every kept branch, walking only kept branches, the set dropped at the first kept branch out of reach. O(2^n n m log m) |
| `branches_bellman.kara` | for each set, the roads between kept branches filtered once, then relaxed from every kept branch up to n - 1 times, stopping when a pass changes nothing. O(2^n n^2 m) |
| `branches_chosen.kara` | every choice by recursion, each branch kept or closed in turn into a `Vec` of kept branches, then Floyd-Warshall over a matrix of just those, a `Map` from branch to place. O(2^n (k^3 + m)) |
| `branches_solution.kara` | a Rust solution as LeetCode's Rust users write it: every mask, a `vec![vec![i32::MAX / 2; n]; n]` matrix, Floyd-Warshall through kept branches, and a `'outer:` labelled check of every kept pair, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10
branches, LeetCode's most, with 20 random roads up to 1000 long,
LeetCode's longest, at every limit from 0 to 4000 by 500; then a total
and a checksum over 1000 random cases of 2 to 8 branches with 0 to 16
roads up to 10 or 1000 long and a limit up to three times that.
`branches.py` mirrors the ★ arm and its output is byte-identical.

```
5 7 2
[11, 44, 111, 242, 296, 329, 348, 349, 350]
1000 random cases: 19607 sets, checksum 236895708
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of branches kept, and for every pair of kept
branches every simple path between them through kept branches walked,
the shortest compared with the limit, and a pair with no path refused.
It draws 600 random cases of 1 to 6 branches with 0 to 10 roads up to
10 long and a limit up to 30, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the roads listed backwards, each with its ends swapped: the same count |
| P3 | every road twice as long and the limit doubled: the same count |
| P4 | the limit one higher: no fewer sets |
| P5 | at least n + 1 (no branch, or one), at most 2^n |
| P6 | each arm agrees with at least three of the other four |

The differential prints `600 cases, 5538 sets: checksum 574748795,
18000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same cases gives the same total and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M2 replaces a first try that let closed
branches serve as vias, which changes nothing: no road to a closed
branch enters the table, so a path through one is never shorter. M8
replaces a first try that never took a kept branch back off the list,
which grew the list so fast that the interpreter ran past ten minutes.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a branch's distance to itself left unset | P1 600, P5 411, P6 600 |
| M2 | ★: closed branches held to the limit too | P1 502, P5 502, P6 502 |
| M3 | dijkstra: the search walks closed branches | P1 214, P6 214 |
| M4 | dijkstra: an entry at its own distance skipped | P1 415, P6 415 |
| M5 | bellman: each road relaxed one way only | P1 344, P6 344 |
| M6 | bellman: a road kept when only its first end is | P1 129, P2 152, P6 129 |
| M7 | chosen: no path through a third branch | P1 214, P6 214 |
| M8 | chosen: the empty set left out | P1 600, P5 185, P6 600 |
| M9 | solution: each road entered one way only | P1 344, P6 344 |
| M10 | solution: a pair exactly at the limit refused | P1 92, P5 18, P6 92 |

## Benchmarks

The bench draws 100 networks of 10 branches with 30 roads up to 1000
long and a limit up to 3000, all first, then answers each twice by the
★ arm in all five languages, each answer folded into the checksum.
Every implementation prints `100 networks of 10 branches, 2 rounds:
checksum 834609365`.

BENCHTAB

## Verification

All five arms print the same output as `branches.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
the ★ arm's `kept` closure over the mask, the Dijkstra arm's `while let
Some((d, at)) = queue.pop()` over a `PriorityQueue[(i64, i64)]`, the
chosen arm's `if let (Some(i), Some(j)) = (place.get(..), place.get(..))`,
and the differential's `for (a, b) in [(road[0], road[1]), (road[1],
road[0])]` over an array literal of tuples.

LeetCode's Rust template took 24 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `n as usize` and the `as usize`
casts became `as i64`; `vec![vec![i32::MAX / 2; n]; n]` became
`Vec.filled(n, Vec.filled(n, i32.MAX / 2))`; `for r in &roads` became
`for r in ref roads`; `&&` became `and`; the `&Vec<Vec<i64>>` parameter
became `ref Vec[Vec[i64]]`; `Solution::` took `.`, `|&x|` lost its `&`,
and the wrapper's widening `as i64` went. The `'outer:` label with
`break 'outer;`, and `mask >> u & 1 == 1` with Rust's precedence,
passed as written.
