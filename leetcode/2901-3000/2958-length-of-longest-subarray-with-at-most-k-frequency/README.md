# 2958. Length of Longest Subarray With at Most K Frequency

You are given an integer array `nums` and an integer `k`.

The **frequency** of an element `x` is the number of times it occurs
in an array.

An array is called **good** if the frequency of each element in this
array is **less than or equal** to `k`.

Return *the length of the **longest good** subarray of* `nums`*.*

A **subarray** is a contiguous non-empty sequence of elements within
an array.

```
nums = [1, 2, 3, 1, 2, 3, 1, 2], k = 2  ->  6
nums = [1, 2, 1, 2, 1, 2, 1, 2], k = 1  ->  2
nums = [5, 5, 5, 5, 5, 5, 5], k = 4     ->  4
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`;
`1 <= k <= nums.length`.

## Approaches

| file | mechanism |
|---|---|
| `good.kara` ★ | a sliding window with a `Map` of counts: each number added on the right, and while it is now more than k times in the window the left end moves in. O(n) |
| `good_ids.kara` | the numbers replaced by their rank among the distinct values, from a sorted, `dedup`ed copy and `binary_search`, so the window's counts are a plain `Vec`. O(n log n) |
| `good_search.kara` | binary search on the length: a length fits when some window of exactly that length holds no number more than k times, tested by sliding it with a tally of numbers over k, and every shorter length fits too. O(n log n) |
| `good_places.kara` | each number's places in a growing `Map[i64, Vec[i64]]`: a window ending at j may not reach back past the place k occurrences before j's own, so the left end is the largest such bound so far. O(n) |
| `good_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap<i32, i32>` of counts, `*cnt.entry(x).or_insert(0) += 1`, and the left end chasing with `*cnt.get_mut(&..).unwrap() -= 1`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
numbers, LeetCode's most, up to 1000 with k = 3, and up to 10^9 with
k = 1; then a total and a checksum over 20000 random cases of 1 to 60
numbers up to 3, 10 or 10^9 with k from 1 to the length. `good.py`
mirrors the ★ arm and its output is byte-identical.

```
6 2 4
839 61859
20000 random cases: 560184 long, checksum 340875615
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray taken in turn, each of its numbers
counted across it, and the longest with no count over k kept. It draws
2000 random cases of 1 to 12 numbers up to 2, 4 or 10^9 with k from 1
to the length, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same length |
| P3 | every number relabelled (x * 7 + 3): the same length |
| P4 | k one larger: no shorter; k the whole length: the whole length |
| P5 | at least min(k, n), at most n |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 11511 long: checksum 819413984,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same cases gives the same total and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M3 replaces an equivalent first try, the
deduplication dropped: in a sorted list with repeats, `binary_search`
lands on the same copy of a value every time it is asked, so equal
numbers still shared a rank and the window counted them together.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a number allowed k + 1 times | P1 440, P6 440 |
| M2 | ★: each window measured one short | P1 2000, P4 2000, P5 614, P6 2000 |
| M3 | ids: the values ranked unsorted | P1 549, P2 455, P6 549 |
| M4 | ids: the right end's count dropped as the left moves | P1 59, P6 59 |
| M5 | search: a number at k already counted as over | P1 606, P2 273, P4 156, P5 76, P6 606 |
| M6 | search: a failed length rules out one more | P1 125, P5 5, P6 125 |
| M7 | places: the left end set on the old place, not past it | P1 368, P2 138, P6 368 |
| M8 | places: a number allowed k + 1 times | P1 406, P2 139, P6 406 |
| M9 | solution: each window measured one short | P1 2000, P4 2000, P5 614, P6 2000 |
| M10 | solution: a number at k already too many | P1 966, P4 269, P5 556, P6 966 |

## Benchmarks

The bench draws 60 arrays of 10^5 numbers up to 1000 with k from 1 to
5, all first, then answers each 3 times by the ★ arm in all five
languages, each answer folded into the checksum. Rust takes a
`HashMap`, Go a `map` and Python a `dict`; C, with no map in its
library, counts in a 1001-slot table, which the workload's numbers
allow, so its row is a lower bound rather than the same work. Every
implementation prints `60 arrays of 100000 numbers, 3 rounds: checksum
644668866`.

BENCHTAB

## Verification

All five arms print the same output as `good.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as
written, the places arm keeping the `mut ref` that `entry(..)
.or_insert(Vec.new())` gives and pushing through it.

LeetCode's Rust template took 22 `karac fix` edits in one run, the
wrapper included: the `use std::collections::HashMap;` line went, and
`HashMap<i32, i32>` with `HashMap::new()` became `Map[i32, i32]` with
`Map.new()`; `struct Solution {}` came for the `impl`; `Vec<i32>`
became `Vec[i32]`; `let (mut ans, mut j)` became `let mut (ans, j)`;
`cnt[&nums[i]]` and `get_mut(&nums[j])` lost their `&`; the
`&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::` took `.`,
`|&x|` lost its `&`, and the wrapper's widening `as i64` went. The
`*cnt.entry(..).or_insert(0) += 1`, `*cnt.get_mut(..).unwrap() -= 1`
and `ans as i32` passed as written.
