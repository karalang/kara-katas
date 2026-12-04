# 3342. Find Minimum Time to Reach Last Room II

A dungeon has `n` by `m` rooms in a grid. You are given `moveTime`,
where `moveTime[i][j]` is the earliest second at which you may start
moving into room `(i, j)`. You start in room `(0, 0)` at second 0, and
moving to a room that shares a wall takes one second for one move and
two seconds for the next, by turns. Return the least time to reach room
`(n - 1, m - 1)`.

```
moveTime = [[0,4],[4,4]]          ->  7
moveTime = [[0,0,0,0],[0,0,0,0]]  ->  6
moveTime = [[0,1],[1,2]]          ->  4
```

**Constraints:** `2 <= n, m <= 750`, `0 <= moveTime[i][j] <= 10^9`.

Each move goes to a room whose row and column add up to a number of the
other parity, so the count of moves made is always that sum's parity:
a move out of a room with an even sum is an odd-numbered move and takes
1 second, and one out of an odd room takes 2.

## Approaches

| file | mechanism |
|---|---|
| `rooms.kara` ★ | Dijkstra over the rooms with a `PriorityQueue` of (time, row, column), smallest first: a room reached at `t` gives its neighbour `max(t, moveTime) + cost`, the cost `if (r + c) % 2 == 0 { 1 } else { 2 }`, and the first time the last room comes off the queue is the answer. O(nm log nm) |
| `rooms_queue.kara` | relaxing until nothing changes: a `VecDeque` of rooms, numbered `r * m + c`, whose best time just fell, each passing `max(t, moveTime) + (r + c) % 2 + 1` on and queueing any neighbour it improves; with no negative steps this settles to Dijkstra's times. Rooms may be visited more than once |
| `rooms_heap.kara` | Dijkstra over a binary heap written out by hand: a `struct MinHeap` over a `Vec` of (time, room) pairs with `push` sifting up and `pop` sifting down in an `impl`, through `mut ref self`. O(nm log nm) |
| `rooms_buckets.kara` | Dijkstra over buckets: a `SortedMap` from a time to the rooms reached at it, the earliest bucket taken whole with `pop_first` and filled through `entry(..).or_insert(Vec.new()).push(..)`, rooms whose best has since fallen passed over. O(nm log nm) |
| `rooms_solution.kara` | a Rust solution as LeetCode's Rust users write it: `BinaryHeap` of `Reverse((time, row, column))` over `usize` indices, `i32::MAX` for unreached rooms, the cost as `((i + j) % 2 + 1) as i32`, and the bounds checked through `as i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (a row of rooms across the way that opens late, and a room that
opens late beside a way round it), on one line; then 750 by 750, the
constraints' most, all open at once, 200 by 200 with the last room
opening at 10^9, the most, and 200 by 200 with random times up to 10^4;
then 2000 random grids of 2 to 10 by 2 to 10 rooms with times from 0 to
a top of 0 to 99, folded into a sum and a checksum. `rooms.py` mirrors
the ★ arm, and its output is byte-identical.

```
[7, 6, 4, 8, 4]
[2247, 1000000002, 7234]
2000 random grids: sum 93819, checksum 820262354
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: second by second, the rooms the walker can be in, each
with the count of moves made so far kept odd or even, starting with the
first room at time 0 and no moves; from a room held at second `T`, a
neighbour whose time has come, `T >= moveTime`, is reached 1 second on
after an even count of moves and 2 seconds on after an odd one, and
staying is always allowed; the answer the first second the last room is
held. The literal counts the moves and never looks at a room's row and
column for the cost. It draws 2000 random grids of 2 to 6 by 2 to 6
rooms, times from 0 to a top of 0 to 30, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at least the steps across walked without a wait, `w = s + s / 2` for `s = n + m - 2`, and the last room's time plus the last step's cost, `1 + (n + m - 3) % 2`, and at most the largest time plus `w` |
| P3 | the grid transposed: the same answer |
| P4 | every time made 0: `w` |
| P5 | every time one lower, none below 0: the same answer or one less |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 grids, sum 33517: checksum 836276093, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same grids, with the arrivals 1 and 2 seconds on kept by second
and the moves counted, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the costs the wrong way round, 2 out of an even room | P1 1055, P2 194, P4 942, P6 1055 |
| M2 | ★: done on reaching the last row or the last column | P1 2000, P2 1238, P4 2000, P6 2000 |
| M3 | queue: the cost read from the room entered | P1 1055, P2 194, P4 942, P6 1055 |
| M4 | queue: the move's time spent while waiting for the room to open | P1 1795, P2 291, P6 1795 |
| M5 | heap: sifting up stops at a parent no smaller | P1 1693, P3 161, P5 2, P6 1693 |
| M6 | heap: the right child weighed against the parent, not the lesser so far | P1 14, P3 37, P6 14 |
| M7 | buckets: a bucket replaced, not added to | P1 842, P2 507, P3 853, P4 808, P5 50, P6 842 |
| M8 | buckets: no step left | P1 2, P3 4, P6 2 |
| M9 | solution: no waiting for a room to open | P1 1795, P2 839, P6 1795 |
| M10 | solution: no step left | P1 2, P3 4, P6 2 |

## Benchmarks

The bench runs the ★ arm on 20 grids of 300 by 300 rooms, all drawn
before any is answered, with times from 0 to a top of 0 to 9999, in all
five languages. Every implementation prints `20 grids of 300 by 300:
sum 76478, checksum 386181107`. Rust uses `BinaryHeap` with `Reverse`,
Go `container/heap`, and C a binary heap of its own; all order (time,
row, column) the same way.

BENCHTAB

## Verification

All five arms print the same output as `rooms.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★, queue and buckets arms checked clean as written: a
`PriorityQueue` of triples drained by `while let Some((time, r, c)) =
queue.pop()`, `let cost = if (r + c) % 2 == 0 { 1 } else { 2 };`, a
`VecDeque[i64]` of flat room numbers, `for (nr, nc) in [(r + 1, c),
..]` over an array literal of tuples, `SortedMap.pop_first()` into a
`while let Some((time, rooms))`, and
`buckets.entry(arrive).or_insert(Vec.new()).push((nr, nc))`. The heap
arm, its methods written `fn push(self: mut ref MinHeap, item: (i64,
i64))` in Rust's explicit-receiver order, drew E0001 twice, and `karac
fix` made each `mut ref self`; the sift loops, `self.items.swap(up,
at)`, tuple comparison with `<=` and `<`, and `let top =
self.items.pop();` returned as the `Option` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 34 fixes; a second run found nothing left. `use
std::cmp::Reverse;` and `use std::collections::BinaryHeap;` gave way to
`struct Solution {}` in place of the unit `struct Solution;`;
`BinaryHeap::new()` became `PriorityQueue.new()`, which pops the
smallest first, so every `Reverse(..)` was dropped, in the pushes and
in the `while let` pattern alike; `0usize` lost its suffix;
`vec![vec![i32::MAX; m]; n]` became `Vec.filled(n, Vec.filled(m,
i32.MAX))`; the line `let (ni, nj) = (ni as usize, nj as usize);` was
removed, the indices left as they were; `&&` and `||` became `and` and
`or`; `for &(di, dj)` lost its `&`; and in the glue `&Vec<Vec<i64>>`
became `ref Vec[Vec[i64]]`, `|&x|` lost its `&`, `Solution::` became
`Solution.` and the closing `as i64` was dropped. `let cost = ((i + j)
% 2 + 1) as i32;`, `t.max(move_time[ni][nj]) + cost` and `ni >= n as
i32` passed as written.
