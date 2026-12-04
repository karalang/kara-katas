# 1396. Design Underground System

An underground railway system is keeping track of customer travel times
between different stations. They are using this data to calculate the
average time it takes to travel from one station to another.

Implement the `UndergroundSystem` class:

`void checkIn(int id, string stationName, int t)`: a customer with a
card ID equal to `id` checks in at the station `stationName` at time
`t`. A customer can only be checked into one place at a time.

`void checkOut(int id, string stationName, int t)`: a customer with a
card ID equal to `id` checks out from the station `stationName` at time
`t`.

`double getAverageTime(string startStation, string endStation)`: returns
the average time it takes to travel from `startStation` to `endStation`.
The average time is computed from all the previous traveling times from
`startStation` to `endStation` that happened directly, meaning a check
in at `startStation` followed by a check out from `endStation`. The time
it takes to travel from `startStation` to `endStation` may be different
from the time it takes to travel from `endStation` to `startStation`.
There will be at least one customer that has traveled from
`startStation` to `endStation` before `getAverageTime` is called.

You may assume all calls to the `checkIn` and `checkOut` methods are
consistent: if a customer checks in at time `t1` then checks out at time
`t2`, then `t1 < t2`. All events happen in chronological order.

```
checkIn(45,"Leyton",3) checkIn(32,"Paradise",8) checkIn(27,"Leyton",10)
checkOut(45,"Waterloo",15) checkOut(27,"Waterloo",20)
checkOut(32,"Cambridge",22)
getAverageTime("Paradise","Cambridge")  ->  14.00000
getAverageTime("Leyton","Waterloo")     ->  11.00000
checkIn(10,"Leyton",24)
getAverageTime("Leyton","Waterloo")     ->  11.00000
checkOut(10,"Waterloo",38)
getAverageTime("Leyton","Waterloo")     ->  12.00000
```

**Constraints:** `1 <= id, t <= 10^6`, `1 <= stationName.length,
startStation.length, endStation.length <= 10`, all strings consist of
uppercase and lowercase English letters and digits, there will be at
most `2 * 10^4` calls in total to `checkIn`, `checkOut`, and
`getAverageTime`, and answers within `10^-5` of the actual value will be
accepted.

Each arm is a `struct UndergroundSystem` with `new`, `check_in(mut ref
self, id: i32, station_name: String, t: i32)`, `check_out` of the same
shape, and `get_average_time(.., start_station: String, end_station:
String) -> f64`. A route's total time is an `i64`: 2 * 10^4 trips of up
to 10^6 each do not fit an `i32`.

## Approaches

| file | mechanism |
|---|---|
| `underground_system.kara` ★ | each passenger's station and time kept in a `Map` by id until they check out, and each route's total time and trip count in a `Map` keyed by the tuple of the two station names; an average is one division. O(1) expected for each call, beside the names' hashing |
| `underground_system_joined.kara` | the route's key one `String`, the two names joined by `->` in an f-string, and the total and count updated in place through `entry(..).or_insert((0, 0))` |
| `underground_system_ids.kara` | each station name given a number the first time it is seen (`entry(name).or_insert(next)`), so the route's key is a pair of `i64`s and the names are hashed once a call |
| `underground_system_trips.kara` | every trip's time kept in a `Vec[i32]` for its route, the average summed when asked. O(k) to answer for k trips of the route |
| `underground_system_solution.kara` | a Rust solution as LeetCode's Rust users write it (`HashMap<i32, (String, i32)>` for the check-ins, `HashMap<(String, String), (f64, i32)>` summing the times as `f64`, updated through `entry`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 3 lines: LeetCode's two examples (`14.00000
11.00000 11.00000 12.00000 / 5.00000 5.50000 6.66667`); the constraints'
most, 2 * 10^4 operations among 1000 passengers and 8 stations, every
one valid and an average asked only of a route travelled (`20000 steps:
6648 averages, checksum 372911157, last 15367.19588`); and 2000 random
runs of 1 to 60 operations among 1 to 6 passengers and 1 to 4 stations
(`2000 random runs: 17982 averages, checksum 106690269`).
`underground_system.py` mirrors the ★ arm, and its output is
byte-identical. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★ arm kept the name it is given,
`self.inside.insert(id, (station_name, t))`. A bare parameter borrows
(core-semantics.md §4.1), so check says it cannot give `station_name`
away and names `own String` or `.clone()`; `karac fix` writes
`station_name: own String`. The route's tuple and the key built from
`get_average_time`'s two parameters held borrowed names where the
`Map`'s key owns them, and `karac fix` writes `.clone()` on each. It
also drops the `as i64` on `total + (t - t0) as i64`, since an `i32`
widens into an `i64` implicitly, and a `.clone()` the harness passed to
a parameter that only borrows. The harness replays LeetCode's second
example as `for (rider, start, end) in [(10, 3, 8), (5, 10, 16), (2, 21,
30)] { b.check_in(rider, "Leyton", start); .. }`, and check refuses
`rider` and `start` as `i64`s narrowing to `i32`: the array's literals
took the default, though an argument fixes a literal's type (design.md
§8 Literals) and the same array bound first with `let` checks. `karac
fix` writes `[(10i32, 3i32, 8i32), (5, 10, 16), (2, 21, 30)]`, and
B-2026-11-26-2 records the gap. 9 fixes in all by its count. The joined and ids
arms take 2 fixes each (the widening cast and the harness's `.clone()`);
the trips arm took `self.trips[..]`, a `Vec`, out of an index, which
check refuses with `ref self.trips[..]` named, and `karac fix` writes
it. The Rust solution takes 21 fixes by `karac fix`'s count over its
rounds: the `use` line deleted, `HashMap<..>` to `Map[..]`, `::` to `.`,
`&mut self` to `mut ref self`, `&self` to `self`, the `&` dropped from
`remove(&id)` and `get(&(..))`, `own String` on the names it keeps, and
`.clone()` on the key it builds from borrowed names. Its output matches
on the first run.

An earlier writing of this kata, lost with its container, found three
rows, all fixed at 125f1e1b95: a `let` tuple key holding a bare
parameter refused at `trips.get(key)` with no remedy (B-2026-11-21-67);
`self.names[name] = at` storing a borrowed key, refused only by MIR
after `karac check` passed (B-2026-11-21-68); and the fix that hoists a
key out of `self.total[key] = self.total.get(key).unwrap_or(0) + (t -
at)` writing the value as `i32.sub(t, at)` (B-2026-11-21-69).

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every finished trip written down with its two stations and
time, and an average the sum of the trips between the two stations over
their number. LeetCode's two examples and 2001 random runs of 1 to 60
operations among 1 to 6 passengers and 1 to 4 stations, drawn as the
arms' harness draws them, every one valid. Every case is drawn before
any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | every station's name with `X` put after it: the same averages |
| P3 | every time 1000 later and every id made 7 id + 3: the same |
| P4 | every average at least 1 and at most 20 times the number of operations, the longest a trip can take |
| P5 | every question asked twice in a row: each answer twice |
| P6 | the ★ arm's answers |

All 60,090 checks pass on every arm: `2003 runs: checksum 919289099,
60090 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, writing every
trip down, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a route's total replaced by its latest trip, not added to | P1 1427, P4 217, P6 5708 |
| M2 | ★: the average divided in integers | P1 1201, P6 4804 |
| M3 | joined: a route's count set to 1, not counted up | P1 1427, P4 56, P6 1427 |
| M4 | joined: each trip's time taken as check-in minus check-out | P1 1842, P4 1842, P6 1842 |
| M5 | ids: every station given the number 0 | P1 1264, P6 1264 |
| M6 | ids: each check-in's time kept as 0 | P1 1842, P3 1842, P6 1842 |
| M7 | trips: each trip written down as its check-out time | P1 1842, P3 1842, P6 1842 |
| M8 | trips: each route's first trip left out of the sum | P1 1842, P4 1623, P6 1842 |
| M9 | solution: a route's total replaced by its latest trip | P1 1427, P4 217, P6 1427 |
| M10 | solution: each route's total starting at 1.0 | P1 1842, P6 1842 |

M6 writes `self.inside.insert(id, (s, 0))` into a `Map[i32, (i64,
i32)]`, and check refused it when this kata was written: the `0` beside an `i64` in
the tuple took the default, `i64`, where the argument's type fixes it as
an `i32`, the gap kata 1385 found, which main has since closed. Its row is from the fixed compiler.

P1 and P6 kill all ten, P4 five, P3 two, and P2 and P5 none. P1 fails in
1842 of the 2003 runs, the ones that ask an average at all. Renaming
every station (P2) changes no arithmetic, and M5, which runs every
station together, does so under any names. Every arm answers a question
without changing anything, so a question asked twice (P5) gets the same
wrong answer twice. Moving every time by 1000 (P3) catches only the
edits that use a time itself rather than a difference of two (M6, M7).
The bound on an average (P4) catches the edits that can make one too
small (M1 and M9, one trip's time over the count of all; M8, whose route
of one trip averages 0), negative (M4), or too large (M3, every trip's
time over a count of 1).

## Benchmarks

The bench runs the ★ arm on one system through 3 * 10^6 operations among
1000 passengers and 8 stations, drawn as the harness draws them: a
passenger outside checks in, one inside checks out, and an average is
asked only of a route travelled. Every implementation prints `3 * 10^6
operations: 999099 averages, checksum 553538421`. Each implementation
keeps the check-ins and the routes in its own hash map keyed as the ★
arm keys them (C in two open-addressed tables, the route's names hashed
with FNV-1a), and copies a station's name where the ★ arm owns one.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.32 s against Rust's 0.30 s (0.30 s with overflow checks on), C's 0.18 s and Go's 0.21 s; Python takes 3.6 s.
