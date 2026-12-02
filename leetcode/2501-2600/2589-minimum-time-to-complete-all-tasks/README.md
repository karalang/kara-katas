# 2589. Minimum Time to Complete All Tasks

There is a computer that can run an unlimited number of tasks at the
same time. You are given a 2D integer array `tasks` where `tasks[i] =
[start_i, end_i, duration_i]` says the `i`th task must run for a total
of `duration_i` seconds (not necessarily continuous) within the
inclusive time range `[start_i, end_i]`. The computer can be turned on
only when it needs to run a task, and turned off when it is idle.
Return the minimum time during which the computer needs to be on to
complete all tasks.

```
tasks = [[2,3,1],[4,5,1],[1,5,2]]  ->  2    (on at seconds 2 and 5)
tasks = [[1,3,2],[2,5,3],[5,6,2]]  ->  4    (on at seconds 2, 3, 5 and 6)
```

**Constraints:** `1 <= tasks.length <= 2000`; `tasks[i].length == 3`;
`1 <= start_i, end_i <= 2000`; `1 <= duration_i <= end_i - start_i + 1`.

## Approaches

| file | mechanism |
|---|---|
| `tasks.kara` ★ | the tasks sorted by end with `sort_by_key`; each window's on seconds counted in a `Vec[bool]`, and the seconds it still needs turned on from the end of its window backwards, where the most later tasks (which all end no earlier) can share them. O(n log n + n T) |
| `tasks_stack.kara` | the same greedy with the on seconds kept as a stack of disjoint `(first, last, running total)` intervals behind a sentinel: `partition_point` finds the intervals that reach into a window, the running totals give its on seconds, and what it still needs goes on as one interval ending at its end, swallowing the intervals that interval reaches. O(n log n) |
| `tasks_bellman.kara` | no greedy: difference constraints. With `on[i]` the on seconds among 1..i, each task asks `on[end] >= on[start - 1] + duration` and each second `on[i - 1] <= on[i] <= on[i - 1] + 1`; the least solution is reached by raising values from 0 until none is broken (Bellman-Ford's longest paths), and the answer is `on[last]` |
| `tasks_rec.kara` | recursion: one call per task in end order counts its window's on seconds and hands what it still needs to a second recursion that walks back from the window's end turning seconds on through a `mut ref Vec[bool]`. n deep, plus up to T deep for each walk |
| `tasks_iter.kara` | iterators: each window, a range, counted with `filter`, and the seconds still needed picked from its end with `rev`, `filter` and `take` and turned on; the answer is the count of on seconds |
| `tasks_solution.kara` | LeetCode's Rust template: `mut tasks: Vec<Vec<i32>>` sorted with `sort_unstable_by_key`, a `vec![false; 2001]` of on seconds, each window counted through an `on[s..=e]` slice; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and four
more (one second, a task that fills its window around a shorter one,
three tasks that can share one second, three that share nothing), then
2000 tasks `[k, 2000, 1]`, which one second serves, then 2000 random
lists of 1 to 8 tasks ending by 20 and 20 of 1 to 300 tasks ending by
300, each as a total of the answers and a checksum. `tasks.py` mirrors
the ★ arm and its output is byte-identical. The mirror was checked
against a brute force that tries every set of on seconds, smallest
first, on 2000 random lists of 1 to 5 tasks ending by 10, and the two
agreed on all of them.

## Check and fix

`check` found nothing on any of the five Kāra arms as first written,
and `karac fix --dry-run` had nothing to apply.

The template wrote `mut tasks: Vec<Vec<i32>>`, `sort_unstable_by_key`,
`vec![false; 2001]`, `for t in &tasks`, `filter(|&&b| b)`, `!on[i]`,
`struct Solution;` and a `Solution::` call with an `as i64` on its
result. `check` reports 7 errors and `karac fix` carries the arm in one
call, reporting 13 edits: the `mut` parameter becomes `tasks: own
Vec[Vec[i32]]` with a `let mut tasks = tasks;` rebinding; the generic
brackets take Kāra's spelling; `sort_unstable_by_key` becomes
`sort_by_key` and `vec![false; 2001]` becomes `Vec.filled(2001,
false)`; `&tasks` becomes `ref tasks`; the `&&` pattern goes, since a
Kāra pattern already matches through a reference; `!` becomes `not`;
the struct gets its braces; the `::` path becomes `.`; and the
adapter's `as i64` goes. The `on[s..=e]` slice and the `as usize` and
`as i32` casts stand. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every set of seconds the computer could be on, as a bit mask
over the seconds up to the last end, checked against every task's
window, and the fewest seconds of any set that serves every task kept.
It checks 400 random lists of 1 to 5 tasks ending by 8, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the tasks in reverse order: the same answer |
| P3 | each task listed twice: the same answer |
| P4 | the timeline turned around (second t becomes last + 1 - t): the same answer |
| P5 | a task needing every second from 1 to the last put on: the last end is the answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 lists, total 1410: checksum 255756897,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

P3 was first every task moved 3 seconds later, the same answer. No
mutant broke it, since no arm's slips depend on where the timeline
starts, so it was replaced by each task listed twice, which catches an
arm that miscounts the seconds a task already has.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the count bumped by what is still needed | P1 367, P2 44, P4 113, P5 365, P6 367 |
| M3 | ★: each on second counted twice | P1 162, P2 37, P4 81, P5 384, P6 162 |
| M4 | ★: each turned-on second counted twice | P1 236, P2 30, P3 236, P4 62, P5 356, P6 236 |
| M7 | stack: the overlap one too long | P1 40, P4 10, P6 40 |
| M9 | stack: a swallowed interval one short | P1 179, P2 33, P3 2, P4 137, P5 386, P6 179 |
| M10 | stack: a task needing one more second skipped | P1 240, P2 5, P4 33, P5 49, P6 240 |
| M12 | bellman: a raised end not marked as a change | P1 8, P2 16, P3 8, P4 20, P6 8 |
| M13 | bellman: two seconds a second allowed | P1 34, P6 34 |
| M14 | bellman: the last second left out | P1 329, P4 91, P5 400, P6 329 |
| M17 | rec: one second short | P1 400, P5 400, P6 400 |
| M18 | rec: an on second counted toward the need | P1 54, P2 39, P4 80, P5 360, P6 54 |
| M21 | rec: the most any one task added | P1 285, P2 36, P4 103, P5 386, P6 285 |
| M22 | iter: half the on seconds counted | P1 171, P2 26, P3 180, P4 70, P6 171 |
| M23 | iter: the seconds picked from the start | P1 67, P2 35, P4 85, P6 67 |
| M24 | iter: the on seconds not taken off | P1 187, P2 30, P3 199, P4 94, P6 187 |
| M27 | solution: the tasks sorted by start | P1 61, P2 58, P4 71, P6 61 |
| M30 | solution: a second already on turned on again | P1 8, P2 7, P3 57, P4 13, P5 57, P6 8 |

P1 and P6 kill all seventeen, P4 fifteen, P2 thirteen, P5 ten and P3
six.

Thirteen first edits were replaced. Eleven crashed with an index out
of bounds the same way under both backends, since an edit that makes a
task need more seconds than its window holds walks the turning-on loop
off the front of the timeline, and an edit to the sort order makes the
★ and rec arms size the timeline from a task that does not end last:
the ★ arm's tasks left unsorted, sorted by start, and its window's
last second not counted; the stack arm's overlap one short, a window
starting on an interval's last second not seen, and the new interval
one second too long; the rec arm's window's first second not counted
and tasks sorted by window length; and the template's window's last
second not counted, one second too many, and on seconds not taken off.
Two of their first replacements crashed the same way (an on second at
the window's end not counted, the stack's running total one short) and
gave way to M2 and M8. The Bellman arm's window read from its start
rather than the second before never settled and ran past its time
limit. The stack arm's interval starting at the window's start passed
over (`partition_point` with `<=` in place of `<`) survived all 400
lists: when an interval starts exactly at a window's start, the search
lands one interval earlier, and the running totals then count that
interval whole, which is what its overlap adds, so it is taken for an
equivalent mutant. Each was
replaced by an edit that makes a task need fewer seconds or counts
wrongly, which stays inside the timeline.

Fourteen are not kept, and none survives. Ten fail with the same
counts as a kept edit: one second short or each task one second short
in the ★, Bellman and template arms, too much taken off for the later
intervals in the stack arm, each turned-on second counted twice in the
rec arm and the template (M5, M15, M28, M11, M19, M29, as M17); each on
second counted twice in the template (M31, as M3); a second already on
turned on again in the ★ arm (M6, as M30); a task one second short
skipped in the rec arm (M20, as M10); and the tasks sorted by start in
the iter arm (M25, as M27). Four fail alone and are left out only for
the three-per-arm limit: the ★ arm's second turned on at the window's
end not counted (M2), the stack arm's new interval one second short
(M8), the Bellman arm's on never carried forward (M16), and the iter
arm's at least one second turned on per task (M26).

## Verification

Every arm prints the same output as `tasks.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 to 0.6 s, the iter arm 1.2 s, the template
2.2 s (it allocates 2001 seconds for every list), and the differential
1.1 s; under `karac __mir-llvm-asan` (compile included) the arms take
0.5 to 0.8 s and the differential 0.8 s.

## Benchmarks

The bench builds 4 lists of 2000 tasks ending by 2000, the
constraint's limits, once from its own generator, then makes 60
passes. Each pass sets one task of every list (picked by the generator)
to a new one, then asks every list, starting at an offset the checksum
so far picks, and folds each answer plus the pass into the checksum.
The bench uses the ★ arm in all five languages, each sorting a copy of
the tasks by end (Kāra and Rust copy a `Vec` of three-number `Vec`s, C
and Go a flat array of three-number records) and walking a bool array
of on seconds. Every implementation prints `60 passes over 4 lists of
2000 tasks: checksum 140646241`, under both a `KARAC_AUTO_PAR=0` build
and a default one.

BENCHTAB
