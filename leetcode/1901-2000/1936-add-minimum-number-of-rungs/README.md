# 1936. Add Minimum Number of Rungs

You are given a strictly increasing integer array `rungs` that
represents the height of rungs on a ladder. You are currently on the
floor at height 0, and you want to reach the last rung. You are also
given an integer `dist`. You can only climb to the next highest rung if
the distance between where you are currently at (the floor or on a rung)
and the next rung is at most `dist`. You are able to insert rungs at any
positive integer height if a rung is not already there. Return the
minimum number of rungs that must be added to the ladder in order for
you to climb to the last rung.

```
rungs = [1,3,5,10], dist = 2  ->  2
rungs = [3,6,8,10], dist = 3  ->  0
rungs = [3,4,6,7], dist = 2   ->  1
```

**Constraints:** `1 <= rungs.length <= 10^5`, `1 <= rungs[i] <= 10^9`,
`1 <= dist <= 10^9`; `rungs` is strictly increasing.

The arms are `fn add_rungs(rungs: Vec[i64], dist: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `add_rungs.kara` ★ | each gap `g` from the rung below, the floor first, needs `(g - 1) / dist` rungs added. O(n) |
| `add_rungs_ceil.kara` | a gap takes `ceil(g / dist)` steps and one fewer rungs, the steps folded over the rungs with the one below carried in the accumulator. O(n) |
| `add_rungs_windows.kara` | the floor put under the rungs, and each neighbouring pair's gap turned into the rungs it needs through `windows(2)`. O(n) |
| `add_rungs_search.kara` | for each gap, the fewest rungs that make enough steps of `dist` found by a binary search. O(n log g) |
| `add_rungs_solution.kara` | a Rust solution as LeetCode's Rust users write it (`for &r in rungs.iter()`, the gap's rungs summed as `(r - prev - 1) / dist`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 0 1`);
five edges, one rung in reach, one rung at 10^9 with steps of one, one
rung just out of reach, every gap exactly a step, and one rung at 10^9
with a step that reaches it (`0 999999999 2 0 0`); the constraints'
most, 10^5 rungs rising to near 10^9 by random gaps of 1 to 19999, with
steps of 1, 1000 and 10^9 (`the most, to 860858051: 860758051 811170
0`); and 3000 random cases of 1 to 8 rungs with gaps of 1 to 20 and
steps of 1 to 6 (`3000 random cases: checksum 238625372`).
`add_rungs.py` mirrors the ★ arm, and its output is byte-identical;
Python's literal reading, a breadth-first search over the heights with
each height that is not a rung costing one, agrees with it on every
case. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★ and search arms and the harness check clean as
first written. The ceil arm was refused by check with E0200, "expected
'i64', found 'ref i64'", at the fold's tail `(r, added + steps - 1)`:
the block's `let steps = (r - below + dist - 1) / dist` had already made
the accumulator's literal an `i64`, and the `ref i64` item was not read
as its value there, though core-semantics §5.10 reads it so and the same
closure as one expression was accepted. That was a compiler gap, fixed
in karac and recorded as B-2026-12-02-224; the arm stays as first
written. The windows arm called `.map` on `windows(2)`, which returns a
`Vec`; `karac fix` adds `.into_iter()`, 1 fix. The Rust solution takes 7
fixes by `karac fix`'s count, and its diff is: `struct Solution {}`
added; `Vec<i32>` to `Vec[i32]`; `let mut prev = 0` and `let mut ans =
0` typed `i32`; `for &r in` to `for r in`; and in the harness, the
answer's `as i64` dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the fewest added rungs to stand at each height, from the
floor up, each step at most `dist` and never past an existing rung, a
height that is not a rung costing one. It runs 2000 random cases drawn
as the harness's random ones are. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | every height and the step scaled by 3 give the same answer |
| P3 | with the added rungs put in, none more are needed, and there are exactly as many as the answer |
| P4 | the climb to the first rung plus the rest of the ladder from it |
| P5 | no more than with a step one shorter, none with a step that reaches the top, and with steps of one every missing height |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 71259897,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a gap's rungs counted as `g / dist`, one too many when the gap is a whole number of steps | P1 1445, P3 1966, P5 2000, P6 5780 |
| M2 | ★: the rung below kept one short of the rung climbed | P1 1208, P3 1916, P4 693, P5 1749, P6 4832 |
| M3 | ceil: a gap's steps rounded up from one past it | P1 1445, P3 1966, P5 2000, P6 1445 |
| M4 | ceil: a gap's steps counted as its rungs | P1 2000, P3 2000, P5 2000, P6 2000 |
| M5 | windows: the floor put at height 1 | P1 736, P2 736, P3 736, P4 666, P5 2000, P6 736 |
| M6 | windows: a gap's rungs counted from one past its top | P1 1773, P2 1458, P3 1976, P5 2000, P6 1773 |
| M7 | search: a step count that just reaches the gap refused | P1 1445, P3 1966, P5 2000, P6 1445 |
| M8 | search: at least one rung added for every gap | P1 986, P3 2000, P5 2000, P6 986 |
| M9 | solution: the gap divided by a step one longer | P1 1733, P2 1640, P3 1733, P5 1984, P6 1733 |
| M10 | solution: every rung raised by one on the way to `i32` | P1 817, P3 1763, P4 693, P5 2000, P6 817 |

## Benchmarks

The bench builds ten ladders of 10^5 rungs, rising by random gaps of 1
to 19999, once, and makes 1000 calls of the ★ arm, each on the ladder
the checksum so far picks with a step of 1 to 10^4. Every implementation
walks the rungs once with the same floor division, and prints `1000
calls: checksum 240356610`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a
machine shared with a test run, Kāra takes 0.23 s against Rust's 0.22 s
(0.18 s with overflow checks on), C's 0.21 s and Go's 0.27 s; Python
takes 5.0 s.
