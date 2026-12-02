# 2940. Find Building Where Alice and Bob Can Meet

You are given a **0-indexed** array `heights` of positive integers,
where `heights[i]` represents the height of the `i`-th building.

If a person is in building `i`, they can move to any other building `j`
if and only if `i < j` and `heights[i] < heights[j]`.

You are also given another array `queries` where `queries[i] = [a_i,
b_i]`. On the `i`-th query, Alice is in building `a_i` while Bob is in
building `b_i`.

Return *an array* `ans` *where* `ans[i]` *is **the index of the leftmost
building** where Alice and Bob can meet on the* `i`-th *query*. *If
Alice and Bob cannot move to a common building on query* `i`, *set*
`ans[i]` *to* `-1`.

```
heights = [6, 4, 8, 5, 2, 7]
queries = [[0, 1], [0, 3], [2, 4], [3, 4], [2, 2]]          ->  [2, 5, -1, 5, 2]

heights = [5, 3, 8, 2, 6, 1, 4, 6]
queries = [[0, 7], [3, 5], [5, 2], [3, 0], [1, 6]]          ->  [7, 6, -1, 4, 6]
```

**Constraints:** `1 <= heights.length <= 5 * 10^4`; `1 <= heights[i] <=
10^9`; `1 <= queries.length <= 5 * 10^4`; `queries[i] = [a_i, b_i]`;
`0 <= a_i, b_i <= heights.length - 1`.

With `l <= r` the two meet at `r` when `l == r` or the building at `l`
is lower than the one at `r`. Otherwise the meeting is the leftmost
building right of `r` taller than `heights[l]`, which is the taller of
the two.

## Approaches

| file | mechanism |
|---|---|
| `meet.kara` ★ | offline: the queries that must look right of `r` wait at `r`, and the buildings are walked from the right with a stack of the ones nothing nearer is as tall as, tallest and farthest at the bottom; the meeting is the last stack entry still taller than needed, found by binary search. O((n + q) log n) |
| `meet_tree.kara` | online, with a segment tree of range maxima in a `struct MaxTree` with recursive methods: the leftmost building from `r + 1` on taller than needed is one descent, skipping nodes left of the start or no taller. O(n + q log n) |
| `meet_sparse.kara` | online, with a sparse table of maxima over power-of-two stretches built as a `Vec[Vec[i64]]`, read by a closure in two lookups; a binary search finds the shortest stretch right of `r` holding a taller building. O(n log n + q log n) |
| `meet_chain.kara` | along the next-taller chain built with a stack: from `r + 1`, each building the chain skips is no taller than the one it leaves, so following it to the first building taller than needed finds the leftmost. A query walks the rising buildings right of `r`: O(n) at worst, short on random heights |
| `meet_solution.kara` | a Rust solution as LeetCode's Rust users write it: the waiting queries grouped at the right end with `std::mem::swap`, then a left-to-right sweep with a `BinaryHeap` of `Reverse((needed, query))`, answering every waiting query lower than the current building, carried to Kāra by `karac fix`. **It does not check**: B-2026-12-02-210, below |
| `differential.kara` | the five arms against the statement read literally, six properties |

**`meet_solution.kara` does not check.** `karac fix` carried the
template over in 51 edits and left one error: the sweep reads `ans[qi]`
with `qi` taken from `pq.peek().cloned()`, and the queue's element type
is fixed only by the `pq.push((v, qi))` further down. The check refuses
the index (E0200, "index must be an integer or range, found '?T4'"),
while the same value in arithmetic waits for the push and checks
clean. That is kara `B-2026-12-02-210`. The arm keeps the shape the
fix gave it. Its logic was checked by a copy made only for that, with
the queue annotated as `PriorityQueue[(i32, i64)]`, which prints the
same output as the other arms; the differential fails to check for the
same reason, and its results here are from the same kind of copy.

Every arm prints the same 3 lines: LeetCode's two examples; 5 · 10^4
buildings and queries, LeetCode's most, first random heights up to 10^9
and then the same queries on falling heights, where nobody can climb;
then a count of the queries with no meeting and a checksum over 3000
random cases of 1 to 60 buildings up to 5 or 10^9 tall with 1 to 60
queries. `meet.py` mirrors the ★ arm and its output is byte-identical.

```
[2, 5, -1, 5, 2] [7, 6, -1, 4, 6]
50000 queries: 2 with no meeting, checksum 424516021; falling: 50000 with no meeting, checksum 855637968
3000 random cases: 20368 with no meeting, checksum 478725231
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each query every building tried from the left,
kept when each person is already on it or can move to it, and the first
kept is the answer, or -1. It draws 1000 random cases of 1 to 12
buildings up to 4 or 10^9 tall with 1 to 12 queries, all before any arm
answers.

| | property |
|---|---|
| P1 | every answer is the literal reading's |
| P2 | each query's two people swapped: the same answers |
| P3 | every height doubled: the same answers |
| P4 | a building taller than all put at the end: every -1 becomes it, every other answer stays |
| P5 | each answer is -1, or right of both people and either one of their own buildings or taller than both |
| P6 | each arm agrees with at least three of the other four |

With the solution's queue annotated, the differential prints `1000
cases, 1924 queries with no meeting: checksum 861343332, 30000 checks
over 5 arms: 0 failures` under every lane in Verification, and a Python
search over the same cases gives the same count and checksum. On a
failure it prints the first ten and then the count by property. As
committed, it stops at the check above.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. They ran on the differential's copy with the
solution's queue annotated, since the committed differential does not
check (B-2026-12-02-210).

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a building as tall as needed counted taller | P1 183, P4 183, P5 183, P6 183 |
| M2 | ★: a building as tall as the left one reached | P1 250, P4 250, P5 250, P6 250 |
| M3 | tree: the descent may stop left of the start | P1 519, P4 519, P5 519, P6 519 |
| M4 | tree: a node keeps only its left child's maximum | P1 361, P4 757, P6 361 |
| M5 | sparse: a stretch as tall as needed accepted | P1 49, P4 183, P5 49, P6 49 |
| M6 | sparse: a stretch's tallest read from its first half only | P1 67, P4 277, P5 31, P6 67 |
| M7 | chain: the walk starts two right of the pair | P1 325, P4 661, P6 325 |
| M8 | chain: the walk stops at a building as tall | P1 183, P4 183, P5 183, P6 183 |
| M9 | solution: a query as tall as the building answered | P1 183, P4 183, P5 183, P6 183 |
| M10 | solution: the pair put in the wrong order | P1 864, P4 864, P5 754, P6 864 |

The first M6 started the sparse table's lookup one level lower. It
survived, and it is equivalent: the level drops only when the stretch
is a power of two long, and then two lookups of half its width still
cover it exactly. It was replaced by the M6 above. Three more first
ideas were equivalent and never queued: in the ★ arm, keeping a
building as tall as the one being pushed on the stack; in the tree arm,
`left > 0` for `left >= 0`, since the descent never starts at 0; and in
the chain arm, a next-taller chain that also stops at a building as
tall, whose skipped buildings are still too low.

## Benchmarks

The bench draws 10 cases of 5 · 10^4 buildings up to 10^9 and 5 · 10^4
queries, LeetCode's most, all first, then answers each 8 times by the ★
arm in all five languages. Every implementation prints `10 cases of
50000, 8 rounds: checksum 318523896`.

BENCHTAB

## Verification

The four arms that check print the same output as `meet.py` under
`karac __mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output for
them and the bench, and the solution's and the differential's copies
with the queue annotated print their lines identically under all five.
`karac check` reports nothing on the four or the bench, and `karac fix`
has nothing left to change on any file. Checked at kara `097fbffdf`.

## Writing it

The four own arms checked clean as written: the chain arm's `return r`
inside a `map` closure returns from the closure, as in Rust, and the
sparse arm's `tallest` closure reads the table it captures by
reference. The differential first bound each arm's answers as `let
meets = got[arm];`; the check refused the move out of an index
(E_INDEX_MOVE_NON_COPY) and its fix borrowed them, `ref got[arm]`.

LeetCode's Rust template took 51 `karac fix` edits in one run, the
wrapper included: the two `use std::...` lines were deleted; `struct
Solution {}` came for the `impl`; `Vec<..>` became `Vec[..]`, `vec![-1;
q]` and `vec![vec![]; n]` became `Vec.filled`; the `usize` casts and
types became `i64`; `let (mut a, mut b)` became `let mut (a, b)`;
`std::mem::swap(&mut a, &mut b)` became `swap(mut a, mut b)`; `||`
became `or`; `BinaryHeap::new()` became `PriorityQueue.new()`, a
min-heap, so every `Reverse(..)` was unwrapped, in the `push` and in
the `while let Some(&Reverse((v, qi))) = pq.peek()` pattern, which took
`.cloned()`; `for &(v, qi) in &g[i]` became `for (v, qi) in ref g[i]`;
`Solution::` took `.` and the `|&x|`s lost their `&`. The one error the
fix could not touch is the row above.
