# 2948. Make Lexicographically Smallest Array by Swapping Elements

You are given a **0-indexed** array of **positive** integers `nums` and
a **positive** integer `limit`.

In one operation, you can choose any two indices `i` and `j` and swap
`nums[i]` and `nums[j]` **if** `|nums[i] - nums[j]| <= limit`.

Return *the **lexicographically smallest array** that can be obtained
by performing the operation any number of times*.

An array `a` is lexicographically smaller than an array `b` if in the
first position where `a` and `b` differ, array `a` has an element that
is less than the corresponding element in `b`.

```
nums = [1, 5, 3, 9, 8], limit = 2         ->  [1, 3, 5, 8, 9]
nums = [1, 7, 6, 18, 2, 1], limit = 3     ->  [1, 6, 7, 18, 1, 2]
nums = [1, 7, 28, 19, 10], limit = 3      ->  [1, 7, 28, 19, 10]
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`;
`1 <= limit <= 10^9`.

Two numbers can trade places, perhaps through others, exactly when a
chain of numbers each within `limit` of the next joins them, so the
numbers sorted fall into groups cut wherever two neighbours differ by
more than `limit`, and each group's places take its numbers in rising
order.

## Approaches

| file | mechanism |
|---|---|
| `swaps.kara` ★ | the `(number, place)` pairs sorted and cut into runs; each run's places sorted take its numbers in rising order. O(n log n) |
| `swaps_queue.kara` | the numbers sorted and cut into groups, each number's group kept in a `Map` and each group's numbers in a `VecDeque`; a `map` over the array pops the front of each number's group. O(n log n) |
| `swaps_union.kara` | union-find: the places sorted by number, each joined to the next when the two are within `limit`; each component's places and numbers sorted apart and paired off with `zip`. O(n log n) |
| `swaps_heap.kara` | the groups as in the ★ arm, each kept in a `PriorityQueue` (a min-heap), each place labelled with its group, and the walk left to right popping the least of its group. O(n log n) |
| `swaps_solution.kara` | a Rust solution as LeetCode's Rust users write it: `usize` indices sorted by `sort_unstable_by_key`, the groups cut by a `while`, each group's places sorted with `sort_unstable`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a hash
of the answer for 10^5 numbers, LeetCode's most, up to 10^9 with limit
10^4 and with limit 10^9; then a count of the numbers moved and a
checksum over 2000 random cases of 1 to 300 numbers up to 10, 1000 or
10^9, with limits that join few or many of them. `swaps.py` mirrors the
★ arm and its output is byte-identical.

```
[1, 3, 5, 8, 9] [1, 6, 7, 18, 1, 2] [1, 7, 28, 19, 10]
680758315 143218835
2000 random cases: 134004 numbers moved, checksum 784261112
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every array reachable from the given one by allowed
swaps, found by a search over a `Set[Vec[i64]]` of those seen, and the
least of them. It draws 1000 random cases of 1 to 6 numbers up to 5, 20
or 1000, with a limit up to a third of the range, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the answer holds the same numbers, and is no greater than the array |
| P3 | a limit as wide as the numbers: the numbers sorted |
| P4 | every number plus 7: the answer plus 7 |
| P5 | the answer answered again: unchanged |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 cases, 995 numbers moved: checksum
654473842, 30000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a gap of exactly the limit splits a run | P1 135, P3 122, P6 135 |
| M2 | ★: a run's places left unsorted | P1 345, P3 683, P6 345 |
| M3 | queue: a gap of exactly the limit opens a queue | P1 135, P3 122, P6 135 |
| M4 | queue: each place given its queue's largest | P1 460, P2 348, P3 813, P6 460 |
| M5 | union: a gap of exactly the limit never joined | P1 135, P3 122, P6 135 |
| M6 | union: a group's values left in place order | P1 345, P3 683, P6 345 |
| M7 | heap: a gap of limit + 1 still joined | P1 153, P6 153 |
| M8 | heap: each place given its group's largest | P1 460, P2 348, P3 813, P6 460 |
| M9 | solution: a run's places left unsorted | P1 345, P3 683, P6 345 |
| M10 | solution: every place keeps its own number | P1 345, P3 683, P6 345 |

## Benchmarks

The bench draws 20 arrays of 10^5 numbers, LeetCode's most, up to
10^9, all first, then answers each 3 times with limit 20000 by the ★
arm in all five languages, every number of every answer folded into
the checksum. Every implementation prints `20 arrays of 100000 numbers,
3 rounds: checksum 32581560`.

BENCHTAB

## Verification

All five arms print the same output as `swaps.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The queue arm's `map` closure pops from its number's group, `queues[g].pop_front()
?? x`, as Rust's `unwrap_or` would. The check accepted it, but the
build refused it (E0517, "cannot mutably borrow `queues`: it is reached
through a shared `ref`"): the closure's capture modes were worked out
by a walk that had no case for `??`, so the write inside it went
unseen, `queues` was lent read-only, and the borrow checker then
refused the pop. The same pop written `.unwrap_or(x)` built. That was
B-2026-12-02-235, fixed in kara `3ea6d677fa`: the walk now goes into both
operands of `??`.

The union arm's `Vec.filled(n, Vec.new())` and the heap arm's
`Vec[PriorityQueue[i64]]` indexed by label checked clean as written.

LeetCode's Rust template took 26 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]` and `Vec<usize>` became `Vec[i64]`;
`sort_unstable_by_key(|&i| ..)` and `sort_unstable()` became
`sort_by_key(|i| ..)` and `sort()`; `vec![0; n]` became `Vec.filled(n,
0)`; `&&` became `and`; the `&Vec<i64>` parameter became `ref
Vec[i64]`; `Solution::` took `.`, and the `|&x|`s lost their `&`.
