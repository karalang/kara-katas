# 3178. Find the Child Who Has the Ball After K Seconds

You are given two positive integers `n` and `k`. There are `n` children
numbered from `0` to `n - 1` standing in a queue in order from left to
right. Initially, child `0` holds a ball and the direction of passing
the ball is towards the right direction. After each second, the child
holding the ball passes it to the child next to them. Once the ball
reaches either end of the line, i.e. child `0` or child `n - 1`, the
direction of passing is reversed. Return the number of the child who
receives the ball after `k` seconds.

```
n = 3, k = 5  ->  1
n = 5, k = 6  ->  2
n = 4, k = 2  ->  2
```

**Constraints:** `2 <= n <= 50`, `1 <= k <= 50`.

## Approaches

The ball goes out to child `n - 1` and back to child 0 in `2 (n - 1)`
seconds, and then repeats.

| file | mechanism |
|---|---|
| `child.kara` ★ | `r = k mod 2 (n - 1)`: child `r` on the way out, `2 (n - 1) - r` on the way back. O(1) |
| `child_walk.kara` | the `k` seconds played out one pass at a time, the direction turned before a pass would leave the line. O(k) |
| `child_fold.kara` | the seconds folded over a (child, direction) pair, the direction flipped on reaching either end. O(k) |
| `child_tent.kara` | over one period the position is a tent, `(n - 1) - abs(r - (n - 1))`. O(1) |
| `child_solution.kara` | a Rust solution as LeetCode's Rust users write it: the ★'s arithmetic on `i32`, `k` reduced by `(n - 1) * 2` and an `if`/`else` on `k < n`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples and three
more (`n = 2, k = 7`, the ball going back and forth; `n = 10, k = 9`,
the ball just at the far end; `n = 10, k = 18`, the ball back at the
start); then every `n` from 2 to 50 with every `k` from 1 to 50, the
whole of the constraints, folded into a checksum. `child.py` mirrors the
★ arm, and its output is byte-identical.

```
[1, 2, 2, 1, 9, 0]
2450 pairs: index sum 33357, checksum 173830456
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the ball's path is written out child by child, to the
far end and back again, as many times as `k` seconds need, and the child
at second `k` is read off it. It takes every `n` from 2 to 50 with every
`k` from 1 to 50, the whole of the constraints, rather than a random
draw.

| | property |
|---|---|
| P1 | the child is the literal reading's |
| P2 | `k` one period, `2 (n - 1)`, later: the same child |
| P3 | the time run backwards, `k` made `2 (n - 1) (k + 1) - k`: the same child |
| P4 | one second more: a neighbour |
| P5 | a child in the line, as far from child 0 as `k` is from even |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2450 pairs, index sum 33357: checksum
173830456, 73500 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same pairs, the same path written
out as lists, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: second n still counted on the way out | P1 92, P3 188, P4 92, P5 92, P6 92 |
| M2 | ★: the way back one child short | P1 767, P3 2244, P4 156, P5 767, P6 767 |
| M3 | walk: the turn at the far end one child late | P1 1072, P2 2249, P3 2211, P5 95, P6 1072 |
| M4 | walk: the ball never turned back | P1 1225, P2 2450, P3 2450, P5 1225, P6 1225 |
| M5 | fold: no turn at child 0 | P1 600, P2 2450, P3 2450, P5 600, P6 600 |
| M6 | fold: the ball starting at child 1 | P1 2450, P2 50, P3 2294, P5 2450, P6 2450 |
| M7 | tent: the tent one child too tall | P1 2450, P5 2450, P6 2450 |
| M8 | tent: the period taken as n - 1 | P1 846, P3 2150, P4 183, P5 450, P6 846 |
| M9 | solution: the period taken as 2 n | P1 472, P2 2293, P3 2213, P5 62, P6 472 |
| M10 | solution: the way back two children off | P1 767, P3 2244, P4 62, P5 92, P6 767 |

## Benchmarks

The bench runs the ★ arm on every `n` from 2 to 50 with 50 values of
`k` from 1 to 50, 9000 rounds over, each round's `k` shifted by the
round so that no two rounds ask the same, in all five languages. Every
implementation prints `2450 pairs, 9000 rounds: index sum 300213000,
checksum 934966198`.

BENCHTAB

## Verification

All five arms print the same output as `child.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 3 fixes; a second run found nothing left. `struct
Solution {}` was added, and in the glue `Solution::` became `Solution.`
and the `as i64` on the result was dropped. The `n as i32` and `k as
i32` casts were kept as written.
