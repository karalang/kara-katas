# 3321. Find X-Sum of All K-Long Subarrays II

You are given an array `nums` of `n` integers and two integers `k` and
`x`. The x-sum of an array keeps only the occurrences of its `x` most
frequent values, the larger value winning a tie in frequency, and adds
them up; an array with fewer than `x` distinct values sums whole.
Return the x-sum of every subarray of length `k`. This is 3318 with
`n` up to 10^5 and values up to 10^9, so the sums need 64 bits.

```
nums = [1,1,2,2,3,4,2,3], k = 6, x = 2  ->  [6,10,12]
nums = [3,8,7,8,7,5],     k = 2, x = 2  ->  [11,15,15,15,12]
```

**Constraints:** `1 <= n <= 10^5`, `1 <= nums[i] <= 10^9`,
`1 <= x <= k <= n`.

## Approaches

| file | mechanism |
|---|---|
| `xsum.kara` ★ | two `SortedSet`s of `(count, value)` pairs: `top` the best `x` with their sum kept, `rest` the others; a pair taken out before its count changes and put back after, and the two rebalanced. The counts in a `Map`. O(n log n) |
| `xsum_rev.kara` | one `SortedSet` of every pair in the window; each window's best `x` read with `.iter().rev().take(x)` and summed through a `map` over the destructured pairs. O(n x log n) |
| `xsum_sorted.kara` | the pairs in a plain `Vec` kept sorted: found with `binary_search`, taken out with `remove`, put back where `partition_point` says; the last `x` summed through a slice `pairs[from..]`. O(n (d + x)), d the distinct values in a window |
| `xsum_buckets.kara` | the values bucketed by count, a `SortedMap[i64, SortedSet[i64]]` changed in place through `get_mut`; each window walks the buckets from the highest count down, each from its largest value, until `x` are taken. O(n x log n) |
| `xsum_solution.kara` | a Rust solution as LeetCode's Rust users write it: two `BTreeSet<(i32, i32)>` and a `HashMap`, `add` and `remove` helpers on `Self` taking `&mut` sets and sum, `next_back()` for the best of the rest; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and three
more (`x` equal to `k`, every value once so ties go to the larger, and
values of 10^9 so a sum passes 32 bits), one per line; then arrays of
100000 numbers, the constraints' most, all 10^9 with `k = n` and `x =
1`, values up to 10^9 with `k = 1000` and `x = 10`, and values up to 50
with `k = 50000` and `x = 25`, each folded to a count of windows, a sum
and a checksum; then 2000 random arrays of 1 to 60 numbers, each from 1
to a top of 1 to 8, 1 to 60, or 10^9, with `k` from 1 to `n` and `x`
from 1 to `k`, folded into a sum and a checksum. `xsum.py` mirrors the
★ arm, its two sets kept as sorted lists with `bisect`, and its output
is byte-identical.

```
[6, 10, 12]
[11, 15, 15, 15, 12]
[10, 7]
[7, 9, 11]
[2000000000, 2000000000]
1 windows, sum 100000000000000, checksum 999300007; 99001 windows, sum 984358384198645, checksum 669469470; 50001 windows, sum 33751983506, checksum 17130537
2000 random arrays: sum 48150568063644, checksum 352864414
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each window, the most frequent value not yet
picked, the larger on a tie, picked `x` times or until none is left,
and the window's elements added up when their value was picked. It
draws 2000 random arrays of 1 to 30 numbers, each from 1 to a top of 1
to 8, 1 to 30, or 10^9, with `k` from 1 to `n` and `x` from 1 to `k`,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `n - k + 1` sums, each no more than its window's sum, and equal to it when the window has no more than `x` distinct values |
| P3 | `x = k`: every window's whole sum |
| P4 | the numbers reversed: the sums reversed |
| P5 | every number doubled: every sum doubled |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 14248612519561: checksum 785372703, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, each window's `Counter` sorted by
count and value, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. Three edits to the ★ arm tried first changed no
answer and were replaced. One kept a value that leaves the window with a
count of 0 in `rest`, where it is worth nothing and is never preferred
to a real pair. The other two were a pair: skipping the swap in `settle`
of the best of `rest` with the worst of `top`, and making `put_in` push
the best pair out of `top` rather than the worst. Each is a backstop for
the other: while `put_in` pushes out the worst, `top` is always the best
and the swap never fires, and on all 2000 arrays the swap put back what
a wrong `put_in` misplaced.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a pair taken out of top taking off its value, not count times value | P1 1111, P2 1029, P3 1118, P4 1082, P6 1111 |
| M2 | ★: a value leaving the window, still in it, not put back | P1 973, P2 700, P3 1045, P4 1023, P6 973 |
| M3 | rev: one pair fewer than x summed | P1 1622, P2 737, P3 1220, P6 1622 |
| M4 | rev: a value's old pair left in when its count goes up | P1 816, P2 721, P3 1054, P6 816 |
| M5 | sorted: one pair more than x summed | P1 1059, P6 1059 |
| M6 | sorted: each picked value added once, not count times | P1 1054, P2 712, P3 1054, P6 1054 |
| M7 | buckets: each bucket walked from its smallest value | P1 1005, P6 1005 |
| M8 | buckets: a value leaving the window kept in its bucket | P1 1633, P2 1302, P3 1732, P4 1710, P6 1633 |
| M9 | solution: a new pair put in l when it is worse than l's worst | P1 1005, P4 1040, P6 1005 |
| M10 | solution: l refilled with the worst of r | P1 716, P4 794, P6 716 |

## Benchmarks

The bench runs the ★ arm on 12 arrays of 100000 numbers, the
constraints' most, each from 1 to a top of 10^9, 10^4 or 100 in turn,
with `k` from 1 to 100000 and `x` from 1 to the smaller of `k` and
1000, all drawn before any is answered, in all five languages. Every
implementation prints `12 arrays of 100000 numbers: sum
96121671719797920, checksum 22032136`. Rust uses `BTreeSet` and
`HashMap`. C and Go have no ordered set, so each writes out a treap
keyed by the pair packed into one integer, as kata 1912's benches do;
Go counts in a `map`, and C in an open-addressed table written out,
where a value whose count falls to 0 keeps its slot at 0. Python keeps
each set as a sorted list with `bisect`.

BENCHTAB

## Verification

All five arms print the same output as `xsum.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The sorted arm checked clean as written: `binary_search` and
`partition_point` on a `Vec` of tuples, `insert` and `remove` by index,
`max(0, pairs.len() - x)` and a slice `pairs[from..]`. The other three
each took one machine fix. In the ★ arm, `let c =
count.get(v).unwrap_or(0);` binds a reference into the map, since the
literal 0 is promoted to a static `ref i64` (core-semantics.md), and
`c` was still used after `count[v] = c + 1`, so E0516 refused the
write; `karac fix` made it `*count.get(v).unwrap_or(0)`. In the rev and
buckets arms, `count.get(v).copied()` drew E0236, and `karac fix` made
it `.cloned()`. The buckets arm's `match buckets.get_mut(from)` whose
arm changes the inner set and yields whether it emptied, and its walk
`for (c, values) in buckets.iter().rev()`, passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 78 fixes; a second run found nothing left. The `use` gave way
to `struct Solution {}`; `HashMap` and `BTreeSet` became `Map` and
`SortedSet`; `k as usize` and `x as usize` became `as i64`, and the
helpers' `x: usize` became `i64`; `&mut BTreeSet<(i32, i32)>` and
`&mut i64` became `mut ref`, and `&mut l` at the calls `mut l`;
`Self::` became `Solution.`; `get(&v).unwrap_or(&0)`, `cnt[&u]` and
`remove(&p)` lost their `&`; `if let Some(&top) =
r.iter().next_back()` became `if let Some(top) =
r.iter().next_back().cloned()`; `&&`, `||` and `!` became `and`, `or`
and `not`; and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&v|`
lost its `&` and `Solution::` became `Solution.`. `*s += ..` through a
`mut ref i64` and `p > *l.iter().next().unwrap()` passed as written. My
first version of it refilled `l` from `r` only at the end of each step,
so a pair whose count fell was compared against an `l` one short; the
harness caught that on LeetCode's first example, and `remove` now
refills `l` at once.
