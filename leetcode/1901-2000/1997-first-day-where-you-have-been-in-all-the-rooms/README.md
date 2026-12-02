# 1997. First Day Where You Have Been in All the Rooms

There are `n` rooms you need to visit, labeled from `0` to `n - 1`. Each
day is labeled, starting from `0`. You will go in and visit one room a
day. Initially on day `0`, you visit room `0`. The order you visit the
rooms for the coming days is determined by the following rules and a
given 0-indexed array `nextVisit` of length `n`: assuming that on a day
you visit room `i`, if you have been in room `i` an odd number of times
(including the current visit), on the next day you will visit a room
with a lower or equal room number specified by `nextVisit[i]` where `0
<= nextVisit[i] <= i`; if you have been in room `i` an even number of
times (including the current visit), on the next day you will visit room
`(i + 1) mod n`. Return the label of the first day where you have been
in all the rooms. It can be shown that such a day exists. Since the
answer may be very large, return it modulo `10^9 + 7`.

```
nextVisit = [0,0]      ->  2
nextVisit = [0,0,2]    ->  6
nextVisit = [0,1,2,0]  ->  6
```

**Constraints:** `n == nextVisit.length`; `2 <= n <= 10^5`; `0 <=
nextVisit[i] <= i`.

The arms are `fn first_day_been_in_all_rooms(next_visit: Vec[i64]) ->
i64`.

## Approaches

| file | mechanism |
|---|---|
| `first_day_been_in_all_rooms.kara` ★ | `first[i]`, the day room `i` is first visited; the visit is odd, so the walk goes back to `nextVisit[i]` and repeats the days from `first[nextVisit[i]]` to `first[i]`, then one more day reaches `i + 1`: `first[i + 1] = 2 first[i] - first[nextVisit[i]] + 2`, taken modulo `10^9 + 7` with the modulus added before `%` so that it stays positive. O(n) |
| `first_day_been_in_all_rooms_prefix.kara` | `back[j]`, the days from the first visit to room `j` until the next, and `steps[k]`, the sum of `back[i] + 1` over the rooms below `k`, so a walk from room `a` to room `b` takes `steps[b] - steps[a]` days. O(n) |
| `first_day_been_in_all_rooms_recursive.kara` | the day of room `i` found from the days of room `i - 1` and of the room that `i - 1` sends back to, each found once and kept in a memo passed as `mut ref`. O(n) |
| `first_day_been_in_all_rooms_scan.kara` | the days made by `scan` over the rooms, its state the day just found, the closure pushing each day onto a `Vec` it captures and reading back from it the day of the room it sends back to. O(n) |
| `first_day_been_in_all_rooms_solution.kara` | a Rust solution as LeetCode's Rust users write it (`vec![0i64; n]`, `as usize` on the index, `rem_euclid(MOD)`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 6 6`);
four edges, two rooms each sending back to itself, five rooms every one
sending back to 0, the longest walk, five each sending back to itself,
the shortest, and five each sending back to the room before it (`2 30 8
20`); the constraints' most, 10^5 rooms, every one sending back to
itself, every one to 0, which runs far past the modulus, and random ones
(`the most: 199998 607723518 982142116`); and 3000 random cases of 2 to
12 rooms (`3000 random cases: the longest 3204 days, checksum
520971018`). `first_day_been_in_all_rooms.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, the days walked one
by one with each room's visits counted, agrees with it on all of 1500
random cases of 2 to 14 rooms. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the four arms and the harness check clean as first
written. The Rust solution takes 10 fixes by `karac fix`'s count, and
its diff is: `struct Solution;` to `struct Solution {}`; `Vec<i32>` to
`Vec[i32]`; `vec![0i64; n]` to `Vec.filled(n, 0)`; and in the adapter,
`Vec<i64>` to `Vec[i64]`, `|&x|` to `|x|`, `Solution::` to `Solution.`,
and the `as i64` on the `i32` it returns dropped. Its `rem_euclid(MOD)`
and `as usize` stand as written. Every arm's output matches on the first
run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the days walked one by one, each room's visits counted, an
odd count sending the next day to `nextVisit[i]` and an even one to the
next room, until every room has been visited. It runs 2000 random cases
of 2 to 10 rooms, each sending back to a room from 0 to its own. Each
arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | where the last room sends back changes nothing, as the walk ends on reaching it |
| P3 | a room put first that sends back to itself, the others moved up one, adds 2 days |
| P4 | a room sent further back never makes the walk shorter |
| P5 | the first rooms alone are all visited sooner, or on the same day when they are every room |
| P6 | the ★ arm's day |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 296169763,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash; none of
the ten first written survived, so none was set aside.

| | edit | failures by property |
|---|---|---|
| M1 | ★: one day, not two, added to each first visit | P1 2000, P3 2000, P6 8000 |
| M2 | ★: the days repeated from the room's own first visit in place of the room it sends back to | P1 1613, P6 6452 |
| M3 | prefix: the day back to `nextVisit[j]` left out of `back[j]` | P1 2000, P3 2000, P6 2000 |
| M4 | prefix: the step from room `j` to `j + 1` left out | P1 2000, P3 2000, P6 2000 |
| M5 | recursive: room 0 first visited on day 1 | P1 2000, P6 2000 |
| M6 | recursive: every room taken to send back to 0 | P1 1642, P3 2000, P6 1642 |
| M7 | scan: the day before pushed in place of the day found | P1 1642, P3 2000, P6 1642 |
| M8 | scan: the first day found returned in place of the last | P1 1796, P3 2000, P5 1367, P6 1796 |
| M9 | solution: room 1's day left at 0 | P1 2000, P3 1370, P6 2000 |
| M10 | solution: the days before not doubled | P1 1796, P3 1840, P4 59, P5 921, P6 1796 |

## Benchmarks

The bench draws ten lists of 100000 rooms once, each room sending back
to a random room from 0 to its own (to at most 32767, the most the
generator draws), and makes 150 calls of the ★ arm, each on the list the
checksum so far picks, each day folded into the checksum. Every call
fills a fresh array of first days: Kāra's `Vec.filled`, Rust's `vec!`,
C's `calloc`, Go's `make` and Python's list. Every implementation prints
`150 calls: checksum 881130281`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.12 s against Rust's 0.13 s (0.10 s with overflow checks
on), C's 0.10 s and Go's 0.17 s; Python takes 4.4 s.
