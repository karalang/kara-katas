# 1471. The k Strongest Values in an Array

Given an array of integers `arr` and an integer `k`, a value `arr[i]` is
said to be stronger than a value `arr[j]` if `|arr[i] - m| > |arr[j] -
m|` where `m` is the centre of the array, or if the two are equally far
from it and `arr[i] > arr[j]`. Return a list of the strongest `k` values
in the array, in any order.

The centre is the median of the sorted list, the value at place `((n -
1) / 2)` counting from 0, rounded down.

```
arr = [1,2,3,4,5],         k = 2   ->  [5,1]
arr = [1,1,3,5,5],         k = 2   ->  [5,5]
arr = [6,7,11,7,6,8],      k = 5   ->  [11,8,6,6,7]
arr = [6,-3,7,2,11],       k = 3   ->  [-3,11,2]
arr = [-7,22,17,3],        k = 2   ->  [22,17]
```

**Constraints:** `1 <= arr.length <= 10^5`, `-10^5 <= arr[i] <= 10^5` and `1 <= k <= arr.length`.

The arms are `fn get_strongest(arr: Vec[i32], k: i32) -> Vec[i32]`. Any order is an answer, so the harness prints each answer sorted.

## Approaches

| file | mechanism |
|---|---|
| `get_strongest.kara` ★ | sorted once and the median read off; the strongest value left is always at one end of what remains, the low end's when it is strictly farther from the median and the high end's otherwise, so the `k` strongest are taken from the two ends inward. O(n log n) |
| `get_strongest_ranked.kara` | sorted again by `sort_by` with the stronger first (`(b - m).abs().cmp((a - m).abs()).then(b.cmp(a))`), and cut to `k` by `truncate`. O(n log n) |
| `get_strongest_heap.kara` | each value's strength and the value itself, `((a - m).abs(), a)`, in a largest-first `PriorityQueue`, popped `k` times: a pair compares by its strength and then its value, as the statement ranks them. O(n log n) |
| `get_strongest_counts.kara` | the values counted over their range, the median found by walking the counts to place `(n - 1) / 2`, and the `k` strongest taken from the two ends of the range inward. O(n + range) |
| `get_strongest_solution.kara` | a Rust solution as LeetCode's Rust users write it (`arr` taken as a `mut` parameter, `sort_unstable`, then `sort_unstable_by` with the same comparison and `truncate(k as usize)`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 10 lines: LeetCode's five examples and three
more, one value, every value the same, and `k = n`; the constraints'
most, `10^5` values from `-10^5` to `10^5` with `k = 5 * 10^4` (`10^5
values: 50000 strongest, sum -4175806637`); and 3000 random arrays of 1
to 60 values from `-top` to `top`, `top` from 0 to 1000 and `k` from 1 to
`n`, each answer sorted and folded into a checksum (`3000 random arrays:
checksum 535821852`). `get_strongest.py` mirrors the ★ arm, and its
output is byte-identical. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, ranked, heap and counts arms check clean as first written. The Rust solution takes one round of 18 fixes by `karac fix`'s count: `struct Solution;` to `struct Solution {}`, the `mut arr: Vec<i32>` parameter to `arr: own Vec[i32]` with `let mut arr = arr;` at the body's start, each `Vec<i32>` to `Vec[i32]`, `sort_unstable` and `sort_unstable_by` to `sort` and `sort_by`, the `&` dropped from `cmp(&(a - m).abs())`, `truncate(k as usize)` to `truncate(k)`, since an `i32` widens to the `i64` length implicitly, and `Solution::get_strongest` to `Solution.get_strongest`; the parameter's `own` carries to the harness's `get_strongest` that calls the method. Its output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: the median read from a sorted copy, and the `k` strongest taken one at a time, each the strongest of those left by the statement's two rules, found by a scan. Each arm's answer is compared sorted. LeetCode's examples, the edges (one value, every value the same, `k = n`, every value below zero, two values each way round), the constraints' most, and 1991 random arrays, half of 1 to 8 values and half of 1 to 60, from `-top` to `top`, `top` from 0 to 1000, `k` from 1 to `n`. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally, while there are at most 1000 values |
| P2 | the answer is `k` of the values |
| P3 | the values in another order give the same answer |
| P4 | every value moved up by 7 moves the answer up by 7 |
| P5 | the `k` strongest are among the `k + 1` strongest |
| P6 | the ★ arm's answer |

DIFFSENT

The cases are written as Rust writes them: the array of LeetCode's examples, `[([1, 2, 3, 4, 5].to_vec(), 2), ..].to_vec()` into a `Vec[(Vec[i32], i32)]`, was refused as `(Vec[i64], i32)`, a list literal turned `.to_vec()` in a tuple taking the default `i64` where its slot names `i32`. That was B-2026-11-26-78, fixed at a648c7a471.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a tie between the ends taken from the low end | P1 38, P6 156 |
| M2 | ★: the upper of the two middle values taken for the median | P1 507, P6 2028 |
| M3 | ranked: a tie in strength broken toward the smaller value | P1 38, P6 39 |
| M4 | ranked: the weakest ranked first | P1 1587, P6 1588 |
| M5 | heap: each value queued by its signed distance from the median | P1 1285, P6 1286 |
| M6 | heap: a smallest-first queue | P1 1587, P6 1588 |
| M7 | counts: the median taken one place early | P1 902, P6 902 |
| M8 | counts: a tie between the ends taken from the low end | P1 38, P6 39 |
| M9 | solution: the upper of the two middle values taken for the median | P1 507, P6 507 |
| M10 | solution: the median read before any sort | P1 1138, P3 1097, P6 1139 |

## Benchmarks

The bench draws 100 arrays of `10^4` values from `-10^5` to `10^5` once; then makes 20 passes, each punching one value of every array, chosen from the checksum so far, and asking for its 5000 strongest with the ★ arm. The answer's order is free, so each is folded into the checksum by the sum of its values' squares, each value raised by `2 * 10^5` first. Every implementation sorts with its standard library's sort: C's `qsort`, Go's `sort.Slice`, and Rust's and Kāra's `sort`. Every implementation prints `20 passes over 100 arrays of 10^4 values: checksum 694324758`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.25 s against Rust's 0.36 s (0.38 s with overflow checks on), C's 1.45 s and Go's 2.31 s; Python takes 3.4 s.
