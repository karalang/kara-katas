# 1883. Minimum Skips to Arrive at Meeting On Time

You are given an integer `hoursBefore`, the number of hours you have to
travel to your meeting. To arrive at your meeting, you have to travel
through `n` roads. The road lengths are given as an integer array `dist`
of length `n`, where `dist[i]` describes the length of the `i`th road in
kilometers. In addition, you are given an integer `speed`, which is the
speed (in km/h) you will travel at. After you travel road `i`, you must
rest and wait for the next integer hour before you can begin traveling
on the next road. Note that you do not have to rest after traveling the
last road because you are already at the meeting. For example, if
traveling a road takes 1.4 hours, you must wait until the 2 hour mark
before traveling the next road; if traveling a road takes exactly 2
hours, you do not need to wait. However, you are allowed to skip some
rests to be able to arrive on time, meaning you do not need to wait for
the next integer hour. Note that this means you may finish traveling
future roads at different hour marks. Return the minimum number of skips
required to arrive at the meeting on time, or `-1` if it is impossible.

```
dist = [1,3,2],   speed = 4, hoursBefore = 2     ->  1
dist = [7,3,5,5], speed = 2, hoursBefore = 10    ->  2
dist = [7,3,5,5], speed = 1, hoursBefore = 10    ->  -1
```

**Constraints:** `n == dist.length`, `1 <= n <= 1000`, `1 <= dist[i] <=
10^5`, `1 <= speed <= 10^6`, `1 <= hoursBefore <= 10^7`.

The arms are `fn min_skips(dist: Vec[i64], speed: i64, hours_before:
i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_skips.kara` ★ | a table over roads and skips of the least time, kept in units of 1 / `speed` hours so every sum is exact, a rest rounding up to the next whole hour; the fewest skips whose time is in by the deadline. O(n^2) |
| `min_skips_rolling.kara` | the ★ arm's table one row at a time, the skip counts walked downward so each entry still reads the road before, the answer found by `position`. O(n^2) |
| `min_skips_memo.kara` | the table as a recursion over the first `i` roads and the rests skipped among them, the answers kept in a table. O(n^2) |
| `min_skips_binary.kara` | a binary search over the number of skips, as more skips never arrive later, each probe a table with the skips capped. O(n^2 log n) |
| `min_skips_solution.kara` | a Rust solution as LeetCode's Rust users write it (the table in `f64` hours, each rest `ceil` of the time less an epsilon of 10^-8), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 2 -1`);
six edges, one road just in time and one just late, two half-hour roads
in one hour, three third-hour roads in one hour, a rest that costs half
an hour, and three short roads that only skipping every rest gets in (`0
-1 1 2 1 2`); the constraints' most, 1000 random roads up to 32768 at
speed 10^6 in 10^7 hours, at speed 7 with one hour more than driving
alone takes, and at speed 1000 with 500 more, and 1000 roads of a tenth
of an hour each in 100 hours (`the most: 0 829 1 900`); and 3000 random
cases of 1 to 8 roads of 1 to 9, a speed of 1 to 6 and 1 to 15 hours
(`3000 random cases: 1364 never on time, checksum 610107343`).
`min_skips.py` mirrors the ★ arm, and its output is byte-identical; a
Python search over every choice of rests to skip, with the times kept as
exact fractions, agrees with it on 3000 more random cases. Every arm
gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 8 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `Vec<i32>` to `Vec[i32]`;
`vec![vec![f64::MAX; n + 1]; n + 1]` to `Vec.filled(n + 1, Vec.filled(n
+ 1, f64.MAX))`; and in the harness, `Solution::` to `Solution.` and an
`as i64` dropped. Its `f64` arithmetic, `ceil` and casts carry over
unchanged. The solution takes `i32`s and gives an `i32`, so its harness
narrows the list. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every choice of the rests to skip tried, the time kept in
units of 1 / `speed` hours, a rest not skipped waiting for the next
whole hour unless the time is one already, and the fewest skips that
arrive by the deadline. It runs 2000 random cases of 1 to 7 roads drawn
as the harness draws them. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | every road and the speed three times over take the same times |
| P3 | an hour more needs no more skips, and as many hours as the roads are long need none |
| P4 | from -1 to one fewer than the roads, and -1 exactly when even skipping every rest arrives late |
| P5 | a road of exactly one hour put first, with one hour more, leaves every later rest where it was |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 208806549, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: an arrival on a whole hour made to wait an hour more | P1 137, P3 303, P5 300, P6 548 |
| M2 | ★: a skipped rest charged one unit of time | P1 68, P2 33, P4 53, P6 272 |
| M3 | rolling: the skip counts walked upward, so a road reads its own row | P1 67, P5 129, P6 67 |
| M4 | rolling: arriving exactly on time taken as late | P1 73, P3 340, P4 30, P6 73 |
| M5 | memo: a rest taken never waits for the hour | P1 129, P6 129 |
| M6 | memo: skipping every rest never tried | P1 233, P3 234, P4 233, P5 233, P6 233 |
| M7 | binary: a count that works cut one lower in the search | P1 67, P5 62, P6 67 |
| M8 | binary: each probe allowed one skip fewer than its count | P1 129, P4 16, P5 16, P6 129 |
| M9 | solution: the epsilon added before rounding up, not taken off | P1 180, P3 340, P4 30, P5 327, P6 180 |
| M10 | solution: the rest after a road never taken when every rest before it was skipped | P1 1150, P3 2000, P4 1150, P5 1150, P6 1150 |

## Benchmarks

The bench builds 20 cases of 1000 roads up to 32768 once, each with its
own speed up to 1000 and a deadline from one hour to 1000 hours past
driving's own time, and makes 100 calls of the ★ arm, each call's case
drawn from the checksum so far, each call filling a table of about 10^6
entries. Each call is handed the list itself, not a copy. C keeps the
table in one allocation; Rust and Go keep a vector of rows, as Kāra
does. It checks clean as first written. Every implementation prints `100
calls: checksum 111258463`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.22 s against Rust's 0.42 s (0.43 s with
overflow checks on), C's 0.17 s and Go's 0.64 s; Python takes 11.4 s.
