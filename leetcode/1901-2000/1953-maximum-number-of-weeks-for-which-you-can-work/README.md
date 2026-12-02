# 1953. Maximum Number of Weeks for Which You Can Work

There are `n` projects numbered from `0` to `n - 1`. You are given an
integer array `milestones` where each `milestones[i]` denotes the number
of milestones the `i`th project has. You can work on the projects
following these two rules: every week, you will finish exactly one
milestone of one project, and you must work every week; you cannot work
on two milestones from the same project for two consecutive weeks. Once
all the milestones of all the projects are finished, or if the only
milestones that you can work on will cause you to violate the above
rules, you will stop working. Note that you may not be able to finish
every project's milestones due to these constraints. Return the maximum
number of weeks you would be able to work on the projects without
violating the rules mentioned above.

```
milestones = [1,2,3]  ->  6
milestones = [5,2,1]  ->  7
```

**Constraints:** `n == milestones.length`, `1 <= n <= 10^5`, `1 <=
milestones[i] <= 10^9`.

The arms are `fn number_of_weeks(milestones: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `number_of_weeks.kara` ★ | one pass for the sum and the largest: only the largest project can strand milestones, as the others, `rest` of them, can fence at most `rest + 1` of its milestones apart, so every milestone is done unless the largest outnumbers that, and then the work is `2 * rest + 1` weeks. O(n) |
| `number_of_weeks_sorted.kara` | the projects sorted, the largest last, the rest summed from a slice, and the work the rest and as many of the largest's as they can fence, `rest + largest.min(rest + 1)`. O(n log n) |
| `number_of_weeks_fold.kara` | one `fold` carrying the sum and the largest as a tuple, and the answer a `min` of the two cases. O(n) |
| `number_of_weeks_iter.kara` | the sum and the largest taken by `sum` and `max` in two passes, and the case split written out as `2 * largest > total + 1`. O(n) |
| `number_of_weeks_solution.kara` | a Rust solution as LeetCode's Rust users write it (the sum widened to `i64` in a `map`, and `*milestones.iter().max().unwrap()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`6 7`); five
edges, one project of one milestone and of ten, two equal projects, a
largest that strands milestones, and one that just fits (`1 1 6 5 21`);
the constraints' most, 10^5 projects of 10^9 milestones, one of 10^9
among 99999 of one, and 10^5 random sizes up to 10^9 (`the most:
100000000000000 199999 46804822335374`); and 3000 random cases of 1 to 6
projects of 1 to 12 milestones, half the time the first made the sum of
them all and up to 4 more, so that it outnumbers the others (`3000
random cases: checksum 388165042`). `number_of_weeks.py` mirrors the ★
arm, and its output is byte-identical; Python's literal reading, every
schedule tried, memoized on the milestones left and the project last
worked, agrees with it on 2951 smaller cases of 1 to 5 projects of 1 to
6 milestones, drawn the same way, that sum to at most 40. Every arm
gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written. The Rust solution takes 7 fixes by `karac fix`'s count, and its
diff is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]`; `map(|&x|
x as i64)` to `map(|x| x as i64)`; and in the adapter, `Vec<i32>` to
`Vec[i32]` and `Solution::` to `Solution.`. Every arm's output matches
on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every schedule tried, one milestone a week and never the same
project two weeks running, and the longest kept, memoized in a `Map` on
the milestones left and the project last worked. It runs 2000 random
cases of 1 to 4 projects of 1 to 4 milestones, half the time the first
made the sum of them all and up to 2 more. Each arm meets six properties
on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the projects in reverse order |
| P3 | one more project of one milestone adds one week when every milestone was done, and two when the largest stranded some |
| P4 | every project twice over, so that no project outnumbers the rest, finishes every milestone |
| P5 | the largest project split in two halves never shortens the work |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 845003834,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a largest two beyond the rest taken to fit | P1 321, P3 355, P6 1284 |
| M2 | ★: the last project taken as the largest | P1 787, P2 835, P3 322, P6 3148 |
| M3 | sorted: one fewer of the largest's milestones fenced | P1 1510, P6 1510 |
| M4 | sorted: the rest summed without the smallest, not the largest | P1 1442, P3 1457, P4 1442, P5 1184, P6 1442 |
| M5 | fold: the last week of a stranded run not counted | P1 1510, P6 1510 |
| M6 | fold: the smallest carried, not the largest | P1 1253, P6 1253 |
| M7 | iter: a largest two beyond the rest taken to fit | P1 321, P3 355, P6 321 |
| M8 | iter: two weeks short of a stranded run | P1 1253, P3 321, P6 1253 |
| M9 | solution: the last week of a stranded run not counted | P1 1253, P3 321, P6 1253 |
| M10 | solution: the smallest taken as the largest | P1 842, P3 305, P6 842 |

## Benchmarks

The bench builds ten lists of 10^5 projects once, five of random sizes
up to 10^9 and five of sizes up to 100 with one of 10^9 among them,
which strands milestones, and makes 1000 calls of the ★ arm, each on the
list the checksum so far picks. Every implementation makes the same one
pass. Every implementation prints `1000 calls: checksum 670734179`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.09 s against Rust's 0.11 s (0.10 s with
overflow checks on), C's 0.11 s and Go's 0.11 s; Python takes 4.9 s.
