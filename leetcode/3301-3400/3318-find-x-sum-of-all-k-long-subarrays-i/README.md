# 3318. Find X-Sum of All K-Long Subarrays I

You are given an array `nums` of `n` integers and two integers `k` and
`x`. The x-sum of an array is found by counting the occurrences of each
element, keeping only the occurrences of the `x` most frequent elements
(when two occur equally often, the larger counts as more frequent), and
summing what is kept; an array with fewer than `x` distinct elements
keeps everything. Return the x-sum of every subarray `nums[i..i + k -
1]`.

```
nums = [1,1,2,2,3,4,2,3], k = 6, x = 2  ->  [6,10,12]
nums = [3,8,7,8,7,5],     k = 2, x = 2  ->  [11,15,15,15,12]
```

**Constraints:** `1 <= n <= 50`, `1 <= nums[i] <= 50`, `1 <= x <= k <=
n`.

## Approaches

| file | mechanism |
|---|---|
| `xsum.kara` ★ | each window on its own: a count for each value from 1 to 50, the values that occur as `(count, value)` pairs sorted and reversed, and the first `x` summed as count times value. O(n k + n V log V), V = 50 |
| `xsum_slide.kara` | one window sliding, the counts kept as a value comes in and one goes out; the `x` most frequent picked one at a time, each the best pair not yet taken, with no sort. O(n x V) |
| `xsum_sets.kara` | two `SortedSet`s of `(count, value)` pairs, as the harder version needs: `top` the best `x` with their sum kept, `rest` the others; a pair taken out before its count changes and put back after, and the two rebalanced. O(n log V) |
| `xsum_map.kara` | each window, a slice of `nums`, counted in a `Map`, its entries collected and sorted with a comparator, `b.1.cmp(a.1).then(b.0.cmp(a.0))`, inside one `map` closure over the window starts. O(n k log k) |
| `xsum_solution.kara` | a Rust solution as LeetCode's Rust users write it: `*cnt.entry(v).or_insert(0) += 1` in a `HashMap`, `cnt.into_iter().collect()`, the same comparator, and `take(x as usize)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 5 lines: LeetCode's two examples and two more
(`x` equal to `k`, so every window sums whole, and every value once, so
ties go to the larger values), one per line; then 50 numbers, the
constraints' most, all 50 with `k = 50`, values from 1 to 50 with `k =
25` and `x = 5`, and values from 1 to 3 with `k = 10` and `x = 2`, each
folded to a count of windows and a sum; then 2000 random arrays of 1 to
50 numbers, each from 1 to a top drawn from 1 to 50, with `k` from 1 to
`n` and `x` from 1 to `k`, folded into a sum and a checksum. `xsum.py`
mirrors the ★ arm, and its output is byte-identical.

```
[6, 10, 12]
[11, 15, 15, 15, 12]
[10, 7]
[7, 9, 11]
1 windows, sum 2500; 26 windows, sum 4561; 41 windows, sum 673
2000 random arrays: sum 3235516, checksum 906009789
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each window, the most frequent value picked `x`
times over by counting its occurrences, a tie going to the larger
value, and the window's elements added up when their value was picked.
It draws 2000 random arrays of 1 to 30 numbers, each from 1 to a top
drawn from 1 to 8, with `k` from 1 to `n` and `x` from 1 to `k`, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `n - k + 1` sums, each at most its window's total, and the total when the window holds no more than `x` distinct values |
| P3 | `x = k`: every window's total |
| P4 | the numbers reversed: the sums reversed |
| P5 | `x` one larger, while below `k`: no sum smaller |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 298159: checksum 853944003, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, the values kept from a `Counter` sorted by
count and value and each window's elements summed when kept, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the pairs left in rising order, so the x least frequent kept | P1 620, P6 620 |
| M2 | ★: one value fewer than x kept | P1 1253, P2 857, P3 679, P6 1253 |
| M3 | slide: the value leaving the window never taken off | P1 1666, P2 1535, P3 1698, P4 1699, P6 1666 |
| M4 | slide: a tie of counts going to the smaller value | P1 548, P6 548 |
| M5 | sets: a pair taken out of top left in the sum | P1 1863, P2 1830, P3 1875, P4 1735, P6 1863 |
| M6 | sets: top let grow to x + 1 pairs | P1 541, P4 502, P6 541 |
| M7 | map: each occurrence counted twice | P1 2000, P2 1948, P3 2000, P6 2000 |
| M8 | map: a tie of counts going to the smaller value | P1 548, P6 548 |
| M9 | solution: sorted by value before count | P1 355, P6 355 |
| M10 | solution: each kept value added once, not count times | P1 1620, P2 1277, P3 1620, P6 1620 |

## Benchmarks

The bench runs the ★ arm on 50000 arrays of 50 numbers, the
constraints' most, each from 1 to a top drawn from 1 to 50, with `k`
from 1 to 50 and `x` from 1 to `k`, all drawn before any is answered,
in all five languages. Every implementation prints `50000 arrays of 50
numbers: sum 233217467, checksum 212105116`. The C version sorts the
pairs with `qsort`, the Go version with `sort.Slice`.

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

Three arms of my own checked clean as written: a `Vec[(i64, i64)]`
collected from `(1..51).filter(..).map(|v| (count[v], v))`, sorted and
reversed, `.take(x).map(|(c, v)| c * v).sum()` pushed as an `i64`, a
`continue` before a window fills, `nums[start..start + k].iter()` in a
block closure, a `Map[i64, i64]` walked into a `Vec` of pairs, and
`sort_by` with `.then(..)`.

The sets arm took fixes from `karac fix`. It was written with
`SortedSet`'s `first()` and `last()`, Rust's `BTreeSet` names, which
were refused E0236, "no method 'first' on type 'SortedSet': Kāra's is
`min()`", and the fix wrote `min()` and `max()` at all four places. A
struct holding two `SortedSet[(i64, i64)]`s passed as `mut ref`,
`w.top.remove(pair)` read as a `bool`, `*w.top.min().unwrap()` copied
out, and an `if let` on a tuple of two `Option`s passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 32 fixes; a second run found nothing left. `use
std::collections::HashMap;` gave way to `struct Solution {}`;
`Vec<i32>` and `Vec<(i32, i32)>` became `Vec[i32]` and `Vec[(i32,
i32)]`; `let k = k as usize;` became `as i64`; `Vec::new()` and
`HashMap::new()` became `Vec.new()` and `Map.new()`, with
`HashMap<i32, i32>` as `Map[i32, i32]`; `for &v in &nums[i..i + k]`
became `for v in nums[i..i + k]`; `cmp(&a.1)` and `cmp(&a.0)` lost
their `&`; `take(x as usize)` lost its cast; `|&(val, c)|` lost its
`&`; and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&v|` and
`|&s|` lost their `&` and `Solution::` became `Solution.`. `0..=nums.len()
- k`, `*cnt.entry(v).or_insert(0) += 1` and `cnt.into_iter().collect()`
passed as written.
