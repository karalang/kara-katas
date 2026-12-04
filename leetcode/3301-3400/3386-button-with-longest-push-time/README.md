# 3386. Button with Longest Push Time

You are given `events`, where `events[i] = [index, time]` says the
button `index` was pressed at `time`, sorted by time. A press takes the
time since the press before it; the first takes its own time. Return
the index of the button whose press took longest; on a tie, the
smallest index.

```
events = [[1,2],[2,5],[3,9],[1,15]]  ->  1
events = [[10,5],[1,7]]              ->  10
```

**Constraints:** `1 <= events.length <= 1000`, `1 <= index, time <=
10^5`, the events sorted by time.

## Approaches

| file | mechanism |
|---|---|
| `button.kara` ★ | one walk over the events, each press's time the gap since the press before, the first one's its own time; the longest kept with its button, a tie going to the smaller index. O(n) |
| `button_windows.kara` | the press times as pairs of a button and its time, the first from time 0 and the rest from `windows(2)`, chained together; the answer from `min_by_key` on the time negated and the button. O(n) |
| `button_fold.kara` | a `fold` carrying the time of the last press and the best time and button so far as a tuple, each step a `match` on the two times' `cmp`. O(n) |
| `button_tally.kara` | each button's own longest press in a `SortedMap`, through `entry(..).or_insert(..)` and `*held = max(*held, took)`; then the longest of all, and the first button in index order to have held it, found with `find`. O(n log n) |
| `button_solution.kara` | a Rust solution as LeetCode's Rust users write it: `let (mut ans, mut mx) = (events[0][0], events[0][1]);`, an indexed loop from 1, and the tie broken in the same `if` as a longer time; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one event, a tie the smaller index wins, and one button pressed
every time), on one line; then 1000 events, the constraints' most,
buttons up to `10^5` and times up to `10^5` (random gaps of 1 to 100,
every gap 100 so the smallest index of all wins, and gaps of `1 + i /
10` so the smallest index among the last ten wins), on one line; then
2000 random arrays of 1 to 20 events, buttons up to 1 to 10 and gaps up
to 1 to 5, folded into a sum and a checksum. `button.py` mirrors the ★
arm, and its output is byte-identical.

```
[1, 10, 7, 2, 3]
[4247, 14, 627]
2000 random arrays: sum 3964, checksum 195213093
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every press's time, the first's its own time and each
other's the gap since the press before; the longest of those times; and
the smallest index among the presses that took it. It draws 2000 random
arrays of 1 to 10 events, buttons up to 1 to 6 and gaps up to 1 to 4,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | one of the buttons pressed |
| P3 | every button renamed `2 * index + 1`: the answer renamed the same way |
| P4 | every time tripled: the same answer |
| P5 | button 1000 pressed after a gap longer than any press: 1000 |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 3350: checksum 288054380, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a tie going to the larger index | P1 991, P6 991 |
| M2 | ★: the first press timed from the start of the walk as 0 | P1 211, P6 211 |
| M3 | windows: the first press timed as 1 | P1 145, P4 66, P6 145 |
| M4 | windows: the time negated no more, so the shortest wins | P1 633, P5 2000, P6 633 |
| M5 | fold: a tie keeping the newer press | P1 608, P6 608 |
| M6 | fold: the last time never moved on after a shorter press | P1 350, P6 350 |
| M7 | tally: each button keeping its latest time, not its longest | P1 253, P6 253 |
| M8 | tally: the last button with the longest time taken | P1 991, P6 991 |
| M9 | solution: a tie never moving the answer | P1 585, P6 585 |
| M10 | solution: each gap taken one short | P1 515, P4 89, P5 202, P6 515 |

## Benchmarks

The bench runs the ★ arm on 1000 events, the constraints' most, buttons
up to `10^5` and gaps of 1 to 100, drawn once; then 60000 rounds, the
r-th giving one press a new button and a new time between its
neighbours, and answering again, in all five languages. Every
implementation prints `60000 rounds over 1000 events: sum 994711023,
checksum 253463421`. Kāra, Rust and Go keep each event as a vector of
two, as LeetCode gives them; C as a row of a 1000 by 2 array.

BENCHTAB

## Verification

All five arms print the same output as `button.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `let (index, took) =
(events[i][0], events[i][1] - events[i - 1][1]);`, a `fold` from `(0,
-1, 0)` whose closure destructures its state as `|(last, best, index),
e|` and returns a tuple from each arm of `match took.cmp(best)`, and a
`SortedMap` written through `let held = ..entry(e[0]).or_insert(took);
*held = max(*held, took);`, then read with `values().max()` and
`iter().find(|(_, held)| held == top).map(|(index, _)| index)`. The
windows arm, written `events.windows(2).map(..)` as in Rust, drew
E0236: Kāra's `windows` returns a `Vec` of views, walked lazily only
through `into_iter()` or a `for`; `karac fix` wrote
`events.windows(2).into_iter().map(..)`. Its `[first].iter().cloned()
.chain(rest)` and `min_by_key(|(index, took)| (-took, index))` passed
as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 19 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `let (mut ans,
mut mx) = ..` became `let mut (ans, mx) = ..`; `||` became `or` and
`&&` `and`; and in the glue `&Vec<Vec<i64>>` became `ref`, `|&x|` lost
its `&`, `Solution::` became `Solution.` and the closing `as i64` was
dropped. `d > mx`, `events[i][0] < ans` on `i32`s, and the indexed loop
`for i in 1..events.len()` passed as written.
