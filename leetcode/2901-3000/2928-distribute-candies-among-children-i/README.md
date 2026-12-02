# 2928. Distribute Candies Among Children I

You are given two positive integers `n` and `limit`.

Return *the **total number** of ways to distribute* `n` *candies among*
`3` *children such that no child gets more than* `limit` *candies.*

```
n = 5, limit = 2  ->  3    ((1, 2, 2), (2, 1, 2), (2, 2, 1))
n = 3, limit = 3  ->  10
```

**Constraints:** `1 <= n <= 50`; `1 <= limit <= 50`.

The same problem as kata 2927 at its smallest: here the whole input
space is 2500 cases, so the harness answers every one of them, and the
arms are the loops, the table and the search that 2927's sizes rule
out.

## Approaches

| file | mechanism |
|---|---|
| `candies.kara` ★ | the first two children's shares tried in two loops, each up to what is left and the limit, the third taking the rest, counted when the rest is within the limit. O(min(n, limit)^2) |
| `candies_triple.kara` | the statement as a search: every share up to `min(n, limit)` for each of the three children, an iterator chain of `map`, `filter`, `count` and `sum` counting the triples that add up to `n`. O(min(n, limit)^3) |
| `candies_table.kara` | a table over the children: `ways[s]` counts the shares among the children so far that add up to `s`, and each new child takes 0 to `limit` of it. O(n * limit) |
| `candies_recursive.kara` | recursive: the candies handed to the children one at a time, the last child taking all that remain when it may. O(min(n, limit)^2) |
| `candies_solution.kara` | a Rust solution as LeetCode's Rust users write it: `i32` throughout, two nested `for` loops, the third share checked with `(0..=limit).contains(&..)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 50 candies
with a limit of 50, LeetCode's most, of 1 and of 17; then a count of
the cases with no way and a checksum over every case LeetCode allows,
up to 50 candies with a limit up to 50. `candies.py` mirrors the ★ arm
and its output is byte-identical.

```
3 10
1326 0 3
2500 cases: 392 with no way, checksum 300751915
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, in a different shape from any arm: the candies laid in
a row with two bars among them, every place for the two bars tried,
the three runs between them read as the shares, counted where all three
are within the limit. It draws 1800 random cases of 1 to 16 candies
with a limit of 1 to 8, all before any arm answers; P5 asks every arm
for up to 24 candies.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | a limit of at least `n`: `C(n + 2, 2)`, the count with no limit |
| P3 | `n` and `3 limit - n` give the same answer |
| P4 | the limit raised by one: no fewer ways |
| P5 | the answers for every `n` from 0 to `3 limit` add up to `(limit + 1)^3` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases, 507 with no way: checksum
407536094, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python count over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the first share stops one short | P1 1293, P2 1800, P3 1171, P5 1800, P6 1293 |
| M2 | ★: the rest must be under the limit | P1 931, P2 1438, P3 1233, P5 1800, P6 931 |
| M3 | triple: no child may take every candy | P1 485, P2 1800, P3 877, P5 1800, P6 485 |
| M4 | triple: the third share stops one short | P1 1293, P2 1800, P3 1171, P5 1800, P6 1293 |
| M5 | table: two children, not three | P1 1293, P2 1800, P3 1233, P5 1800, P6 1293 |
| M6 | table: every child takes at least one | P1 1011, P2 1800, P3 1193, P5 1800, P6 1011 |
| M7 | recursive: the last child never over the limit | P1 1315, P3 1233, P5 1800, P6 1315 |
| M8 | recursive: the limit only on the last child | P1 1315, P3 1233, P5 1800, P6 1315 |
| M9 | solution: the second share stops one short | P1 1293, P2 1800, P5 1800, P6 1293 |
| M10 | solution: the third child must take one | P1 1011, P2 1800, P3 1233, P5 1800, P6 1011 |

## Benchmarks

The bench answers every case LeetCode allows, 2500 of them, 300 times
round by the ★ arm in all five languages. Every implementation prints
`2500 cases, 300 rounds: checksum 810322612`.

BENCHTAB

## Verification

All five arms print the same output as `candies.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written. The search arm first
looped every share up to the limit alone, 51^3 steps a case, and took
a minute under the interpreter; bounding it by `min(n, limit)`
brought it to 26 seconds.

LeetCode's Rust template took 6 `karac fix` edits, the wrapper
included: `struct Solution {}` came for the `impl`; `contains(&(n - i -
j))` lost its `&` and its parentheses; `Solution::` took `.`; and the
`as i64` on the `i32` result was dropped as a lossless widening.
