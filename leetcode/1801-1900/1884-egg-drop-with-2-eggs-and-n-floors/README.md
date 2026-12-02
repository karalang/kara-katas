# 1884. Egg Drop With 2 Eggs and N Floors

You are given two identical eggs and you have access to a building with
`n` floors labeled from `1` to `n`. You know that there exists a floor
`f` where `0 <= f <= n` such that any egg dropped at a floor higher than
`f` will break, and any egg dropped at or below floor `f` will not
break. In each move, you may take an unbroken egg and drop it from any
floor `x` (where `1 <= x <= n`). If the egg breaks, you can no longer
use it. However, if the egg does not break, you may reuse it in future
moves. Return the minimum number of moves that you need to determine
with certainty what the value of `f` is.

```
n = 2      ->  2
n = 100    ->  14
```

**Constraints:** `1 <= n <= 1000`.

The arms are `fn two_egg_drop(n: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `two_egg_drop.kara` ★ | `k` drops settle k (k + 1) / 2 floors, the first egg going `k` floors up, then `k - 1`, and so on, the second walking the gap below a break; the least such `k`, counted up. O(sqrt n) |
| `two_egg_drop_table.kara` | the fewest drops for each count of eggs and floors, by recursion over the floor of the first drop, the answers kept in a table. O(n^2) |
| `two_egg_drop_moves.kara` | the most floors `m` drops settle with one egg and with two, kept in an `Array`, `m` raised until two eggs cover the building. O(sqrt n) |
| `two_egg_drop_sqrt.kara` | the root of k (k + 1) / 2 = n in `f64`, rounded up, then moved to the exact integer by two repair loops. O(1) |
| `two_egg_drop_solution.kara` | a Rust solution as LeetCode's Rust users write it (a table over the heights, each the best first drop's worse outcome), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`2 14`);
seven edges, one floor, and either side of the triangular numbers 3, 6
and 10, the most floors 2, 3 and 4 drops settle (`1 2 3 3 4 4 5`); the
constraints' most, 1000 floors, and either side of 990 = 44 * 45 / 2
(`the most: 45 44 45 44`); and every height from 1 to 300 floors (`every
height from 1 to 300: 4900 drops in all, checksum 841943533`).
`two_egg_drop.py` mirrors the ★ arm, and its output is byte-identical; a
Python search over the first drop's floor for every count of candidate
floors, the worse outcome taken, agrees with it for every height from 1
to 1000. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 6 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `n as usize` to `n as i64`, as an index is
an `i64`; `vec![0; n + 1]` to `Vec.filled(n + 1, 0)`;
`std::cmp::max(..)` to the free `max(..)`; and in the harness,
`Solution::` to `Solution.` and an `as i64` dropped. The solution takes
and gives an `i32`, so its harness narrows the height. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the fewest drops that find `f` for certain when it is known
to lie between two floors with some eggs left, an egg dropped from floor
`x` breaking above `f` and leaving the floors below `x` and an egg
fewer, and otherwise reused and leaving `x` and the floors above, each
choice of `x` tried and its worse outcome taken. One table of those
answers, by eggs and the two floors, serves every height. It runs every
height from 1 to 200 floors. Each arm meets six properties on each
height:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | a floor more needs no fewer drops, and at most one more |
| P3 | the answer's drops cover the building, k (k + 1) / 2 >= n, and one fewer do not |
| P4 | no more drops than floors, and at least the square root of the floors |
| P5 | the most floors the answer's drops settle take that many drops, and one floor more takes one more |
| P6 | the ★ arm's answer |

It checks clean as first written. All 6,000 checks pass on every arm:
`200 heights: checksum 917208567, 6000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same heights, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. Each was the
first edit tried but the sqrt arm's: two edits to its formula, the root
taken of 8n rather than 8n + 1, and rounded down rather than up, were
tried first and survive, as its repair loops move the count back to the
exact one. Those loops are where its answer is decided, and both of its
edits here are to one of them.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a count that covers the building exactly taken as one short | P1 19, P3 19, P4 1, P5 200, P6 76 |
| M2 | ★: `k` drops credited with one gap fewer, k (k - 1) / 2 floors | P1 200, P3 200, P4 2, P5 200, P6 800 |
| M3 | table: one egg taken to settle a floor fewer than it has | P1 181, P3 181, P4 2, P5 200, P6 181 |
| M4 | table: each drop scored by its better outcome, not its worse | P1 199, P3 199, P4 199, P5 200, P6 199 |
| M5 | moves: the egg counts updated upward, so two eggs read this drop's one-egg count | P1 181, P3 181, P4 2, P5 200, P6 181 |
| M6 | moves: the drops stopped once one egg would cover the building | P1 198, P3 198, P5 199, P6 198 |
| M7 | sqrt: the repair loop taking a count that covers the building exactly as one short | P1 19, P3 19, P4 1, P5 200, P6 19 |
| M8 | sqrt: the repair loop testing k^2 / 2 floors, not k (k + 1) / 2 | P1 100, P3 100, P4 1, P5 200, P6 100 |
| M9 | solution: each height first taken as one drop fewer than its floors | P1 20, P3 20, P4 2, P5 200, P6 20 |
| M10 | solution: the floors below a break counted one too many | P1 180, P3 180, P5 199, P6 180 |

## Benchmarks

The bench makes 10^7 calls of the ★ arm, each call's height from 1 to
1000 floors drawn from the checksum so far. It checks clean as first
written. Every implementation prints `10000000 calls: checksum
845099830`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.41 s against Rust's 0.36 s (0.44 s with overflow checks
on), C's 0.38 s and Go's 0.50 s; Python takes 22.9 s.
