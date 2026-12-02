# 1986. Minimum Number of Work Sessions to Finish the Tasks

There are `n` tasks assigned to you. The task times are represented as
an integer array `tasks` of length `n`, where the `i`th task takes
`tasks[i]` hours to finish. A work session is when you work for at most
`sessionTime` consecutive hours and then take a break. You should finish
the given tasks in a way that satisfies the following conditions: if you
start a task in a work session, you must complete it in the same work
session; you can start a new task immediately after finishing the
previous one; and you may complete the tasks in any order. Given `tasks`
and `sessionTime`, return the minimum number of work sessions needed to
finish all the tasks following the conditions above. The tests are
generated such that `sessionTime` is greater than or equal to the
maximum element in `tasks[i]`.

```
tasks = [1,2,3], sessionTime = 3          ->  2
tasks = [3,1,3,1,1], sessionTime = 8      ->  2
tasks = [1,2,3,4,5], sessionTime = 15     ->  1
```

**Constraints:** `n == tasks.length`; `1 <= n <= 14`; `1 <= tasks[i] <=
10`; `max(tasks[i]) <= sessionTime <= 15`.

The arms are `fn min_sessions(tasks: Vec[i64], session_time: i64) ->
i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_sessions.kara` ★ | over every set of tasks done, as a bit mask, the fewest sessions and then the least time used in the last of them, which is all the next task needs to know: it joins the last session if it fits, and opens a new one if not. O(2^n n) |
| `min_sessions_bfs.kara` | a breadth-first search over the sets of tasks done, one session a step: from each set, every set of the remaining tasks that fits in a session and holds the lowest remaining task, which some session must hold, so no order of the same sessions is searched twice; the first time every task is done is the answer. O(3^n) |
| `min_sessions_bins.kara` | bin packing tried for each count of sessions from the least the total time allows up, the tasks placed longest first by a search that skips a session whose load an earlier one already has. Exponential at worst |
| `min_sessions_bound.kara` | branch and bound: the tasks, longest first, placed into each open session with room or into a new one, every branch cut once it opens as many sessions as the best whole placement found. Exponential at worst |
| `min_sessions_solution.kara` | a Rust solution as LeetCode's Rust users write it (each set's total time by its lowest bit, then `dp[mask]` the least over every subset `sub` of `mask` that fits of `dp[mask ^ sub] + 1`, the subsets walked by `sub = (sub - 1) & mask`), carried to Kāra by `karac fix`. O(3^n) |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 2 1`);
four edges, one task that fills a session, 14 tasks that each fill one,
tasks that pair off exactly, and a case where placing the longest first,
each into the first session it fits, takes 3 where 2 will do (`1 14 3
2`); the constraints' most, 14 tasks, every one 1 against 15, every one
8 against 15, and three random draws (`the most: 1 14 7 5 6`); and 3000
random cases of 1 to 8 tasks from 1 to 10, the session from the longest
task to 15 (`3000 random cases: 651 in one session, checksum
166412739`). `min_sessions.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, every way to split the tasks
into sessions tried, agrees with it on 1500 random cases. Every arm
gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: the four arms and the harness check clean as first
written. The Rust solution takes 13 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]`;
`vec![0; full]` and `vec![i32::MAX; full]` to `Vec.filled(full, 0)` and
`Vec.filled(full, i32.MAX)`; `i32::MAX` to `i32.MAX`; `&&` to `and`; and
in the adapter, `|&x|` to `|x|`, `Solution::` to `Solution.`, and an `as
i64` on the `i32` answer, which widens itself, dropped.
`mask.trailing_zeros() as usize` stays as written. Every arm's output
matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every way to split the tasks into sessions, each task given
to an earlier session or a new one, and the fewest sessions of any split
whose sessions all fit. It runs 2000 random cases of 1 to 8 tasks from 1
to 10, the session from the longest task to 15. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the tasks in another order give the same |
| P3 | every task and the session doubled give the same; the doubled times pass the constraints' 10 and 15, which no arm relies on |
| P4 | one more task that fills a whole session takes one more |
| P5 | any one more task takes at most one more session and never fewer, and a session an hour longer never takes more |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 426330606,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Four
first edits were set aside as equivalent before they ran: the BFS's
demand that each session hold the lowest remaining task dropped, which
only searches the same sessions in more orders; the bins arm's first
count of sessions rounded down, which only tries one count more; the
bound arm's cut at `open.len() >= best` made `>`, which only searches
more; and its best started at `n` in place of `n + 1`, as a placement of
`n` sessions is never recorded but `n` is then the answer anyway.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a task that exactly fills the last session's room sent to a new one | P1 432, P6 1728 |
| M2 | ★: of two ways to the same sessions, the first kept whatever time the last has used | P1 7, P2 8, P6 28 |
| M3 | bfs: a session that exactly fills the time refused | P1 595, P4 2000, P5 390, P6 595 |
| M4 | bfs: every set's time summed from the first task | P1 1224, P2 897, P4 776, P6 1224 |
| M5 | bins: a session skipped when an earlier one is no fuller | P1 1, P6 1 |
| M6 | bins: a task left in its session when the search backs out | P1 2, P6 2 |
| M7 | bound: a task that exactly fills an open session refused | P1 397, P6 397 |
| M8 | bound: each new session opened a minute fuller than its task | P1 397, P6 397 |
| M9 | solution: no tasks counted as one session | P1 2000, P6 2000 |
| M10 | solution: every set of tasks taken to need no time | P1 1558, P4 2000, P6 1558 |

## Benchmarks

The bench draws ten sets of 14 tasks from 1 to 10 once, each with a
session from the longest task to 15, and makes 200 calls of the ★ arm,
each on the set the checksum so far picks. Every language allocates its
two lists of 16384 entries on each call. Every implementation prints
`200 calls: checksum 69195355`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.37 s against Rust's 0.29 s (0.37 s with overflow checks
on), C's 0.26 s and Go's 0.40 s; Python takes 7.2 s.
