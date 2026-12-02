# 3013. Divide an Array Into Subarrays With Minimum Cost II

You are given a **0-indexed** array of integers `nums` of length `n`,
and two **positive** integers `k` and `dist`.

The **cost** of an array is the value of its **first** element. For
example, the cost of `[1, 2, 3]` is `1` while the cost of `[3, 4, 1]`
is `3`.

You need to divide `nums` into `k` **disjoint contiguous** subarrays,
such that the difference between the starting index of the **second**
subarray and the starting index of the `k`th subarray should be **less
than or equal to** `dist`. In other words, if you divide `nums` into
the subarrays `nums[0..(i1 - 1)], nums[i1..(i2 - 1)], ...,
nums[ik-1..(n - 1)]`, then `ik-1 - i1 <= dist`.

Return *the **minimum** possible sum of the cost of these subarrays*.

```
nums = [1, 3, 2, 6, 4, 2],  k = 3, dist = 3  ->  5
nums = [10, 1, 2, 2, 2, 1], k = 4, dist = 3  ->  15
nums = [10, 8, 18, 9],      k = 3, dist = 1  ->  36
```

**Constraints:** `3 <= n <= 10^5`; `1 <= nums[i] <= 10^9`; `3 <= k <=
n`; `k - 2 <= dist <= n - 2`.

## Approaches

| file | mechanism |
|---|---|
| `window.kara` ★ | the first piece starts at 0, and the other k - 1 starts are any k - 1 places after it lying within dist of each other, so the cost is nums[0] plus the least sum of k - 1 values in a window of dist + 1 places from index 1 on. Every place after the first gets its own rank by (value, place), and two Fenwick trees over the ranks count the window's values and sum them; as the window slides right, the sum of its k - 1 smallest is read by descending the tree a power of two at a time. O(n log n) |
| `window_multiset.kara` | the window's values split between two multisets, `SortedMap`s from value to count: the k - 1 smallest, whose sum is kept, and the rest. A value coming in joins the small side, which hands its largest over when too full; a value going out of the small side is replaced by the rest's smallest. O(n log n) |
| `window_sorted.kara` | the window kept as one sorted `Vec`, each value put in and taken out at its `partition_point`, and the sum of its first k - 1 kept as values cross that line. O(n * dist) for the shifting, which is a memory move |
| `window_tree.kara` | a segment tree over the (value, place) ranks, each node holding how many of its ranks are in the window and their sum, updated bottom up; the k - 1 smallest are found from the root, going left while the left child holds enough and otherwise taking all of it and going right. O(n log n) |
| `window_solution.kara` | a Rust solution as LeetCode's Rust users write it: two `BTreeSet<(i64, usize)>`s, `left` holding the k - 1 smallest of the window and `right` the rest, rebalanced after every step by `pop_last` and `pop_first`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The two-multiset arm was the ★ when first written. C, Go and Python
have no sorted map in their standard libraries, so the five-language
bench would have compared a B-tree against hand-built stand-ins; the
Fenwick arm ports to each of them as written, and became the ★.

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
random values up to 10^9, LeetCode's most, with k 5 * 10^4 and dist
8 * 10^4, k 3 and dist 1, and k the whole length; then the costs' sum,
each taken mod 10^9 + 7, and a checksum over 2000 random arrays of 3 to
60 values up to 3, 10 or 10^9, with k from 3 to n and dist from k - 2
to n - 2. `window.py` mirrors the ★ arm and its output is
byte-identical.

```
5 15 36
13733501851410 591205748 47109509160587
2000 random arrays: cost 335683703327, checksum 674623473
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to start k contiguous pieces, the first at 0
and the others at rising places, enumerated by recursion, kept when the
second and the kth start lie within dist, the cost the sum of the
values at the starts, and the least. It draws 2000 random arrays of 3
to 9 values up to 3, 10 or 100, with k from 3 to n and dist from k - 2
to n - 2, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the values after the first reversed: the same cost |
| P3 | every value plus 2: the cost plus 2k |
| P4 | dist n - 2, its largest: the first value and the k - 1 smallest after it |
| P5 | between that and the first value with the next k - 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, cost 150096: checksum 432784288,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same arrays gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M3 and M10 are killed by a crash under both
backends: M3 removes a key that is not in the map, M10 unwraps an empty
one.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a block that fills the count exactly not taken | P1 2000, P3 2000, P4 2000, P5 1998, P6 2000 |
| M2 | ★: place 1 never leaving the window | P1 234, P2 142, P6 234 |
| M3 | multiset: a leaving value equal to the small side's largest looked for in the rest | killed under both: runtime error: key not found |
| M4 | multiset: the window one place wider | P1 243, P6 243 |
| M5 | sorted: the value pushed out of the sum taken one place early | P1 777, P2 807, P4 899, P6 777 |
| M6 | sorted: the value let into the sum taken one place early | P1 360, P2 431, P5 250, P6 360 |
| M7 | tree: a left child holding exactly enough passed over | P1 719, P2 700, P3 218, P4 1034, P6 719 |
| M8 | tree: the last leaf reached never added | P1 2000, P3 2000, P4 2000, P5 1998, P6 2000 |
| M9 | solution: a value coming in below the left set's largest sent right | P1 80, P2 152, P6 80 |
| M10 | solution: the first window one place short | killed under both: runtime error: called unwrap() on None |

## Benchmarks

The bench draws 10 arrays of 10^5 values up to 10^9, LeetCode's most,
each with a random k and dist in their ranges, all first, then answers
each twice by the ★ arm in all five languages, every cost folded into
the checksum. Every implementation prints `10 arrays of 100000 values,
2 rounds: checksum 10543159`.

BENCHTAB

## Verification

All five arms print the same output as `window.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Two of my arms carried the same Rust habit: the Fenwick arm's `let
(mut at, mut left, mut sum) = (0, need, 0)` and the multiset arm's `let
(mut held, mut sum) = (0, 0)`. The check refused `mut` inside the
pattern (E0001), and `karac fix` wrote `let mut (..)` both times. The
rest checked clean as written: `sort_by_key(|i| (nums[i], i))` on a
tuple key, `p += p & -p`, `*m.entry(x).or_insert(0) += 1` and `m[x] =
left` on a `SortedMap`, `small.last().unwrap()` and `rest.first()`
taken apart as pairs, `w.insert(p, x)` and `w.remove(q)` at a
`partition_point`, `sort_by(|a, b| nums[a].cmp(nums[b]).then(a.cmp(b)))`,
and `for (place, step) in [(r, 1), (gone, -1)]`.

LeetCode's Rust template took 31 `karac fix` edits in one run, the
wrapper included: `use std::collections::BTreeSet` went and
`BTreeSet<(i64, usize)>` with `BTreeSet::new()` became
`SortedSet[(i64, i64)]` with `SortedSet.new()`, `k as usize - 1` and
`dist as usize` becoming `as i64`; `struct Solution {}` came for the
`impl`; `Vec<..>` became `Vec[..]`; `left.remove(&out)` lost its `&`;
`if let Some(&last) = left.iter().next_back()` became `if let
Some(last) = left.iter().next_back().cloned()`; the widenings `nums[i]
as i64` in a sum and the final `ans + nums[0] as i64` went; the
`&Vec<i64>` parameter became `ref Vec[i64]`, the `|&x|` lost its `&`,
and `Solution::` took `.`. `for i in 1..=dist + 1`, `pop_last()`,
`pop_first()` and a tuple compared with `inn < last` passed as written.
