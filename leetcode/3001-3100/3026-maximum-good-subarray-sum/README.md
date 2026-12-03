# 3026. Maximum Good Subarray Sum

You are given an array `nums` of length `n` and a **positive** integer
`k`.

A subarray of `nums` is called **good** if the **absolute difference**
between its first and last element is **exactly** `k`, in other words,
the subarray `nums[i..j]` is good if `|nums[i] - nums[j]| == k`.

Return *the **maximum** sum of a **good** subarray of* `nums`. *If
there are no good subarrays, return* `0`.

```
nums = [1, 2, 3, 4, 5, 6],  k = 1  ->  11
nums = [-1, 3, 2, 4, 5],    k = 3  ->  11
nums = [-1, -2, -3, -4],    k = 2  ->  -6
```

**Constraints:** `2 <= nums.length <= 10^5`; `-10^9 <= nums[i] <=
10^9`; `1 <= k <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `good.kara` ★ | prefix sums, and a `Map` from each value to the least prefix sum met just before it. A subarray ending at j is good when it starts at a value nums[j] - k or nums[j] + k, and its sum is the prefix through j less the least prefix before such a start. O(n) |
| `good_right.kara` | the same search run from the right: a `Map` from each value to the greatest prefix sum through a later element of that value, so a subarray starting at i is good when it ends at a value nums[i] - k or nums[i] + k. O(n) |
| `good_sorted.kara` | no hash map: the distinct values sorted once with `sort` and `dedup`, each value found by `binary_search`, and the least prefix before each kept in a `Vec[Option[i64]]` beside them. O(n log n) |
| `good_fold.kara` | the ★'s walk as one `fold`: the state is the `Map` of least prefixes, the running prefix and the best so far, and each value's two starts filtered through the map with `filter_map` and folded into the best with `max`. O(n) |
| `good_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap<i32, i64>` kept with `entry(x).or_insert(pre)` and `*e = (*e).min(pre)`, the answer starting at `i64::MIN`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
values, LeetCode's most, a million apart up to 10^9 from 0 with k =
10^9, then random multiples of 999999 with k = 999999; then the
answers' sum and a checksum over 20000 random arrays of 1 to 30 values
within 3, 20 or 5 * 10^8 of 0, k the gap between two of them, or 1.
`good.py` mirrors the ★ arm and its output is byte-identical.

```
11 11 -6
8233000000 43933956066
20000 random arrays: sum of answers -1298589847597, checksum 929884063
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray, its first and last element compared,
and the good ones' sums added up element by element, the greatest
kept, 0 when none is good. It draws 2000 random arrays of 1 to 12
values within 3, 6 or 50 of 0, and k the gap between two of them, or 1,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `nums` reversed: the same answer |
| P3 | every value doubled and k doubled: the answer doubled |
| P4 | 10^6 appended, too far from every value to make a good pair: the same answer |
| P5 | the answer is at most the positive values' sum, and 0 when no two values are k apart |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, sum of answers 8566: checksum
974385837, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same arrays gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the first prefix before a value kept, not the least | P1 119, P2 220, P6 119 |
| M2 | ★: only the start k below looked at | P1 719, P2 1500, P6 719 |
| M3 | right: the start element left out of the sum | P1 1477, P2 1471, P6 1477 |
| M4 | right: the nearest end kept, not the greatest prefix | P1 115, P2 220, P6 115 |
| M5 | sorted: the latest prefix before a value kept, not the least | P1 180, P2 267, P6 180 |
| M6 | sorted: the partition point taken below the start | P1 1578, P6 1578 |
| M7 | fold: the latest prefix before a value kept | P1 180, P2 267, P6 180 |
| M8 | fold: the best forgotten at a value with no start | P1 712, P2 796, P4 1035, P6 712 |
| M9 | solution: the last element left out of the sum | P1 1481, P2 1471, P6 1481 |
| M10 | solution: the latest prefix before a value kept | P1 180, P2 267, P6 180 |

## Benchmarks

The bench draws 20 arrays of 10^5 values, LeetCode's most, multiples
of 50000 up to 5 * 10^8 from 0, with k the gap between two of them,
all first, then answers each 5 times by the ★ arm in all five
languages, every answer folded into the checksum. Kāra's `Map`, Rust's
`HashMap`, Go's `map` and Python's `dict` are each language's own; C
has none, so its twin carries an open-addressing table with linear
probing, sized to a power of two at least twice the array and built
afresh on each call, as the others' maps are. Every implementation
prints `20 arrays of 100000 values, 5 rounds: checksum 985470681`.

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

The ★ and the right-to-left arm checked clean as written: a `match` on
`least.get(x)` with a guard `Some(p) if *p <= before`, `map_or(true, |p|
*p < through)`, and `for start in [x - k, x + k]` over an array literal.
The fold arm took Rust's `least.get(x).copied()`; the check refused
`copied` on an `Option` (E0236) and `karac fix` made both `.cloned()`.
The sorted arm wrote Rust's `if let Ok(j) =
values.binary_search(start)`; Kāra's `binary_search` returns an
`Option`, the index of an equal element, and the check refused the `Ok`
(E0200). `karac fix` rewrote it through `partition_point`, to `let j =
values.partition_point(|y| y <= start); if j > 0 and values[j - 1] ==
start { let j = j - 1; .. }`, which names the last equal element as
Rust's `Ok` might; the arm keeps the rewrite. With no `Err` arm, `if let
Some(j) = values.binary_search(start)` says the same, as Rust's
`binary_search` may name any equal element. The differential's
`filter(|x| **x > 0)` lost its second `*` to `karac fix` (E0209), as in
2951.

The harness first let k reach 2 * 10^9, past LeetCode's 10^9 and
past `i32`, which the solution's wrapper takes k as; the random values
were brought within 5 * 10^8 of 0 so that every gap is a k LeetCode
allows.

LeetCode's Rust template took 26 `karac fix` edits in one run, the
wrapper included: `use std::collections::HashMap` gave way to `struct
Solution {}`; `HashMap<i32, i64>` and `HashMap::new()` became
`Map[i32, i64]` and `Map.new()`; `Vec<..>` became `Vec[..]`; `0i64`
lost its suffix and `i64::MIN` took `.`; `for &x in &nums` became `for
x in ref nums`; `if let Some(&p) = mp.get(&y)` became `if let Some(p)
= mp.get(y).cloned()`; each `x as i64` went, as an `i32` widens to
`i64` on its own; `Solution::` took `.`, the `&Vec<i64>` parameter
became `ref Vec[i64]` and the `|&x|` lost its `&`. `let e =
mp.entry(x).or_insert(pre); *e = (*e).min(pre);` passed as written.
