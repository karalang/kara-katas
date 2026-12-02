# 1854. Maximum Population Year

You are given a 2D integer array `logs` where each `logs[i] = [birth_i,
death_i]` indicates the birth and death years of the `i`th person. The
population of some year `x` is the number of people alive during that
year. The `i`th person is counted in year `x`'s population if `x` is in
the inclusive range `[birth_i, death_i - 1]`. Note that the person is
not counted in the year that they die. Return the earliest year with the
maximum population.

```
logs = [[1993,1999],[2000,2010]]                 ->  1993
logs = [[1950,1961],[1960,1971],[1970,1981]]     ->  1960
```

**Constraints:** `1 <= logs.length <= 100`, `1950 <= birth_i < death_i
<= 2050`.

The arms are `fn maximum_population(logs: Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `maximum_population.kara` ★ | a change per year from 1950 to 2050, one up at each birth and one down at each death, summed in order; the first year the running count is highest is the answer. O(n + Y), Y = 101 years |
| `maximum_population_count.kara` | every year counted directly, each person alive in it counted by a `filter` in a closure, and the first year with the most kept. O(n Y) |
| `maximum_population_sweep.kara` | each birth and death as an event of +1 or -1, sorted, so a death sorts before a birth in the same year; the running count's first highest is the answer. O(n log n) |
| `maximum_population_map.kara` | the changes in a `SortedMap` from year to change, built with `entry(..).or_insert(0)`, walked in order of year. O(n log n) |
| `maximum_population_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `[0; 101]` array of changes indexed by `(year - 1950) as usize`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`1993
1960`); six edges, one person, one dying the year the next is born with
the tie taken at the earlier year, the last year anyone can be alive,
two inside a third, three born the same year and dying apart, and a
later year with more people than an earlier tie (`1975 1950 2049 1985
2000 1976`); the constraints' most, 100 people each born from 1950 to
2049 and dying one to 100 years after, up to 2050, over 1000 such lists,
the years summed (`the most: 2035904`); and 3000 random cases of 1 to 12
people born from 1950 to 1969 and living 1 to 8 years (`3000 random
cases: checksum 242214932`). `maximum_population.py` mirrors the ★ arm,
and its output is byte-identical. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 5 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `Vec<Vec<i32>>` to `Vec[Vec[i32]]`; and the
harness's `as i64` on the answer dropped, as an `i32` widens itself. Its
`[0; 101]`, `(log[0] - 1950) as usize` and `1950 + i as i32` are taken
as written. The solution takes and gives `i32`s, so its harness builds
each list of them. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every year from 1950 to 2050, each person born in or before
it and dying after it counted, and the first year with the most. It runs
2000 random cases of 1 to 12 people born from 1950 to 1969 and living 1
to 8 years. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | someone is alive in the year given |
| P3 | the people in reverse order give the same year |
| P4 | every birth and death 5 years later gives the year 5 later |
| P5 | one more person, alive only in the year given, keeps it |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 981715177, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a tie taken at the later year | P1 1414, P6 5656 |
| M2 | ★: each death counted a year late | P1 654, P6 2616 |
| M3 | count: a person counted alive in the year they die | P1 654, P6 654 |
| M4 | count: 1951 never tried | P1 76, P2 1, P4 76, P6 76 |
| M5 | sweep: the events of one year left in the order met | P1 387, P3 624, P5 66, P6 387 |
| M6 | sweep: a tie taken at the later year | P1 831, P6 831 |
| M7 | map: each death counted a year early | P1 841, P2 26, P4 26, P6 841 |
| M8 | map: a year with one person alive never taken | P1 294, P2 294, P4 294, P6 294 |
| M9 | solution: each year read one late | P1 2000, P2 69, P5 1138, P6 2000 |
| M10 | solution: each year's change read alone, not summed | P1 1296, P6 1296 |

## Benchmarks

The bench builds 1000 lists of 100 people once, each born from 1950 to
2049 and dying one to 100 years after, up to 2050, and makes 3 * 10^5
calls of the ★ arm, each call's list drawn from the checksum so far.
Each call is handed the list itself, not a copy; C hands each person as
their own two-number array, as LeetCode's C signature takes them. It
checks clean as first written. Every implementation prints `300000
calls: checksum 799403828`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.14 s against Rust's 0.17 s (0.15 s with
overflow checks on), C's 0.10 s and Go's 0.22 s; Python takes 4.8 s.
