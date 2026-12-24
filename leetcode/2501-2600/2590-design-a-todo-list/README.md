# 2590. Design a Todo List

Design a todo list where users add tasks, mark them
complete, and list their pending tasks, optionally by
tag. Implement `TodoList`:

- `addTask(userId, taskDescription, dueDate, tags)`
  adds a task for that user and returns its id; ids
  start at `1` and increase sequentially across all
  users.
- `getAllTasks(userId)` returns the descriptions of
  the user's unfinished tasks ordered by due date.
- `getTasksForTag(userId, tag)` returns the same,
  restricted to tasks carrying `tag`.
- `completeTask(userId, taskId)` marks the task
  complete only if it exists, belongs to that user,
  and is unfinished; otherwise it does nothing.

Constraints: `1 <= userId, taskId, dueDate <= 100`,
`0 <= tags.length <= 100`, `1 <= taskDescription.length
<= 50`, `1 <= tags[i].length, tag.length <= 20`, all
due dates unique, strings are letters and digits, at
most `100` calls per method.

```
addTask(1, "Task1", 50, [])       ->  1
addTask(1, "Task2", 100, ["P1"])  ->  2
getAllTasks(1)                    ->  ["Task1", "Task2"]
getAllTasks(5)                    ->  []
addTask(1, "Task3", 30, ["P1"])   ->  3
getTasksForTag(1, "P1")           ->  ["Task3", "Task2"]
completeTask(5, 1)                ->  (nothing: not user 5's)
completeTask(1, 2)                ->  (Task2 completed)
getTasksForTag(1, "P1")           ->  ["Task3"]
getAllTasks(1)                    ->  ["Task3", "Task1"]
```

The last line is the ordering in miniature: Task3 is
due day 30, before Task1's day 50, so it lists first
even though it was added last. Ownership is the other
half of the design: ids are global, but completing is
checked against the owner, so user 5's call above
cannot touch user 1's task. The arms break due-date
ties by id (smaller first); the constraints promise
unique due dates, so ties never arise there, but the
harnesses exercise them anyway, along with duplicated
tags on one task (listed once), unknown users, unknown
ids, and completing the same task twice.

Each arm is a `TodoList` struct (`TodoListBrute` for
the brute) with `new`, `add_task`, `get_all_tasks`,
`get_tasks_for_tag` and `complete_task` in snake case.

## Approaches

| file | mechanism |
|---|---|
| `todo_list.kara` ★ | `Map[user, Vec[Task]]` in insertion order plus a global id counter; queries clone the owner's unfinished tasks, sort by (due, id), return descriptions, the tag query filtering by membership first; completing scans only the named user's list, so wrong-owner, unknown and already-done are no-ops by construction. add O(1), queries O(k log k), complete O(k) in the owner's tasks k |
| `todo_list_solution.kara` | the Solution template's arm: each user's tasks kept in answer order in a `SortedMap[(due, id), Task]` inside the user `Map`, so queries walk key order and never sort; completing scans the user's map for the id's due date, then marks through `get_mut` on its key. add O(log k), queries and complete O(k) |
| `todo_list_brute.kara` | one flat `Vec[Task]` with the owner on each task; a query repeatedly scans the whole list picking the smallest (due, id) unfinished task of the user (with the tag) not yet emitted -- selection, no maintained order; completing scans for the id-and-owner match. add O(1), queries O(n^2), complete O(n) |
| `differential.kara` | the three arms against a flat-record oracle, seven more properties |

Probing notes: the idiomatic forms all work as
written -- `users.entry(user_id).or_insert(Vec.new())`
and the same entry form inserting into a
`SortedMap[(i64, i64), Task]`, `ref self` query
receivers against `mut ref self` mutators, `own String`
/ `own Vec[String]` parameters for values stored in
the struct (a bare parameter borrows, and the checker
says so with the `own` fix named), `#[derive(Clone)]`
on `Task` for the query clones (without it, `clone()`
is refused with the derive named as the fix),
`tasks.iter().filter(...).map(|t| t.clone()).collect()`,
`sort_by` with a block closure comparing `due` then
`id`, `t.tags.contains(tag)` with a borrowed `String`
parameter, `iter_mut` marking completion in place,
walking a `SortedMap` in key order and marking through
`get_mut(key)`, `Vec[String]` equality in the
differential, and `f"[{names.join(",")}]"` for the
shown lines. Two borrow frictions, both caught by the
checker with the fix named: storing a bare `desc` /
`tags` parameter needs `own`, and in the brute's scan
`let task = self.tasks[i];` cannot move a non-Copy
`Task` out of an index -- `let task = ref
self.tasks[i];` is the borrow it suggests. The checker
also flags redundant `.clone()`s where a parameter only
borrows. No feature gap found; nothing here needs a
ledger row.

The harness encodes a call sequence as ops
`(kind, user, a, b, c)`: kind 0 adds for `user` a task
due `a` described `D<b>` (b in 0..20, so descriptions
repeat) with tags `P0`..`P3` picked by the bits of
`c`; kind 1 is `get_all_tasks(user)`; kind 2 is
`get_tasks_for_tag(user, P<a>)`; kind 3 is
`complete_task(user, a)`. Outputs fold into a checksum
by `(check * 131 + value + 1) % 1000000007` -- the op
kind first, then the returned id, or the result length
and each description's pool index in order.

The three arms print the same 4 lines: the public
example above (`1 2 [Task1,Task2] [] 3 [Task3,Task2]
[Task3] [Task3,Task1]`); a second scenario with tied
due dates broken by id, a duplicated tag listing its
task once, completing an unknown id, another user's
task and the same task twice, and an unknown user
throughout (`1 2 3 [B,C] [B] [C] [A] [] [] [] 4
[Solo]`); every sequence of 5 calls over an 8-call
alphabet (adds for two users with tied due dates and
overlapping tags, both users' `get_all`, a tag query,
and a completion that is often the wrong owner's or
already done) (`big sweep: 32768 sequences, 188057 in
all, checksum 891041229`); and 2000 random sequences
from the LCG (1..40 calls, half adds over users 1..5
with due dates 1..20 so ties are common, the rest
split between both queries and completions of ids
1..15, often unknown, another user's, or already
completed) (`2000 random sequences: 166430 in all,
checksum 155105401`). `todo_list.py` mirrors the ★ arm,
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle: a flat list of records (owner, id,
due, mask, done) answered by filtering and sorting a
clone on every query, sharing no storage shape with
any arm. Sequences use the harness recipe, except
descriptions are unique per add (`D0`, `D1`, ... in add
order) so a returned description identifies its task
and ordering and removal can be checked by name.
Completing is also checked against the first arm's own
`get_all_tasks` snapshot before and after, and every
sequence ends with a full final comparison for users
1..5. 1500 random sequences from the harness recipe.

| | property |
|---|---|
| P1 | every arm's query results equal the oracle's, during the sequence and at the end |
| P2 | add ids run 1, 2, 3, ... across all users, in every arm |
| P3 | query results are in strictly increasing (due, id) order |
| P4 | a tag result is a subset of the same user's full list (with P3, a subsequence) |
| P5 | a no-op completion -- unknown id, another user's, already done -- changes nothing |
| P6 | an applicable completion removes exactly that task |
| P7 | an unknown user has no tasks, in every arm |
| P8 | the arms agree with each other |

All 166,084 checks pass: `1500 sequences: checksum
772969221, 166084 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 random cases from the
LCG (1..16384 adds each, 146991 adds in all, over 50
users, due dates 1..100000, descriptions from a
64-name pool, tags `P0`..`P3` by mask; then every
third task completed by its owner and every seventh
not already completed attempted by the wrong user,
then `get_all` and one tag query for each of the 50
users, results folded into the checksum by pool
index). Every implementation prints `20 random cases:
checksum 545903673`; that sink was verified identical
across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation, so the numbers are as much about
building the workload from the LCG as about the map,
the clones and the sorts. BENCHTAB

Measured by hand under the build lock (load average
about 1.3; mins in parentheses), whole-process medians
of 5 runs after warmup, Python 3 runs: Kara 164.9 ms
(162.5), Rust 171.0 ms (160.7), C 70.1 ms (68.2),
Python 1301.6 ms -- Kara and Rust are level at the
median on this map-and-clone workload, and C's lead
comes with a representation caveat: its descriptions
and tags point into static pools where the others
clone strings per task and per query result. The Go
mirror is written but untested -- no Go toolchain on
this machine.
