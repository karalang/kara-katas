# 3476. Maximize Profit from Task Assignment

Given an integer array `workers`, where `workers[i]`
is the skill level of the `i`th worker, and a 2D
integer array `tasks`, where `tasks[i][0]` is the
skill requirement needed to complete that task and
`tasks[i][1]` is the profit earned from completing
it: each worker can complete **at most** one task,
and only a task whose skill requirement is **equal**
to their skill level. An **additional** worker joins
today who can take up *any* task, regardless of the
skill requirement (also at most one). Return the
maximum total profit that can be earned by optimally
assigning the tasks to the workers.

```
workers = [1,2,3,4,5],        tasks = [[1,100],[2,400],[3,100],[3,400]]  ->  1000
workers = [10,10000,100000000], tasks = [[1,100]]                          ->  100
workers = [7],                tasks = [[3,3],[3,3]]                        ->  3
```

**Constraints:** `1 <= workers.length <= 10^5`;
`1 <= workers[i] <= 10^9`; `1 <= tasks.length <=
10^5`; `tasks[i].length == 2`; `1 <= tasks[i][0],
tasks[i][1] <= 10^9`. Each arm is `fn
max_profit(workers: Vec[i64], tasks: Vec[Vec[i64]])
-> i64` (the solution arm as `Solution.max_profit`;
the brute arm as `max_profit_brute`), keeping
LeetCode's own method name (`maxProfit`) for the
question. The total can reach about `10^14`, past
`i32`, hence `i64` throughout.

One exchange argument serves the first two arms:
giving every regular worker the largest remaining
profit of exactly their skill first loses nothing,
because if the additional worker instead took a task
inside some skill's taken prefix, that skill's
workers would fall back to the best untaken profit of
the same skill, and the best remaining profit
anywhere -- which the additional worker then takes --
is at least as large.

## Approaches

| file | mechanism |
|---|---|
| `maximize_profit_from_task_assignment.kara` ★ | sort both sides and sweep skill by skill: tasks become `(skill, profit)` pairs sorted by skill ascending and profit descending within a skill (`sort_by` with a conditional `cmp`), the workers are `workers.sorted()`, and one pass meets each skill group of tasks with the workers of that skill, contributing the group's largest profits, one per such worker, while its first untaken profit (the largest remaining in the group, by the sort) is a candidate for the additional worker; the answer is the regular total plus the best such candidate; O((n + m) log (n + m)) |
| `maximize_profit_from_task_assignment_solution.kara` | the Solution template's arm, grouping instead of sorting: a `Map` from skill requirement to a largest-first `PriorityQueue` of profits, built through the entry API (`groups.entry(t[0]).or_insert(PriorityQueue.max_first()).push(t[1])`); each regular worker pops the largest remaining profit of exactly their skill through `groups.get_mut(w)`, and afterwards one pop per surviving queue (`groups.values_mut()`) finds the largest profit still queued anywhere for the additional worker; O((n + m) log m) |
| `maximize_profit_from_task_assignment_brute.kara` | enumerate the additional worker's choice outright -- every task in turn, plus taking nothing -- and for each choice let the regular workers pick one at a time, each scanning every task for the largest-profit unused one whose skill requirement equals their own (same-skill workers scanning in turn take that skill's profits largest first, and skills never compete, so the scan is exact once the additional worker's task is fixed); no sorting, no `Map`, no heap; O((m + 1)·n·m) |
| `differential.kara` | the three arms against a literal exhaustive-assignment oracle, fourteen more properties |

Idiomatic probing notes. Everything probed worked as
written, with one diagnostic to report: the star
arm's `tasks.iter().map(|t| (t[0], t[1])).collect()`
into `Vec[(i64, i64)]`, the conditional-comparator
`pairs.sort_by(|a, b| if a.0 != b.0 { a.0.cmp(b.0) }
else { b.1.cmp(a.1) })`, and `workers.sorted()`; the
solution arm's `Map[i64, PriorityQueue[i64]]` with
`entry(...).or_insert(PriorityQueue.max_first())
.push(...)`, `groups.get_mut(w)` with nested `match`
on the queue and its `pop()`, and
`groups.values_mut()` for the final sweep; the brute
arm's `Vec.filled(m, false)` used-table with the
`0..=m` enumeration of the additional worker's task
(`m` itself meaning taking nothing); the harness's
`shown.iter().map(|x| f"{x}").collect()` joined with
`" "`; and the differential's recursive oracle over a
bitmask of used tasks (`used & (1 << t)`,
`used | (1 << t)`), `tasks.iter().map(|x| [x[0],
x[1] * 3]).collect()` rebuilding the task list,
`Vec.filled(n, 99)` for the no-match workers, and the
flat subset-sum table. The one diagnostic:
`tasks.iter().rev().collect()` into `Vec[Vec[i64]]`
is rejected with `borrow_projection_copy` -- the
items are `ref Vec[i64]`, lent by the collection they
walk, and `collect` would move each one out of it --
and the diagnostic itself names the fix, `.cloned()`
before `collect`, which is what the differential
writes. That is the ownership rule working as
documented, not a feature gap; nothing here needs a
ledger row.

All three arms print the same 3 lines: the examples
above plus `[1]` with `[[1,5]]` (the additional
worker left with nothing), `[1,1]` with three
skill-1 tasks (every task taken), `[2,2]` with
`[[1,10],[2,3],[2,4],[3,9]]` (the additional worker
taking the unmatched skill-1 task), `[5]` with
`[[5,1],[6,100]]`, `[5,6]` with
`[[5,100],[5,99],[6,1]]` (the additional worker
taking the second-best skill-5 task), `[1,2,3]` with
only unmatched tasks, a `10^9`-skill worker with two
`10^9`-profit tasks (the `2000000000` total past
`i32`), three equal skill-7 tasks for two skill-7
workers, more workers than tasks, three skill-3
workers with two skill-3 tasks, `[1]` with three
unmatched tasks, shuffled workers and tasks
`[3,1,2]` / `[[3,30],[1,10],[2,20],[1,40]]`, `[2]`
with `[[2,50],[2,49],[3,48]]`, `[2,3]` with
`[[2,50],[3,49],[4,48]]` (all three tasks taken),
`[4,4,5]` with five tasks across skills 4, 5 and 6,
the minimum profit `[9]` / `[[9,1]]`, and
`[1,1000000000]` with a `999999999`-profit task,
space-joined (`1000 100 3 5 18 17 101 200 20
2000000000 9 17 11 9 100 99 147 140 1 1000000002`);
a big case, 300 workers and 300 tasks from fixed
formulas (worker skills `(i * 2654435761) % 50 + 1`,
task skills `(i * 40503) % 50 + 1`, profits
`(i * 2246822519) % 1000000000 + 1`, sized so the
brute arm's enumeration stays feasible), which
answers `150989977450`; and 2000 random cases from
the LCG (worker and task counts in `1..12`, skills in
`1..5`, profits in `1..20`, drawn counts, workers,
then each task's skill and profit, within the
constraints) (`2000 random cases: checksum
114085601`). The checksum folds in each answer as
`check = (check * 131 + got) % 1000000007`.
`maximize_profit_from_task_assignment.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: an exhaustive search over
assignments, visiting the workers in turn -- the
regular workers may take only an unused task whose
skill requirement equals their skill, the last
visited is the additional worker, who may take any
unused task, and each may also take nothing -- over
a bitmask of used tasks, keeping the best total over
every branch; no grouping, no sorting, no greedy
choice anywhere. 1500 random cases from the LCG
(worker and task counts in `1..8`, skills in `1..4`,
profits in `1..10`, so matching and unmatched
workers, surplus workers and surplus tasks are all
common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is at least the single most profitable task (the additional worker alone) |
| P3 | the answer never exceeds the sum of all profits |
| P4 | the answer never exceeds the largest `min(m, n + 1)` profits (at most one task per worker, additional included) |
| P5 | reversing the workers preserves the answer |
| P6 | reversing the tasks preserves the answer |
| P7 | tripling every profit triples the answer |
| P8 | shifting every skill, workers' and tasks' alike, by `7` preserves the answer |
| P9 | a worker whose skill no task requires changes nothing |
| P10 | an extra task never lowers the answer |
| P11 | an extra worker never lowers the answer |
| P12 | when no regular worker matches any task, the answer is the most profitable task |
| P13 | one worker and two tasks of their skill earn both profits |
| P14 | the answer is achievable: some subset of at most `n + 1` tasks has profits summing to it (subset-sum table) |
| P15 | the arms agree |

All 27,000 checks pass: `1500 cases: checksum
463791590, 27000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, as in the
harness.

## Benchmarks

The bench runs the ★ arm on 20 random cases of
100,000 workers and 100,000 tasks from the LCG
(skills in `1..1000`, profits in `1..1000000000`),
at the constraint maximum for both counts, folding
each answer into the checksum. With 1000 skills,
each skill has about 100 workers and 100 tasks, so
nearly every task is contestable and the sweep's
grouping, the two sorts and the generation loop all
do real work. Every implementation prints `20 random
cases: checksum 159300009`; that sink was verified
identical across the Rust, C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against the
mirrors before timing. Generation is inside the
timed region for every implementation; per case it
draws 300,000 LCG values against the algorithm's two
100,000-element sorts and linear sweep, so generation
and the algorithm are the same order of magnitude.
The Go mirror is written but untested -- no Go
toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.7 at the start and 1.8 at the end, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 290 ms, Rust 377 ms, C 921 ms, Python 7.01 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
