# 3408. Design Task Manager

Design a task manager where each task belongs to a
user and carries a priority. Implement `TaskManager`:

- `TaskManager(tasks)` initializes with a list of
  `[userId, taskId, priority]` triples.
- `add(userId, taskId, priority)` adds a task; the
  `taskId` is guaranteed not to exist already.
- `edit(taskId, newPriority)` updates the priority of
  an existing task.
- `rmv(taskId)` removes an existing task.
- `execTop()` executes the task with the highest
  priority across all users, breaking ties toward the
  larger `taskId`, removes it, and returns its
  `userId`; if no tasks remain it returns `-1`.

Constraints: `1 <= tasks.length <= 10^5`,
`0 <= userId, taskId <= 10^5`,
`0 <= priority, newPriority <= 10^9`, at most
`2 * 10^5` calls in total, and every `taskId` is valid
for the call it appears in.

```
TaskManager([[1,101,10],[2,102,20],[3,103,15]])
add(4, 104, 5)
edit(102, 8)
execTop()        ->  3   (task 103, priority 15)
rmv(101)
add(5, 105, 15)
execTop()        ->  5   (task 105, priority 15)
```

The edit is the whole design in miniature: task 102
starts as the top task at priority 20, but the edit
drops it to 8, so task 103 executes first. Any
structure that cannot find and re-rank an arbitrary
task -- or tell that its old ranking is stale -- gets
this wrong. The arms are total outside the stated
guarantees, and the harnesses exercise that: a
duplicate `add` replaces the task, an `edit`/`rmv` of
an unknown id is a no-op, ids are re-added after
execution or removal, and `execTop` on an empty
manager returns `-1`.

Each arm is a `TaskManager` struct (`TaskManagerBrute`
for the brute) with `new(tasks)` taking
`Vec[(userId, taskId, priority)]`, and `add`, `edit`,
`rmv`, `exec_top` in snake case.

## Approaches

| file | mechanism |
|---|---|
| `task_manager.kara` ★ | truth in a `Map[taskId, (userId, priority)]`, plus a largest-first `PriorityQueue[(priority, taskId)]` whose entries may go stale: `edit` and duplicate `add` push a fresh entry, `rmv` only deletes from the map, and `exec_top` pops until the top entry still matches the map. The tuple order is the exec rule itself. A stale entry that matches again (edit away and back, remove and re-add at the same priority) names the same key as the live entry, the user comes from the map either way, and the surplus copy is discarded once the task is gone. add/edit/exec_top O(log n) amortized, rmv O(1) |
| `task_manager_solution.kara` | every live task kept in exec order in a `SortedMap[(priority, taskId), userId]`, with the same `Map` alongside so `edit`/`rmv` can find the key to delete; nothing goes stale, a duplicate add or edit removes the old key first, and `exec_top` is one `pop_last`. All operations O(log n) |
| `task_manager_brute.kara` | one flat `Vec[(userId, taskId, priority)]`; duplicate add and `edit` rewrite the matching tuple in place, `rmv` swap-removes it, and `exec_top` scans for the largest (priority, taskId) and swap-removes it. All operations O(n) |
| `differential.kara` | the three arms against a flat-record oracle that sorts a clone on every exec, eight properties |

Probing notes: the idiomatic forms all work as
written -- `PriorityQueue.max_first()` over
`(i64, i64)` tuples popping lexicographically largest
first (so `(priority, taskId)` needs no custom
comparator and no negation), `PriorityQueue`
`max_first_from` on a vec of tuples, `peek`/`pop`
returning `Option`, a match guard
`Some((user, current)) if current == priority`,
`Map.get`/`insert`/`remove` with tuple values
(`remove` returning the old `Option`, discardable as a
statement), `SortedMap[(i64, i64), i64]` with
`insert`/`remove` on tuple keys and `pop_last()` /
`last()` returning `Option[((priority, taskId),
userId)]`, a constructor taking
`Vec[(i64, i64, i64)]` and destructuring
`for (user_id, task_id, priority) in tasks.iter()`,
tuple field access `tasks[i].1`, in-place tuple
rewrite `tasks[i] = (...)`, and `swap_remove` in the
brute. One naming miss, not a gap: `SortedMap` has no
`last_key` (E0236); `last()` and `pop_last()` cover
it. No feature gap found; nothing here needs a ledger
row.

The harness encodes a call sequence as ops
`(kind, a, b, c)`: kind 0 is `add(a, b, c)`, kind 1
is `edit(a, b)`, kind 2 is `rmv(a)`, kind 3 is
`exec_top()`. Outputs fold into a checksum by
`(check * 131 + got) % 1000000007` -- the op kind + 10
first, then the returned userId for `exec_top`, so a
`-1` folds into a check the kind fold has already
made positive. The total is the sum of
`returned userId + 1` over `exec_top` calls.

The three arms print the same 4 lines: the public
example above (`3 5`); a second scenario with a
priority tie broken by the larger taskId, an edit up
into a tie, userId/taskId/priority all 0, a removed
id re-added under another user, exec on empty, a
duplicate add replacing at priority `10^9`, and
unknown edit/rmv (`9 8 10 7 11 -1 13 -1`); every
sequence of 5 calls over an 8-call alphabet (two adds
tied at priority 10, a higher add, an edit up into
its tie, an edit down to 0, a remove, and `exec_top`
twice) (`big sweep: 32768 sequences, 51934 in all,
checksum 478726747`); and 2000 random sequences from
the LCG (1..40 calls, adds over users 0..5, taskIds
0..12 and priorities 0..20 so ties, duplicate adds
and id reuse are common, edits and removes often
naming unknown ids, exec often finding the manager
empty) (`2000 random sequences: 30911 in all,
checksum 252884777`). `task_manager.py` mirrors the
★ arm (heap entries negated, as `heapq` pops
smallest), and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: a flat list of
`(userId, taskId, priority)` records whose `exec_top`
sorts a clone by (priority, taskId) and takes the
last, sharing no storage shape with any arm.
Sequences use the harness recipe, and every sequence
ends with a full drain compared step by step, then
one more `exec_top` on the emptied managers. 1500
random sequences from the harness recipe.

| | property |
|---|---|
| P1 | every arm's `exec_top` equals the oracle's, during the sequence and through the final drain |
| P2 | `exec_top` returns `-1` exactly when no tasks remain |
| P3 | the executed task is the oracle's top record and is gone afterwards |
| P4 | on a priority tie the executed task is the largest taskId at that priority |
| P5 | an unknown `edit`/`rmv` changes nothing |
| P6 | a duplicate `add` replaces: one record, new user and priority |
| P7 | `edit` keeps the owner and sets the priority |
| P8 | the arms agree with each other |

All 91,020 checks pass: `1500 sequences: checksum
550414957, 91020 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 random cases from the
LCG (1..16384 initial tasks each, taskIds `0..n-1`,
users 0..999, priorities 0..999999; then `n` further
calls -- edit 3/10 and rmv 2/10 naming an initial
taskId, which may already be gone, add 2/10 of a
fresh taskId, `exec_top` 3/10 -- then a full drain,
every `exec_top` result folded into the checksum).
Every implementation prints `20 random cases:
checksum 886451848`; that sink was verified identical
across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation, so the numbers are as much about
building the workload from the LCG as about the map
and the lazy heap. The C mirror's map is open
addressing with linear probing and tombstones, sized
once per case. BENCHTAB


Measured by hand under the build lock (load average
about 0.9 at the start and 1.3 at the end, so the
medians are soft), one warmup run then medians of 5
runs: Kara 94 ms, Rust 85 ms, C 3.19 s, and Python 1.19 s (median of 3).
The Go mirror is written but untested -- no Go toolchain
on this machine.

The Go mirror is written but untested -- no Go
toolchain on this machine.
