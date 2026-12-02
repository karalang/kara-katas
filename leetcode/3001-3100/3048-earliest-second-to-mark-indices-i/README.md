# 3048. Earliest Second to Mark Indices I

You are given two **1-indexed** integer arrays, `nums` and,
`changeIndices`, having lengths `n` and `m`, respectively.

Initially, all indices in `nums` are unmarked. Your task is to mark
**all** indices in `nums`.

In each second, `s`, in **order** from `1` to `m` (**inclusive**), you
can perform **one** of the following operations:

- Choose an index `i` in the range `[1, n]` and **decrement**
  `nums[i]` by `1`.
- If `nums[changeIndices[s]]` is **equal** to `0`, **mark** the index
  `changeIndices[s]`.
- Do nothing.

Return *an integer denoting the **earliest second** in the range* `[1,
m]` *when **all** indices in* `nums` *can be marked by choosing
operations optimally, or* `-1` *if it is impossible.*

```
nums = [2, 2, 0], changeIndices = [2, 2, 2, 2, 3, 2, 2, 1]  ->  8
nums = [1, 3], changeIndices = [1, 1, 1, 2, 1, 1, 1]        ->  6
nums = [0, 1], changeIndices = [2, 2, 2]                    ->  -1
```

**Constraints:** `1 <= n == nums.length <= 2000`; `0 <= nums[i] <=
10^9`; `1 <= m == changeIndices.length <= 2000`; `1 <=
changeIndices[i] <= n`.

## Approaches

| file | mechanism |
|---|---|
| `mark.kara` ★ | a binary search on the answer, since whatever can be done by second s can be done by any later one. The check walks seconds 1 to s: an index is marked at the last second in that span that names it, every other second is banked as a free decrement, and a mark must find its value paid from the bank. O((n + m) log m) |
| `mark_scan.kara` | the same check, run for s = 1, 2, ... by `find` on the range until one passes. O(m (n + m)) |
| `mark_deadlines.kara` | earliest-deadline scheduling: each index's deadline is its last naming second; sorted by deadline, the k-th must leave room for k marks and every decrement of the first k. The first passing second by `partition_point`. O((n log n + m) log m) |
| `mark_backward.kara` | the check walked from second s down to 1: an index met for the first time is met at its last naming second, so it is marked there and its value joins the decrements owed; any other second pays one off. O((n + m) log m) |
| `mark_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `check` closure `\|t: usize\| -> bool` with the last naming seconds in a `vec![0; n]`, binary searched with `let (mut l, mut r) = (1, m + 1)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 2000
indices of 0 and 2000 seconds, LeetCode's most, each index named in
turn, and 500 indices holding 1 named in turn four times over; then a
sum and a checksum over 5000 random cases of 1 to 8 indices holding 0
to 3 and 1 to 40 seconds. `mark.py` mirrors the ★ arm and its output
is byte-identical.

```
8 6 -1
2000 1000
5000 random cases: second sum 37148, checksum 190247084
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every state the game can be in, each index's value and
whether it is marked packed into an `i64`, carried forward a second at
a time in a `SortedSet` through every move the statement allows
(decrement any index, mark the named one if it is 0, or do nothing),
until a state with every index marked is reached. It draws 2000 random
cases of 1 to 3 indices holding 0 to 2 and 1 to 12 seconds, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the indices numbered from the other end: the same answer |
| P3 | one more second naming index 1: the same answer, or m + 1 where it was -1 |
| P4 | every value raised by one: no earlier, and -1 if it was |
| P5 | -1, or at least n plus the values' sum and at most m, with every index named by then |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, second sum 4618: checksum
879059204, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases, its states
tuples in a `set`, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each index marked at its first naming second | P1 987, P6 987 |
| M2 | ★: the search never past m, so never -1 | P1 604, P3 604, P5 571, P6 604 |
| M3 | scan: a mark allowed one decrement short | P1 920, P5 911, P6 920 |
| M4 | scan: an index never named not refused | P1 765, P5 765, P6 765 |
| M5 | deadlines: the marks' own seconds not counted | P1 986, P5 979, P6 986 |
| M6 | deadlines: indices ordered by value, not deadline | P1 302, P2 171, P6 302 |
| M7 | backward: decrements still owed forgiven | P1 1090, P5 1084, P6 1090 |
| M8 | backward: the walk starting a second early | P1 1396, P6 1396 |
| M9 | solution: a debt of one decrement allowed | P1 920, P5 911, P6 920 |
| M10 | solution: each free second counted twice | P1 606, P5 601, P6 606 |

## Benchmarks

The bench draws 1000 cases of 200 indices holding 0 to 5 and 2000
seconds, LeetCode's most, all first, then answers each 10 times by the
★ arm in all five languages, every answer folded into the checksum.
Every implementation prints `1000 cases of 200 indices and 2000
seconds, 10 rounds: checksum 695326834`.

BENCHTAB

## Verification

All five arms print the same output as `mark.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The backward arm checked clean as written. The ★ arm's `let (mut lo,
mut hi) = ..` was refused (E0001) and `karac fix` wrote `let mut (lo,
hi)`. The scan arm's `find(|s| .. *s)` and the deadlines arm's
`sort_by_key(|i| deadline[*i])` took the `&` Rust lends both closures;
Kāra passes the item itself, so both `*`s were refused (E0209) and
fixed away, while the deadlines arm's `partition_point(|s| .. *s)`,
which takes a reference in Kāra as in Rust, passed as written.

LeetCode's Rust template took 29 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; the closure `|t: usize| -> bool` became `|t: i64|`,
its return type dropped, and the `as usize` casts on the indices became
`as i64`; `vec![0; n]` became `Vec.filled(n, 0)`; `|&x|` lost its `&`;
`nums[i] as i64` lost its cast as a widening the compiler does itself;
`let (mut l, mut r)` became `let mut (l, r)`; the `&Vec<i64>`
parameters became `ref Vec[i64]`, and `Solution::` took `.`, the final
`as i64` gone. The closure's early `return false`s passed as written.
