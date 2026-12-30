# 3683. Earliest Time to Finish One Task


You are given a 2D integer array `tasks` where
`tasks[i] = [si, ti]`. Each `[si, ti]` in
`tasks` represents a task with start time `si`
that takes `ti` units of time to finish. Return
the earliest time at which at least one task is
finished.

```
tasks = [[1, 6], [2, 3]] -> 5
tasks = [[100, 100], [100, 100],
         [100, 100]] -> 200
```

In the first example the tasks finish at `1 + 6
= 7` and `2 + 3 = 5`, so one task is finished at
time 5. In the second every task finishes at
`100 + 100 = 200`.

The constraints are `1 <= tasks.length <= 100`,
`tasks[i] = [si, ti]` and `1 <= si, ti <= 100`.
Each arm is `fn earliest_time(tasks: ref
Vec[Vec[i64]]) -> i64` (the solution arm as
`Solution.earliest_time`; the brute arm as
`earliest_time_brute`). The arms rely on `tasks`
being non-empty, as the constraints give.

The tasks are completely independent: no shared
resource, no ordering, nothing one task does
delays another. So each finish time is just `si
+ ti` and the answer is the minimum of those
sums, somewhere in `2..200`. The one trap is
minimizing the wrong thing: the task that starts
earliest need not finish first, and neither need
the shortest task. `[[2, 3], [5, 1], [1, 8], [4,
2]]` finishes at 5, 6, 9 and 6 -- the winner
`[2, 3]` neither starts earliest (`[1, 8]`,
finishing at 9) nor runs shortest (`[5, 1]`,
finishing at 6). Only the sum matters, and ties
are unremarkable: any task attaining the minimum
finish settles the answer.

## Approaches


The star arm is the iterator pipeline:
`tasks.iter().map(|t| t[0] + t[1]).min()`,
unwrapped under the non-empty guarantee. The
Solution arm materializes the finish times,
sorts them, and reads off the first. The brute
arm is the statement literally as a timeline
walk: candidate times from 2 upward, scanning
every task at each step for one finishing
exactly then. The differential checks all three
against an independent oracle that counts
finishers per time in a flat table and reads off
the first nonzero count.

| file | mechanism |
|---|---|
| `earliest_time.kara` ★ | iterator minimum: `iter().map(|t| t[0] + t[1]).min().unwrap()`; `O(n)` time, `O(1)` extra space |
| `earliest_time_solution.kara` | the Solution template's arm: collect the finish times, sort, take element 0; `O(n log n)` time, `O(n)` space |
| `earliest_time_brute.kara` | literal timeline walk: times from 2 upward, scanning all tasks for an exact finisher at each; `O(200 * n)` worst-case time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (flat finish-time count table, first nonzero count -- no iterator minimum, no sort, no timeline rescan), twenty-four properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. The natural pipeline
`tasks.iter().map(|t| t[0] + t[1]) .min()`
returns `Option[i64]`, empty exactly when there
are no tasks; written bare as the return value
it is a type error naming the `Option` and
suggesting `unwrap`, `unwrap_or(<default>)` or a
`match`, and both `.min().unwrap()` (the star
spelling, resting on the non-empty constraint)
and `.min().unwrap_or(200)` checked and ran, as
did the `fold(200, ...)` reduction and the
explicit running-minimum loop with
`best.min(...)`. The Solution arm's
`tasks.iter().map(...).collect()` into a
`Vec[i64]` with `finishes.sorted()[0]`, the
oracle's `Vec.filled(201, 0)` with `counts[t[0]
+ t[1]] += 1`, `tasks.clone()` with `reverse()`,
`tasks.sorted()` on `Vec[Vec[i64]]`, and
building transformed task lists by pushing `[s,
t]` pairs were all probed with `karac check` and
runs and work as written. One ownership spelling
was adjusted, not a gap: binding the last task
with `let last = tasks[tasks.len() - 1];` is
rejected as a move out of an index (`Vec[i64]`
is not `Copy`, with `ref` and `clone()`
suggested), so the differential indexes
`tasks[tasks.len() - 1][0]` and `[1]` directly.
The brute loop is written `while not found` with
an explicit flag rather than `while true`. No
gaps (classification: none).

All three arms print the same 3 lines. The first
line is the two examples plus extras, space-
separated: the examples `[[1, 6], [2, 3]]` and
three copies of `[100, 100]`; a lone `[1, 1]`
answering 2, the smallest possible finish, and a
lone `[100, 100]` answering 200; `[1, 100]` and
`[100, 1]` tying at 101 from opposite splits;
`[50, 50]`, `[1, 99]` and `[99, 1]` all tying at
100; `[[2, 3], [5, 1], [1, 8], [4, 2]]`
answering 5, the winner neither earliest-
starting nor shortest; `[[10, 1], [1, 10], [5,
5]]` answering 10 from the middle task; three
copies of `[3, 3]`; the winner last in `[[100,
1], [1, 1]]` and first in `[[1, 1], [100,
100]]`, both answering 2; `[[99, 100], [100,
99], [98, 100]]` answering 198 near the ceiling;
`[[1, 2], [2, 2], [3, 1]]` answering 3; `[[7,
8], [8, 7], [1, 20]]` answering 15; `[[40, 60],
[60, 40], [30, 30]]` answering 60; `[[5, 5], [4,
4], [6, 3]]` answering 8; `[[90, 10], [10, 90],
[50, 49]]` answering 99; `[[1, 99], [2, 98], [3,
97]]` answering 100; `[[20, 20], [19, 20], [20,
19]]` answering 39 with the last two tied; and
`[[6, 1], [1, 6], [2, 2]]` answering 4: `5 200 2
200 101 100 5 10 6 2 2 198 3 15 60 8 99 100 39
4`; a big case of 200 deterministic cases, case
`t` of length `1 + t % 100` (reaching the length
ceiling) with task `i` equal to `[1 + (37 * i +
11 * t) % 100, 1 + (53 * i + 7 * t) % 100]`, so
starts and durations each span `1..100` (`big
case: checksum 882585805`); and 1000 random
cases from the LCG (seed `3683`: length uniform
in `1..12`, each start and duration uniform in
`1..20` -- 90 cases are singletons, 59 tie for
the earliest finish and 941 have a unique
winner, the first task wins in 268 cases and the
last in 284, 494 answers are at most 10 and 506
are above 10, and 16 answer 2, the floor) (`1000
random cases: checksum 893118254`). Every
checksum folds each answer as `check = (check *
131 + ans) % 1000000007`. `earliest_time.py`
mirrors the ★ arm and its output is byte-
identical.

## Differential


`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it neither
reduces an iterator to its minimum as in the
star arm, nor sorts the finish times as in the
Solution arm, nor walks the timeline rescanning
the tasks as in the brute arm. It counts how
many tasks finish at each time in a flat table
indexed by finish time and reads off the first
time with a nonzero count. Cases are 1000 random
cases from the LCG (seed `3683`, the same
generation as the harness), the 200
deterministic big cases, the structured harness
cases, and degenerate and boundary inputs (the
smallest and largest single finishes, the
extreme splits, and the winner at each end
beside a ceiling task). The checksum folds each
oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples |
| P6 | the answer is in `2..200` and some task finishes exactly then |
| P7 | no task finishes earlier than the answer |
| P8 | minimality on the timeline: nothing finishes at or before `ans - 1` |
| P9 | reversing the task list leaves the answer unchanged |
| P10 | sorting the task list leaves the answer unchanged |
| P11 | rotating the task list leaves the answer unchanged |
| P12 | duplicating every task leaves the answer unchanged |
| P13 | concatenating the list with itself leaves the answer unchanged |
| P14 | appending a ceiling task `[100, 100]` leaves the answer unchanged |
| P15 | shifting every start later by 5 shifts the answer by 5 |
| P16 | swapping start and duration in every task leaves the answer unchanged |
| P17 | doubling every start and duration doubles the answer |
| P18 | the star arm is deterministic |
| P19 | each generated case is in the valid domain (`1 <= n <= 12`, starts and durations in `1..20`) |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | degenerate and boundary inputs, all arms against the oracle |
| P22 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P24 | singletons, tied and unique winners, first- and last-task wins, answers at most 10 and above 10, and floor answers of 2 all actually occur among the random cases (90, 59, 941, 268, 284, 494, 506 and 16) |

All 18,703 checks pass: `1000 cases: checksum
893118254, 18703 checks over 3 arms: 0
failures`. The checksum folds each oracle answer
as in the harness.

## Benchmarks


The bench runs the ★ arm on 20000 cases
generated in the loop. Each case is 100 tasks --
the length ceiling -- with start and duration
each in `1..100`, the full value range, drawn
two per task from the LCG seeded `3683` (`state
= (state * 1103515245 + 12345) % 2147483648`,
value `1 + (state / 65536) % 100`). Each case
runs the full star arm: map every task to its
finish `s + t` and take the minimum. Generation
is inside the timed region for every
implementation. The sink folds every answer as
`check = (check * 131 + ans) % 1000000007`.
Every implementation prints `20000 cases:
checksum 281559686`; that sink was verified on
the Kara bench source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc -O`, and
the overflow-checks twin), the C mirror (`clang
-O3`, with the tasks in flat static
start/duration arrays where the other mirrors
allocate a vector of vectors per case) and the
Python mirror. The Kara bench binary is built
and measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.4-2.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 98 ms |
| Rust (`rustc -O`) | 118 ms |
| Rust (`rustc -O`, overflow-checks) | 119 ms |
| C (`clang -O3`) | 16 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.54 s |
