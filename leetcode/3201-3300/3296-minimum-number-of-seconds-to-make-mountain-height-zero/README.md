# 3296. Minimum Number of Seconds to Make Mountain Height Zero

You are given an integer `mountainHeight` denoting the height of a
mountain. You are also given an integer array `workerTimes`
representing the work time of workers in seconds. The workers work
simultaneously to reduce the height of the mountain. For worker `i`, to
decrease the mountain's height by `x`, it takes `workerTimes[i] +
workerTimes[i] * 2 + ... + workerTimes[i] * x` seconds. Return an
integer representing the minimum number of seconds required for the
workers to make the height of the mountain 0.

```
mountainHeight = 4, workerTimes = [2,1,1]     ->  3
mountainHeight = 10, workerTimes = [3,2,2,4]  ->  12
mountainHeight = 5, workerTimes = [1]         ->  15
```

**Constraints:** `1 <= mountainHeight <= 10^5`, `1 <= workerTimes.length
<= 10^4`, `1 <= workerTimes[i] <= 10^6`.

## Approaches

A worker with time `t` lowers the mountain by `x` in `t x (x + 1) / 2`
seconds, so the arms either search on the seconds or hand out the
height one unit at a time to whoever would finish it soonest.

| file | mechanism |
|---|---|
| `seconds.kara` ★ | binary search on the seconds `T`, each worker's share `(isqrt(8 T / t + 1) - 1) / 2`, the integer square root from `f64` and corrected both ways. O(n log(t H^2)) |
| `seconds_heap.kara` | one unit at a time from a min-first `PriorityQueue` of (finish time of the next unit, units done, time); the last unit handed out finishes last. O(H log n) |
| `seconds_nested.kara` | the same binary search on `T`, each worker's share from a second binary search on `x` rather than a square root. O(n log(t H^2) log H) |
| `seconds_sorted.kara` | the greedy of the heap arm over a `SortedSet` of (finish time, worker), `pop_first` and put back. O(H log n) |
| `seconds_solution.kara` | a Rust solution as LeetCode's Rust users write it: binary search on the seconds from a bound of `10^6 H (H + 1) / 2`, each share by the quadratic formula in `f64`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (a mountain of 1, and the largest mountain for one worker of the
largest time), on one line; a mountain of 100000 against 10000 workers,
the constraints' most, with times up to 10^6, then up to 10, then all
1, on one line; then 3000 random cases, a mountain of 1 to 40 and 1 to
6 workers with times 1 to 12, folded into a sum and a checksum.
`seconds.py` mirrors the ★ arm with Python's exact `math.isqrt`, and
its output is byte-identical.

```
[3, 12, 15, 5, 5000050000000000]
[15447900, 240, 55]
3000 random cases: second sum 1390394, checksum 675650259
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to split the height among the workers, each
worker's seconds `t + 2 t + .. + x t` summed term by term, the slowest
worker's seconds that split's time, and the fastest split. It draws
2000 random cases, a mountain of 1 to 8 and 1 to 4 workers with times
1 to 6, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at most the fastest worker's seconds for the whole mountain, and at least its seconds for the height shared evenly, rounded up |
| P3 | the workers in reverse order: the same answer |
| P4 | every time multiplied by 3: the answer multiplied by 3 |
| P5 | one more worker, with the slowest time: no more seconds |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 cases, second sum 44217: checksum 363439979, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same cases, over every split, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the search's upper bound t H, not t H (H + 1) / 2 | P1 1019, P2 643, P6 1019 |
| M2 | ★: each share taken as isqrt(2 T / t) | P1 1421, P2 767, P6 1421 |
| M3 | heap: each unit's cost growing linearly | P1 1491, P2 980, P6 1491 |
| M4 | heap: one unit too few handed out | P1 1671, P2 863, P6 1671 |
| M5 | nested: a share that ends exactly on time refused | P1 1257, P4 1257, P6 1257 |
| M6 | nested: each share worked out for half the seconds | P1 1257, P6 1257 |
| M7 | sorted: the next finish time one unit behind | P1 1637, P2 1017, P6 1637 |
| M8 | sorted: every worker entered as worker 0 | P1 1079, P2 386, P3 859, P6 1079 |
| M9 | solution: the quadratic formula rounding half up | P1 1890, P2 1453, P4 611, P6 1890 |
| M10 | solution: the upper bound for a worker time of 1 | P1 790, P2 675, P4 1765, P6 790 |

The ★ arm's first mutation was at first its square root's upward
correction loosened, `(r + 1) * (r + 1) < v`, so that a perfect square
would come out one short. No check failed: the differential's values are
small enough that `f64` takes those square roots exactly, so the
correction has nothing to correct. It was replaced by M1.

## Benchmarks

The bench runs the ★ arm on 140 cases of a mountain of 100000 and 10000
workers, the constraints' most, with times up to 10^6, all drawn before
any is answered, in all five languages; C, Rust and Go take the square
root from `f64` and correct it as the ★ arm does, and Python uses
`math.isqrt`. Every implementation prints `140 cases of 10000 workers:
second sum 2104017489, checksum 228785683`.

BENCHTAB

## Verification

All five arms print the same output as `seconds.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

All four arms of my own checked clean as written: `(v as f64).sqrt() as
i64`, a `PriorityQueue[(i64, i64, i64)]` of tuples popped smallest first
and destructured as `let (at, done, t) = queue.pop().unwrap()`, a sum
over `worker_times.iter().map(..)` into an annotated `i64`, and a
`SortedSet[(i64, i64)]` emptied by `pop_first`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 9 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `for &t in` lost its `&`; and
in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&v|` lost its `&` and
`Solution::` became `Solution.`. The literal `1_000_000`, the `f64`
arithmetic `((2.0 * mid as f64 / t as f64) + 0.25).sqrt() - 0.5` with
its `as i64`, and the `mountain_height as i32` in the glue passed as
written.
