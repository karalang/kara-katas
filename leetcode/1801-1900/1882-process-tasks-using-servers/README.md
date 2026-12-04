# 1882. Process Tasks Using Servers

You are given two 0-indexed integer arrays `servers` and `tasks` of
lengths `n` and `m` respectively. `servers[i]` is the weight of the
`i`th server, and `tasks[j]` is the time needed to process the `j`th
task in seconds. Tasks are assigned to the servers using a task queue.
Initially, all servers are free, and the queue is empty. At second `j`,
the `j`th task is inserted into the queue (starting with the 0th task
being inserted at second 0). As long as there are free servers and the
queue is not empty, the task in the front of the queue will be assigned
to a free server with the smallest weight, and in case of a tie, it is
assigned to a free server with the smallest index. If there are no free
servers and the queue is not empty, we wait until a server becomes free
and immediately assign the next task. If multiple servers become free at
the same time, then multiple tasks from the queue will be assigned in
order of insertion following the weight and index priorities above. A
server that is assigned task `j` at second `t` will be free again at
second `t + tasks[j]`. Build an array `ans` of length `m`, where
`ans[j]` is the index of the server the `j`th task will be assigned to.
Return the array `ans`.

```
servers = [3,3,2],     tasks = [1,2,3,2,1,2]      ->  [2,2,0,2,1,2]
servers = [5,1,4,3,2], tasks = [2,1,2,4,5,2,1]    ->  [1,4,1,4,1,3,2]
```

**Constraints:** `servers.length == n`, `tasks.length == m`, `1 <= n, m
<= 2 * 10^5`, `1 <= servers[i], tasks[j] <= 2 * 10^5`.

The arms are `fn assign_tasks(servers: Vec[i64], tasks: Vec[i64]) ->
Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `assign_tasks.kara` ★ | the free servers in a `PriorityQueue` by (weight, index), the busy ones in another by (free at, weight, index); at each task's second every server back by then returns to the free queue, and with none free the task takes the first to come back. O((n + m) log n) |
| `assign_tasks_sorted_sets.kara` | the same two queues as `SortedSet`s of tuples, the smallest read by `min` and taken by `pop_first`. O((n + m) log n) |
| `assign_tasks_tree.kara` | the servers laid out by (weight, index) under a tree of the earliest second any server below is free; each task starts at its own second or the tree's least, whichever is later, and takes the leftmost server free by then. O(n log n + m log n) |
| `assign_tasks_map.kara` | the ★ arm's two queues, the free one collected from the servers, both captured by the closure `map` runs on each task. O((n + m) log n) |
| `assign_tasks_solution.kara` | a Rust solution as LeetCode's Rust users write it (two `BinaryHeap`s of `Reverse` tuples and a clock), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples
(`[2,2,0,2,1,2] [1,4,1,4,1,3,2]`); five edges, one server, equal weights
taken by index, the lightest server always back in time, a wait for the
server back first rather than the lightest, and two servers back at once
after a wait, the lighter taken (`[0,0,0] [0,1,2,0] [1,1,1] [0,1,1,1]
[1,0,1]`); the constraints' most, 2 * 10^5 servers and tasks at random
up to 32768, the same count with every weight equal and every task 2
* 10^5 seconds long, so all but the first tasks wait, and one server
under 2 * 10^5 tasks, each answer folded to one number (`the most:
979156713 104661532 44930498`); and 3000 random cases of 1 to 8 servers
of weight 1 to 5 and 1 to 12 tasks of 1 to 6 seconds (`3000 random
cases: 963 reuse the first server next, checksum 178112740`), where the
count is of cases whose task after the first `n` goes to the server of
task 0. `assign_tasks.py` mirrors the ★ arm, and its output is
byte-identical; a Python simulation second by second, with the queue and
every server's return kept as the statement says, agrees with it on 3000
more random cases. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, tree and map arms and the harness check clean as
first written. The sorted-sets arm read the busy set's smallest with
Rust's `busy.first()`, and check refused it (`E0236`): Kāra's
`SortedSet` calls it `min()`, and `karac fix` wrote `busy.min()`. The
Rust solution's `for (i, &w) in servers.iter().enumerate() {
free.push(Reverse((w, i))); }` found a compiler gap (B-2026-12-04-67). An
unannotated collection first filled with a tuple holding a `for` item of
a `Copy` type held the reference, `(ref i32, i64)`, where the item
pushed alone holds its value, and a `PriorityQueue`'s element was under
neither rule; so the queue kept a borrow of every tuple's part, and the
`while let` that refills it was refused (`E0516`) with no fix. Since
kara 7688360913 such a tuple holds its parts' values, and the solution takes
29 fixes by `karac fix`'s count. Its diff is: the two `use` lines
replaced by `struct Solution {}`; `Vec<i32>` to `Vec[i32]` three times;
`BinaryHeap::new()` to `PriorityQueue.new()` twice, as Kāra's queue pops
the smallest first, with every `Reverse((..))` around a pushed or
matched tuple dropped; `(i, &w)` and `(j, &t)` to `(i, w)` and `(j, t)`;
`vec![0; tasks.len()]` to `Vec.filled(tasks.len(), 0)`;
`Some(&Reverse((at, ..))) = busy.peek()` to `Some((at, ..)) =
busy.peek().cloned()` twice; the casts `j as i64` and `t as i64`
dropped, as an index is an `i64` and an `i32` widens by itself; and in
the harness, `Solution::` to `Solution.`. The solution takes and gives
`i32`s, so its harness narrows the lists and widens the answer. Every
arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the clock run one second at a time, each task joining the
back of a queue at its own second, and while a task waits and a server
is free, the front task given to the free server of least weight, then
least index, found by looking at every server. It runs 2000 random cases
of 1 to 6 servers of weight 1 to 4 and 1 to 10 tasks of 1 to 5 seconds,
with one more task drawn the same way. Each arm meets six properties on
each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | only the weights' order counts: every weight `w` made `2w + 1` gives the same answer |
| P3 | the servers listed backwards, their weights made distinct in their own order, take the same tasks under their new indices |
| P4 | one server in range for each task, the first task to the lightest server, and every task to the lightest when each takes one second |
| P5 | a task added at the end leaves the earlier tasks' servers |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 801460185, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed
and fails the same way under both backends, not by a crash. Each was the
first edit tried but one: the first edit tried for M10, the busy queue
ordered by index where it orders by weight, did not compile, as the
solution's weights are `i32`s and its indices `i64`s, so M10 is a second
edit.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a server back at a task's own second kept busy through it | P1 937, P4 1517, P6 3748 |
| M2 | ★: a task that waits timed from its own second, not from the server's return | P1 207, P6 828 |
| M3 | sorted sets: a server back from a task weighed one more | P1 705, P2 487, P3 632, P4 1438, P6 705 |
| M4 | sorted sets: every task that finds a server free started a second late | P1 937, P4 1517, P6 937 |
| M5 | tree: servers of equal weight laid out from the largest index | P1 1164, P3 1164, P4 723, P6 1164 |
| M6 | tree: every task finished a second early | P1 1132, P6 1132 |
| M7 | map: a server taken as back a second early | P1 1104, P6 1104 |
| M8 | map: a busy server's weight forgotten, so returns tie by index | P1 336, P3 780, P6 336 |
| M9 | solution: the clock never moved up to a task's own second | P1 1178, P4 1517, P6 1178 |
| M10 | solution: the clock moved to the first busy server's return even with a server free | P1 1478, P6 1478 |

## Benchmarks

The bench builds 50 cases of 1000 servers of weight up to 32768 and 10^4
tasks of 1 to 2000 seconds once, and makes 1000 calls of the ★ arm, each
call's case drawn from the checksum so far. Each call is handed the
lists themselves, not copies. Rust uses two `BinaryHeap`s of `Reverse`
tuples, Go two `container/heap` queues, and C two binary heaps of its
own. It checks clean as first written. Every implementation prints `1000
calls: checksum 996678583`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.97 s against Rust's 0.88 s (0.84 s with overflow checks on), C's 1.41 s and Go's 3.60 s; Python takes 8.6 s.
