# 1386. Cinema Seat Allocation

A cinema has `n` rows of seats, numbered from 1 to `n` and there are ten
seats in each row, labelled from 1 to 10.

Given the array `reservedSeats` containing the numbers of seats already
reserved, for example, `reservedSeats[i] = [3,8]` means the seat located
in row 3 and labelled with 8 is already reserved.

Return the maximum number of four-person groups you can assign on the
cinema seats. A four-person group occupies four adjacent seats in one
single row. Seats across an aisle (such as [3,3] and [3,4]) are not
considered to be adjacent, but there is an exceptional case on which an
aisle split a four-person group, in that case, the aisle split a
four-person group in the middle, which means to have two people on each
side.

```
n = 3, reservedSeats = [[1,2],[1,3],[1,8],[2,6],[3,1],[3,10]]  ->  4
n = 2, reservedSeats = [[2,1],[1,8],[2,6]]                     ->  2
n = 4, reservedSeats = [[4,3],[1,4],[4,6],[1,7]]               ->  4
```

**Constraints:** `1 <= n <= 10^9`, `1 <= reservedSeats.length <=
min(10*n, 10^4)`, `reservedSeats[i].length == 2`, `1 <=
reservedSeats[i][0] <= n`, `1 <= reservedSeats[i][1] <= 10`, and all
`reservedSeats[i]` are distinct.

Each arm is `fn max_number_of_families(n: i32, reserved_seats:
Vec[Vec[i32]]) -> i32`. The aisles lie after seats 3 and 7, so a group
can sit in seats 2 to 5, 4 to 7 or 6 to 9, and two groups only in 2 to 5
and 6 to 9. A row with no seat taken holds two, so with n up to 10^9
every arm looks only at the rows that have one; the most, 2 · 10^9, fits
an `i32`.

## Approaches

| file | mechanism |
|---|---|
| `max_number_of_families.kara` ★ | the taken seats of each row that has any kept as a bit mask in a `Map`; such a row holds two groups when seats 2 to 9 are free, else one when the left (2 to 5), middle (4 to 7) or right (6 to 9) block is; every other row holds two. O(k) for k seats |
| `max_number_of_families_sorted.kara` | the taken seats sorted by row with `sort_by`, then each run of one row's seats walked once, noting which blocks it touches, and the row's two groups less what they take. O(k log k) |
| `max_number_of_families_blocks.kara` | a `SortedMap` from each row with a seat taken to the blocks still free in it, as a tuple of three flags each seat clears, and the groups read off by a `match` on the tuple. O(k log k) |
| `max_number_of_families_sets.kara` | every taken seat in a `Set` of (row, seat) pairs and the rows in another, each block looked up seat by seat with `all` over a range in a closure. O(k) |
| `max_number_of_families_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `HashMap<i32, u16>` of masks built with `*map.entry(..).or_insert(0) \|=`, walked by value), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 3 lines: LeetCode's three examples, one seat
taken among 10^9 rows, a row with only the middle block free, a row with
no block free, and a row taken only at its ends (`4 2 4 2000000000 1 0
2`); the constraints' most, 10^4 seats, in the first 2000 rows, so that
most rows hold several, and then among 10^9 rows (`10^4 seats in 2000
rows: 376 groups, and 1999996376 among 10^9 rows`); and 2000 random
cinemas of 1 to 30 rows with 1 to 60 seats taken, at most every seat
(`2000 random cinemas: 34541 groups in all, checksum 557392622`).
`max_number_of_families.py` mirrors the ★ arm, and its output is
byte-identical. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms check clean as first written. The Rust
solution takes one round of 13 fixes by `karac fix`'s count, from 8
errors: the `use std::collections::HashMap;` line deleted, `struct
Solution;` to `struct Solution {}`, `Vec<Vec<i32>>` to `Vec[Vec[i32]]`,
`HashMap<i32, u16>` to `Map[i32, u16]` and `HashMap::new()` to
`Map.new()`, and `&&` and `||` to `and` and `or`; the
`entry(..).or_insert(0)` and the `for (_, mask) in map` stay as written.
Its output matches on the first run. In the differential,
`cases.push((3, [[1, 2], ..], Some([2, 2])))` into a `Vec[(i32,
Vec[Vec[i32]], Option[Vec[i32]])]` was refused when this kata was written, the
`3` beside the list literals keeping its default type: the gap kata 1385 found, which main has since closed. `karac fix` took one repair there: a free seat pushed
out of the borrowed `Option` parameter `free` is a borrow, so it made
the parameter `own Option[Vec[i32]]` and the call pass `free.clone()`.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: in each row from 1 to n, every set of groups tried, each
group four adjacent seats, all free, with no aisle inside it or one
after its second seat, no seat in two groups, and the largest set kept.
LeetCode's three examples and 2000 cinemas, half of 1 to 8 rows with 1
to 40 seats taken and half of 1 to 3 rows with up to every seat taken,
so that rows fill, each with a free seat drawn for P5 when one is left.
Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the seats given in the other order: the same |
| P3 | every row mirrored, seat s to seat 11 - s: the same |
| P4 | one more row, with nothing taken: two more groups |
| P5 | one more seat taken: no more, and at most one fewer |
| P6 | the ★ arm's answer |

All 60,090 checks pass on every arm: `2003 cinemas: checksum 141257019,
60090 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, trying every set
of groups, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each seat's bit one place low, so seat s reads as seat s - 1 | P1 586, P3 598, P6 2344 |
| M2 | ★: two groups whenever the left block is free | P1 572, P3 709, P5 78, P6 2288 |
| M3 | sorted: the middle block taken as seats 4 to 6 | P1 188, P3 333, P6 188 |
| M4 | sorted: the seats left unsorted, so a row's seats apart from each other are counted once a run | P1 1254, P6 1254 |
| M5 | blocks: two groups whenever the left block is free | P1 572, P3 709, P5 78, P6 572 |
| M6 | blocks: the right block taken as seats 6 to 8 | P1 324, P3 501, P6 324 |
| M7 | sets: two groups when the left and middle blocks are free, not the left and right | P1 242, P3 390, P5 19, P6 242 |
| M8 | sets: each block three seats long | P1 684, P3 782, P6 684 |
| M9 | solution: the middle block taken as seats 3 to 6 | P1 190, P3 226, P6 190 |
| M10 | solution: every row counted as two groups before its own seats add theirs | P1 2003, P5 124, P6 2003 |

P1 and P6 kill all ten, P3 eight, P5 four, and P2 and P4 none. Mirroring
each row (P3) catches every edit that breaks the cinema's symmetry: a
seat read one place low (M1), a block shortened or moved on one side
(M3, M6, M8, M9), and two groups granted on the left block alone (M2,
M5) or on the left and middle (M7). The two it misses are symmetric:
M4's rows counted once a run, and M10's rows counted twice. One more
seat taken (P5) catches the edits that let a row hold more after it, or
two fewer: M10 once the seat is in a row that had none, and M2, M5 and
M7 when the seat closes the seats their wrong rule granted two groups
on, so the row falls from two to none. No edit depends on the order of
the seats, not even M4, whose runs reversed are the same runs, so P2
catches none; and every edit still counts an empty row as two groups, so
P4 catches none.

## Benchmarks

The bench draws 10^4 seats, the constraints' most, in the first 4000
rows of 10^9, once. Then 1000 rounds, each moving one taken seat to a
free one and asking the ★ arm for the groups, all drawn from the
checksum so far. Every implementation prints `1000 rounds over 10^4
seats in 10^9 rows: checksum 357775107`. The work is 10^4 inserts into a
map of about 3200 rows and a walk over it, a round. The Rust function
takes a slice of `[i32; 2]` and uses a `HashMap`; C keeps its own
open-addressing table; Go uses a `map`; Python a `dict`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.27 s against Rust's 0.22 s (0.31 s with overflow checks on), C's 0.06 s and Go's 0.38 s; Python takes 1.7 s.
