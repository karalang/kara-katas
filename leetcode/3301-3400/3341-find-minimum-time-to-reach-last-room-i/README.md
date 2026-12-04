# 3341. Find Minimum Time to Reach Last Room I

A dungeon has `n` by `m` rooms in a grid. You are given `moveTime`,
where `moveTime[i][j]` is the earliest second at which you may start
moving into room `(i, j)`. You start in room `(0, 0)` at second 0, and
moving to a room that shares a wall takes exactly one second. Return
the least time to reach room `(n - 1, m - 1)`.

```
moveTime = [[0,4],[4,4]]      ->  6
moveTime = [[0,0,0],[0,0,0]]  ->  3
moveTime = [[0,1],[1,2]]      ->  3
```

**Constraints:** `2 <= n, m <= 50`, `0 <= moveTime[i][j] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `rooms.kara` ★ | Dijkstra over the rooms with a `PriorityQueue` of (time, row, column), smallest first: a room reached at `t` gives its neighbour `max(t, moveTime) + 1`, and the first time the last room comes off the queue is the answer. O(nm log nm) |
| `rooms_queue.kara` | relaxing until nothing changes: a `VecDeque` of rooms whose best time just fell, each passing `max(t, moveTime) + 1` on and queueing any neighbour it improves; with no negative steps this settles to Dijkstra's times. Rooms may be visited more than once |
| `rooms_scan.kara` | Dijkstra without a heap: each round scans every room for the unsettled one with the least time, the rooms numbered `r * m + c` in flat `Vec`s and the neighbours gathered into a `Vec` per room. O((nm)^2) |
| `rooms_ordered.kara` | Dijkstra with a `SortedSet` of (time, row, column) as the queue, an entry taken out and put back when its room's time falls and the next taken with `pop_first`; a `struct` holds the grid's size, the best times and the set, updated through `mut ref`. O(nm log nm) |
| `rooms_solution.kara` | a Rust solution as LeetCode's Rust users write it: `BinaryHeap` of `Reverse((time, row, column))` over `usize` indices, `i32::MAX` for unreached rooms, and a `dirs` array of `(i32, i32)` steps checked through `as i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (a row of rooms across the way that opens late, and a room that
opens late beside a way round it), on one line; then 50 by 50, the
constraints' most (all open at once, the last room opening at 10^9, the
most, and random times up to 10^4); then 2000 random grids of 2 to 10
by 2 to 10 rooms with times from 0 to a top of 0 to 99, folded into a
sum and a checksum. `rooms.py` mirrors the ★ arm, and its output is
byte-identical.

```
[6, 3, 3, 7, 3]
[98, 1000000001, 8888]
2000 random grids: sum 85766, checksum 436818705
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: second by second, the rooms the walker can be in,
starting with the first at time 0; from a room held at second `T`, a
neighbour whose time has come, `T >= moveTime`, is held at `T + 1`, and
staying is always allowed; the answer the first second the last room is
held. It draws 2000 random grids of 2 to 6 by 2 to 6 rooms, times from
0 to a top of 0 to 30, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at least the steps across, `n + m - 2`, and the last room's time plus 1, and at most the largest time plus the steps across |
| P3 | the grid transposed: the same answer |
| P4 | every time made 0: `n + m - 2` |
| P5 | every time one lower, none below 0: the same answer or one less |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 grids, sum 29516: checksum 603744299, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same grids, the same second-by-second sets, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M7 replaced: a time taken only when it beats
the best by 2 survived, and is equivalent here: in Dijkstra a room's
time never falls after its first offer, since every later offer comes
from a room settled no earlier, so the test only ever compares against
the unreached i64.MAX; replaced by each room queued a second later than
its best.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a step taking no time | P1 2000, P2 1155, P4 2000, P6 2000 |
| M2 | ★: an entry skipped when it is no later than the best | P1 2000, P2 2000, P4 2000, P6 2000 |
| M3 | queue: a room's own time read one late | P1 1807, P2 720, P4 2000, P6 1807 |
| M4 | queue: no step upward | P1 4, P3 9, P6 4 |
| M5 | scan: waiting for the room being left, not the one entered | P1 1813, P2 370, P6 1813 |
| M6 | scan: no step up out of the second row | P1 3, P3 6, P6 3 |
| M7 | ordered: each room queued a second later than its best | P1 2000, P2 860, P4 2000, P6 2000 |
| M8 | ordered: no step left | P1 5, P3 9, P6 5 |
| M9 | solution: no waiting for a room to open | P1 1813, P2 1011, P6 1813 |
| M10 | solution: no step upward | P1 4, P3 9, P6 4 |

## Benchmarks

The bench runs the ★ arm on 1200 grids of 50 by 50 rooms, the
constraints' most, all drawn before any is answered, with times from 0
to a top of 0 to 9999, in all five languages. Every implementation
prints `1200 grids of 50 by 50: sum 4352690, checksum 671795882`. Rust
uses `BinaryHeap` with `Reverse`, Go `container/heap`, and C a binary
heap of its own; all order (time, row, column) the same way.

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

Three arms of my own checked clean as written: a `PriorityQueue` of
triples drained by `while let Some((time, r, c)) = queue.pop()`,
`i64.MAX` in `Vec.filled`, `for (nr, nc) in [(r + 1, c), ..]` over an
array literal of tuples, `continue`, a scan for the least unsettled
room with `at == -1 or time[cell] < time[at]`, and `let (r, c) = (at /
m, at % m)`. The ordered arm, written first with `let first =
search.frontier.first()` and then `remove(first)`, drew E0236, Kāra's
`SortedSet` naming that `min()`, which `karac fix` applied; that left
E0516, the set lent to `first` while `remove` changes it, with
`.cloned()` named in the message but no machine fix. Rust refuses the
same shape. I rewrote the loop with `pop_first()`, the method for it,
and the missing fix is noted for review. A `struct`
with a `SortedSet` field, changed through `mut ref Search` from a
helper, passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 34 fixes; a second run found nothing left. `use
std::cmp::Reverse;` and `use std::collections::BinaryHeap;` gave way to
`struct Solution {}`; `BinaryHeap::new()` became `PriorityQueue.new()`,
which pops the smallest first, so every `Reverse(..)` was dropped, in
the pushes and in the `while let` pattern alike; `0usize` lost its
suffix; `vec![vec![i32::MAX; m]; n]` became `Vec.filled(n,
Vec.filled(m, i32.MAX))`; the line `let (ni, nj) = (ni as usize, nj as
usize);` was removed, the indices left as they were; `&&` and `||`
became `and` and `or`; `for &(di, dj)` lost its `&`; and in the glue
`&Vec<Vec<i64>>` became `ref Vec[Vec[i64]]`, `|&x|` lost its `&`,
`Solution::` became `Solution.` and the closing `as i64` was dropped.
`t.max(move_time[ni][nj]) + 1` and `ni >= n as i32` passed as written.
