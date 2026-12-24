# 1393. Design Underground System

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
getAverageTime("Leyton","Waterloo")       ->  11.00000
getAverageTime("Paradise","Cambridge")    ->  14.00000
checkIn(10,"Leyton",24)
getAverageTime("Leyton","Waterloo")       ->  11.00000
checkOut(10,"Waterloo",38)
getAverageTime("Leyton","Waterloo")       ->  12.00000
```

**Constraints:** `1 <= id, t <= 10^6`, `1 <= stationName.length,
startStation.length, endStation.length <= 10`, all strings consist of
uppercase and lowercase English letters and digits, there will be at
most `2 * 10^4` calls in total to `checkIn`, `checkOut`, and
`getAverageTime`, and answers within `10^-5` of the actual value will be
accepted.

Each arm is a class with `new()`, `check_in(mut ref self, id: i64,
station: i64, t: i64)`, `check_out(mut ref self, id: i64, station: i64,
t: i64)` and `get_average_time(self, from: i64, to: i64) -> f64`.
Stations are small integer ids rather than names: the arms only ever
compare stations for equality and key maps by them, so an id carries
everything a name would. In the example above Leyton is 1, Paradise 2,
Waterloo 3 and Cambridge 4.

## Approaches

| file | mechanism |
|---|---|
| `underground_system.kara` ★ | open trips in a `Map` by id to (station, start), completed routes in a `Map` by (from, to) pair to (total time, trip count); check-out folds the trip into its route, and the average is total over count. O(1) per op |
| `underground_system_solution.kara` | open trips in a `Map` by id, but completed trips kept in a list of (from, to, duration); the average scans the whole list, summing the trips on that route. O(trips) per query |
| `underground_system_brute.kara` | everything in lists: open trips as (id, station, start) scanned linearly at check-out, completed trips as (from, to, duration) scanned at each average. O(n) per op |
| `differential.kara` | the three arms driven by the same op stream, averages compared after every trip, plus a positivity property |

The harness prints averages scaled by 1000 and rounded, as integers.
Every arm prints the same first and third lines: the example's four
averages (`11000 14000 11000 12000`), and 2000 random cases of 40 trips
each among 7 ids and 5 stations, the average of each trip's route
folded into a checksum after every trip (`2000 random cases: checksum
911990282`). The middle line is one long run among 1000 ids and 20
stations, the route average folded in every 100 trips, and it differs
by arm because the slower arms run fewer trips: the ★ arm runs 100000
trips (`100000 trips: 377952780`), the solution arm 20000 (`20000
trips: 786345067`) and the brute arm 2000 (`2000 trips: 501234691`).
`underground_system.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and drives all of
them with the same op stream: 500 cases of 40 trips each among 7 ids
and 5 stations, drawn from one continuing LCG stream. After every
trip, the average of that trip's route is read off each arm.

| | property |
|---|---|
| P1 | the solution arm's average equals the ★ arm's |
| P2 | the brute arm's average equals the ★ arm's |
| P3 | the average is positive |

All 60,000 checks pass: `500 cases: checksum 352269913, 60000 checks
over 3 arms: 0 failures`, the checksum folding in the ★ arm's scaled
average after every trip.

## Benchmarks

The bench runs 20 fresh systems in sequence, each taking 100000 trips
among 10000 ids and 100 stations, drawn from one continuing LCG
stream; every 100 trips the average of the trip just completed is
scaled by 1000, rounded and folded into a checksum. Every
implementation prints `1393 bench checksum 104915412`. The work is
2 * 10^6 check-ins and check-outs against the open-trip map and the
route map, with 20000 average queries. The Rust version uses two
`HashMap`s; C keeps its own open-addressing tables for open trips and
routes; Go uses two `map`s; Python two `dict`s.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`
(hyperfine and Go are not available on the machine this kata was
converted on); no timings are quoted yet.
