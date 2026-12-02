# 1847. Closest Room

There is a hotel with `n` rooms. The rooms are represented by a 2D
integer array `rooms` where `rooms[i] = [roomId_i, size_i]` denotes that
there is a room with room number `roomId_i` and size equal to `size_i`.
Each `roomId_i` is guaranteed to be unique. You are also given `k`
queries in a 2D array `queries` where `queries[j] = [preferred_j,
minSize_j]`. The answer to the `j`th query is the room number `id` of a
room such that the room has a size of at least `minSize_j`, and
`abs(id - preferred_j)` is minimized, where `abs(x)` is the absolute
value of `x`. If there is a tie in the absolute difference, then use the
room with the smallest such `id`. If there is no such room, the answer
is `-1`. Return an array `answer` of length `k` where `answer[j]`
contains the answer to the `j`th query.

```
rooms = [[2,2],[1,2],[3,2]], queries = [[3,1],[3,3],[5,2]]                ->  [3,-1,3]
rooms = [[1,4],[2,3],[3,5],[4,1],[5,2]], queries = [[2,3],[2,4],[2,5]]    ->  [2,1,3]
```

**Constraints:** `n == rooms.length`, `1 <= n <= 10^5`, `k ==
queries.length`, `1 <= k <= 10^4`, `1 <= roomId_i, preferred_j <= 10^7`,
`1 <= size_i, minSize_j <= 10^7`.

The arms are `fn closest_room(rooms: Vec[Vec[i64]], queries:
Vec[Vec[i64]]) -> Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `closest_room.kara` ★ | offline: the rooms by size, largest first, and the queries by least size, largest first, so each query opens every room big enough for it before it is answered, the open room ids in a `SortedSet`. The nearest open id is the largest at or below the preferred one, `range(..).rev().next()`, or the smallest at or above it, the lower on a tie. O(n log n + k log k + k log n) |
| `closest_room_map.kara` | the ★ arm's offline order, with the open rooms in a `SortedMap` from id to size, whose `floor` and `ceiling` give the nearest open id at or below the preferred one and at or above it. O(n log n + k log k + k log n) |
| `closest_room_segment.kara` | online, each query on its own: the rooms sorted by id under a segment tree of the largest size in each range. A query finds where its preferred id falls among the ids, and walks the tree for the last room before that place big enough for it and the first at or after it, skipping every range whose largest room is too small. O(n log n + k log n) |
| `closest_room_blocks.kara` | online, in blocks: the rooms sorted by id and cut into blocks of 256, each with its largest size. A query walks out from where its preferred id falls, a block at a time, skipping a block whose largest room is too small and searching the first block on each side that has one big enough. O(n log n + k (n / 256 + 256)) |
| `closest_room_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arm's offline order on a `BTreeSet`, with `range(..=p).next_back()` and `range(p..).next()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples; five edges,
one room just big enough and one short, two rooms as far either side
with the lower taken, a preferred id past every room and before every
one, the nearer room too small and a farther one taken, and the least
and most ids (`[7, -1] [2] [5, 3] [9] [1, 1]`); the constraints' most,
10^5 rooms with ids up to 10^7 given out of order and 10^4 queries, the
sizes up to 10^7 and up to 100 (`the most: 433629124 689864660`); and
3000 random cases of 1 to 30 ids, each a room by a draw, with sizes 1 to
10, and 1 to 8 queries (`3000 random cases: checksum 405561461`).
`closest_room.py` mirrors the ★ arm, with a sorted list and `bisect` as
the set, and its output is byte-identical. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
`SortedSet` has no `floor` or `ceiling`, which `SortedMap` has (check
refuses `s.floor(6)` with E0236 and no hint, B-2026-12-02-1), so the ★
arm takes the nearest open id below as `range(0, preferred +
1).rev().next()`. The Rust solution takes 42 fixes by `karac fix`'s
count, and its diff is: the `BTreeSet` import taken off and `struct
Solution {}` added; Rust's `mut rooms: Vec<Vec<i32>>` to `rooms: own
Vec[Vec[i32]]`, with `let mut rooms = rooms;`; the `Vec<..>` types to
`Vec[..]` and `Vec<usize>` to `Vec[i64]`; `b[1].cmp(&a[1])` to
`b[1].cmp(a[1])` and `|&a, &b|` to `|a, b|`; `vec![-1; queries.len()]`
to `Vec.filled(queries.len(), -1)`; `BTreeSet::new()` to
`SortedSet.new()`; `for &q in &idx` to `for q in ref idx`; `&&` to `and`
and `||` to `or`; `if let Some(&lo) = set.range(..=p).next_back()` to
`if let Some(lo) = set.range_inclusive(i32.MIN,
p).next_back().cloned()`, and `set.range(p..).next()` to
`set.range_inclusive(p, i32.MAX).next().cloned()`; and `Solution::` to
`Solution.` at the harness's 10 calls. The solution takes and gives
`i32`s, so its harness passes each list through `rows` to
`Vec[Vec[i32]]` and widens the answer back. Every arm's output matches
on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: for each query, every room looked at, and of those at least
the least size asked, the one whose id is nearest the preferred id, the
smaller id on a tie, or -1 when no room is big enough. It runs 2000
random cases of 1 to 12 ids, each a room by a draw, with sizes 1 to 6,
and 1 to 6 queries of ids 1 to 14 and sizes 1 to 7. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | each answer a room big enough, or -1 only when none is |
| P3 | the rooms in reverse order give the same answers |
| P4 | every id, room and preferred, 5 higher gives every answer 5 higher, and -1 where it was |
| P5 | each least size one lower never gives a room farther off |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 266462244, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The map arm's
first edit was first to take `lower`, the largest id below, in place of
`floor`; with the preferred id itself open, `ceiling` still finds it at
a distance of 0, so the edit survived as an equivalent, and it now opens
each room under the id after its own.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a tie taken by the higher id | P1 134, P6 536 |
| M2 | ★: a room just big enough left shut | P1 1087, P2 807, P6 4348 |
| M3 | map: each room opened under the id after its own | P1 1769, P2 1750, P6 1769 |
| M4 | map: the rooms opened smallest first | P1 1164, P2 1164, P6 1164 |
| M5 | segment: each range kept with its smallest room | P1 1257, P2 1257, P6 1257 |
| M6 | segment: the room at the preferred id's place skipped | P1 864, P2 228, P6 864 |
| M7 | blocks: each block kept with its last room's size | P1 139, P2 139, P6 139 |
| M8 | blocks: a room just big enough after the preferred id passed over | P1 447, P2 234, P6 447 |
| M9 | solution: a tie taken by the higher id | P1 134, P6 134 |
| M10 | solution: the rooms opened smallest first | P1 1164, P2 1164, P6 1164 |

## Benchmarks

The bench builds one list of 10^5 rooms once, with ids up to 10^7 given
out of order and sizes up to 10^7, and one of 10^5 queries, and makes 30
calls of the ★ arm, each on the first 50000 to 99999 rooms and on 10^4
queries, the rooms' count and the queries' place drawn from the checksum
so far. Each call is handed its own copy of its rooms and queries. C and
Go, which have no ordered set, write the set out as a treap, and C
copies each room and query as its own two-number array, as LeetCode's C
signature takes them. It checks clean as first written. Every
implementation prints `30 calls: checksum 624294439`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.91 s against Rust's 0.81 s (0.79 s with overflow checks
on), C's 1.5 s and Go's 2.2 s; Python takes 14.0 s.
