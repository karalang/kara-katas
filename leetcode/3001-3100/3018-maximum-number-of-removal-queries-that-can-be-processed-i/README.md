# 3018. Maximum Number of Removal Queries That Can Be Processed I

You are given a **0-indexed** array `nums` and a **0-indexed** array
`queries`.

You can do the following operation at the beginning **at most once**:

- Replace `nums` with a subsequence of `nums`.

We start processing queries in the given order; for each query, we do
the following:

- If the first **and** the last element of `nums` is **less than**
  `queries[i]`, the processing of queries **ends**.
- Otherwise, we choose either the first **or** the last element of
  `nums` if it is **greater than or equal to** `queries[i]`, and we
  **remove** the chosen element from `nums`.

Return *the **maximum** number of queries processed by doing the
operation optimally.*

```
nums = [1, 2, 3, 4, 5], queries = [1, 2, 3, 4, 6]  ->  4
nums = [2, 3, 2],       queries = [2, 2, 3]        ->  3
nums = [3, 4, 3],       queries = [4, 3, 2]        ->  2
```

**Constraints:** `1 <= nums.length <= 1000`; `1 <= queries.length <=
1000`; `1 <= nums[i], queries[i] <= 10^9`.

Taking a subsequence at the start is the same as letting a removal
skip a value that is too small, so all that matters is how many values
have gone from each end.

## Approaches

| file | mechanism |
|---|---|
| `queries.kara` ★ | `best[i][j]`, the most queries answered with `nums[i..=j]` still left, in a `Vec[Vec[i64]]` filled from the whole array inwards, each state from one more value on the left or on the right, that value answering the next query when it is big enough; the last value left answers one more. A closure `answers` holds the step. O(n^2) |
| `queries_memo.kara` | top-down: the same state asked of the two it can come from, recursively, memoised in a `Vec[Vec[Option[i64]]]`. O(n^2) |
| `queries_layers.kara` | layer by layer on how many values are gone, two `Vec`s of at most n + 1 indexed by how many went from the left. O(n^2) time, O(n) space |
| `queries_queue.kara` | the states walked from the whole array on a `VecDeque` in the order they are found, a `Set[(i64, i64)]` keeping each in once; every state is found only from states with one value more, so it comes off the queue holding its best. O(n^2) |
| `queries_solution.kara` | a Rust solution as LeetCode's Rust users write it: `f` as a `vec![vec![0usize; n]; n]`, filled from both sides with `if k < m && nums[..] >= queries[k] { 1 } else { 0 }`, returning early once every query is answered, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000
values and 1000 queries, LeetCode's most, every value above every
query, and the values 1 to 1000 against 1000 queries of 500; then the
answers' sum and a checksum over 2000 random cases of 1 to 40 values
and 1 to 40 queries up to 3, 10 or 1000. `queries.py` mirrors the ★
arm and its output is byte-identical.

```
4 3 2
1000 501
2000 random cases: 18620 queries, checksum 636983631
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subsequence of `nums` taken at the start, by
bitmask, then the queries in order, each one ending the processing when
both ends are below it and otherwise trying the first and the last
element that are big enough, every way, and the most queries processed
kept. It draws 2000 random cases of 1 to 6 values and 1 to 6 queries
up to 2, 4 or 9, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `nums` reversed: the same answer |
| P3 | every value and query doubled: the same answer |
| P4 | a value above every query put at the front: at least as many, and at least 1 |
| P5 | 0 <= the answer <= min(n, m) |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, queries 3591: checksum 112600199,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M5 is killed by a crash under both: with all
but one value gone from the right, the right end's index comes to -1,
and the read is refused.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last value left never answering | P1 646, P6 646 |
| M2 | ★: a value equal to the query not enough | P1 1001, P6 1001 |
| M3 | memo: a state never reached from the right | P1 203, P2 277, P6 203 |
| M4 | memo: the next query asked of the value removed before | P1 265, P2 291, P6 265 |
| M5 | layers: the right end read one place in | killed under both: runtime error: index out of bounds |
| M6 | layers: the last layer never looked at | P1 646, P6 646 |
| M7 | queue: a state queued again overwriting its best | P1 50, P2 71, P6 50 |
| M8 | queue: the single value left never answering | P1 646, P6 646 |
| M9 | solution: the left side skipped | P1 291, P2 392, P6 291 |
| M10 | solution: the early return when one query is left | P1 174, P6 174 |

## Benchmarks

The bench draws 20 cases of 1000 values and 1000 queries, LeetCode's
most, each up to 1000, all first, then answers each 5 times by the ★
arm in all five languages, every answer folded into the checksum.
Every implementation prints `20 cases of 1000 values and 1000 queries,
5 rounds: checksum 478429822`.

BENCHTAB

## Verification

All five arms print the same output as `queries.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: a closure `answers`
capturing `m` and `queries` with an `if` as its body, `if let
Some(known) = memo[i][j]` on a `Vec[Vec[Option[i64]]]`, a `let mut
layer = [0]` replaced by a `Vec.filled(r + 2, 0)` each layer, and `for
(ni, nj, value) in [(i + 1, j, nums[i]), (i, j - 1, nums[j])]` over a
list of tuples. The differential's literal reading wrote `mask >> i & 1
== 1`, as Rust reads it, and Kāra read it the same way.

LeetCode's Rust template took 25 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![vec![0usize; n]; n]` became `Vec.filled(n,
Vec.filled(n, 0))`; `&&` became `and`; the `&Vec<i64>` parameters
became `ref Vec[i64]`, the `|&x|`s lost their `&`, `Solution::` took
`.`, and the final `as i64` went. `return m as i32` from inside the
loops passed as written.
