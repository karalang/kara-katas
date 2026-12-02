# 1921. Eliminate Maximum Number of Monsters

You are playing a video game where you are defending your city from a
group of `n` monsters. You are given a 0-indexed integer array `dist` of
size `n`, where `dist[i]` is the initial distance in kilometers of the
`i`th monster from the city. The monsters walk toward the city at a
constant speed, given by a 0-indexed integer array `speed` of size `n`,
where `speed[i]` is the speed of the `i`th monster in kilometers per
minute. You have a weapon that, once fully charged, can eliminate a
single monster. However, the weapon takes one minute to charge, and it
is fully charged at the very start. You lose when any monster reaches
your city. If a monster reaches the city at the exact moment the weapon
is fully charged, it counts as a loss, and the game ends before you can
use your weapon. Return the maximum number of monsters that you can
eliminate before you lose, or `n` if you can eliminate all the monsters
before they reach the city.

```
dist = [1,3,4],   speed = [1,1,1]    ->  3
dist = [1,1,2,3], speed = [1,1,1,1]  ->  1
dist = [3,2,4],   speed = [5,3,2]    ->  1
```

**Constraints:** `n == dist.length == speed.length`, `1 <= n <= 10^5`,
`1 <= dist[i], speed[i] <= 10^5`.

The arms are `fn eliminate_maximum(dist: Vec[i64], speed: Vec[i64]) ->
i64`. The weapon fires at minutes 0, 1, 2 and so on, so a monster
arriving at time `t` must be shot at a whole minute before `t`: by
minute `ceil(t) - 1`.

## Approaches

| file | mechanism |
|---|---|
| `eliminate_maximum.kara` ★ | each monster's arrival rounded up to a whole minute, the minutes sorted, and the monsters shot soonest first, the `i`th at minute `i`, in time while the `i`th arrival is later than `i`. O(n log n) |
| `eliminate_maximum_counting.kara` | the arrivals counted by minute, every minute from `n` on counted as `n`, as no game lasts that long, and the game lost at the first minute by which more monsters have arrived than shots have been fired. O(n) |
| `eliminate_maximum_fraction.kara` | no rounding: the monsters sorted by their exact arrival times `dist / speed`, compared by cross-multiplying, and the `i`th in time when `dist > i * speed`. O(n log n) |
| `eliminate_maximum_heap.kara` | the arrival minutes in a smallest-first `PriorityQueue`, the soonest shot each minute until one arrives before its shot. O(n log n) |
| `eliminate_maximum_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ sort, `zip`ped lists and an `enumerate` over the minutes), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`3 1 1`);
six edges, one monster, two arriving together at minute 1, two arriving
at minutes 1 and 2, three arriving at 2.5 minutes, rounded up to 3,
three arriving at exactly minute 2, and a monster arriving at minute 1
behind two far away (`1 1 2 3 2 3`); the constraints' most, 10^5
monsters, the `i`th paced to arrive in minute `i + 1` at a random speed
up to 10 and a random part of a minute more, but one at random much
sooner, the `i`th arriving at exactly minute `i + 1`, and every one at
minute 1000 (`the most: 21870 100000 1000`); and 3000 random cases of 1
to 10 monsters, distances 1 to 8 and speeds 1 to 4 (`3000 random cases:
881 with every monster shot, checksum 929625845`).
`eliminate_maximum.py` mirrors the ★ arm, and its output is
byte-identical; Python's game played minute by minute over exact
fractions agrees with it on 3000 more random cases. Every arm gives the
same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 19 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]` three times;
`|(&d, &s)|` to `|(d, s)|`; `sort_unstable()` to `sort()`; `for (i, &x)`
to `for (i, x)`; and in the harness, `Vec<i64>` to `Vec[i64]`, `|&x|` to
`|x|` twice, `Solution::` to `Solution.`, and the answer's `as i64`
dropped. The solution takes `i32`s, so its harness narrows the lists.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the game played minute by minute, lost at a minute by which a
monster still standing has reached the city, its distance no more than
the minute times its speed, and otherwise the monster that will arrive
soonest shot, the times compared by cross-multiplying. It runs 2000
random cases drawn as the harness draws them. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the monsters in reverse order |
| P3 | every distance and every speed doubled, so every arrival time is as it was |
| P4 | between one, the shot at minute 0, and every monster; and a monster added that arrives at minute 1000 is shot only when every other one is |
| P5 | the first monster slowed to speed 1 leaves no fewer shot |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 685345406, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a monster arriving at the minute of its shot counted as shot | P1 1383, P6 5532 |
| M2 | ★: the arrivals rounded down, not up | P1 1491, P4 1247, P6 5964 |
| M3 | counting: every minute from `n - 1` on counted as `n - 1` | P1 617, P4 617, P6 617 |
| M4 | counting: one more monster than shots allowed to have arrived | P1 669, P6 669 |
| M5 | fraction: a monster arriving at the minute of its shot counted as shot | P1 630, P6 630 |
| M6 | fraction: the monsters sorted by distance times speed | P1 860, P2 324, P5 113, P6 860 |
| M7 | heap: the shots two minutes apart | P1 1610, P4 507, P6 1610 |
| M8 | heap: the latest arrival shot first | P1 1385, P4 898, P6 1385 |
| M9 | solution: a monster arriving at the minute of its shot counted as shot | P1 1383, P6 1383 |
| M10 | solution: each arrival taken as one more than its rounded-down minute | P1 630, P6 630 |

## Benchmarks

The bench builds 20 games of 10^5 monsters once, each paced as the
harness's largest random case is, in a random order, and makes 200 calls
of the ★ arm, each call's game drawn from the checksum so far. Each call
is handed the lists themselves, not copies, and sorts its arrival
minutes with each language's own sort: C's `qsort`, Rust's
`sort_unstable`, the algorithm Kāra's integer `sort` uses, and Go's
`slices.Sort`. It checks clean as first written. Every implementation
prints `200 calls: checksum 312488583`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.42 s against Rust's 0.43 s (0.45 s with
overflow checks on), C's 2.7 s and Go's 2.0 s; Python takes 10.8 s.
