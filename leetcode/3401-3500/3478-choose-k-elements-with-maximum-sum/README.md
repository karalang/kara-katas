# 3478. Choose K Elements With Maximum Sum

Given two integer arrays `nums1` and `nums2`, both of
length `n`, and an integer `k`, return an array
`answer` of length `n` where `answer[i]` is the sum
of the at most `k` largest `nums2[j]` over all `j`
with `nums1[j] < nums1[i]` (the empty sum is `0`).

```
nums1 = [4,2,1,5,3], nums2 = [10,20,30,40,50], k = 2
    ->  [80,30,0,80,50]
nums1 = [2,2,2,2],   nums2 = [3,1,2,3],       k = 1
    ->  [0,0,0,0]
```

**Constraints:** `1 <= n <= 10^5`;
`1 <= nums1[i], nums2[i] <= 10^6`; `1 <= k <= n`.
Each arm is `fn find_max_sum(nums1: Vec[i64], nums2:
Vec[i64], k: i64) -> Vec[i64]` (the solution arm as
`Solution.find_max_sum`; the brute arm as
`find_max_sum_brute`), keeping LeetCode's own method
name (`findMaxSum`) for the question. Answers are
`i64`: at most `k <= 10^5` values of at most `10^6`
sum to at most `10^11`, past `i32`.

## Approaches

| file | mechanism |
|---|---|
| `choose_k_elements_with_maximum_sum.kara` ★ | sort the `(nums1, nums2, index)` triples by `nums1` (`pairs.sort()`) and sweep in that order, holding the swept `nums2` values in a min-first `PriorityQueue` capped at `k`: push each value and add it to a running sum, and when the heap grows past `k` pop and subtract its smallest, so the heap always holds the `k` largest swept `nums2` and the running sum is the next group's answer; elements sharing a `nums1` value are answered as a group *before* any of them is pushed, so equal `nums1` never see each other -- the strict `nums1[j] < nums1[i]`; O(n log n) |
| `choose_k_elements_with_maximum_sum_solution.kara` | the Solution template's arm, the same sweep with the top-`k` kept in a plain ascending `Vec` instead of a heap: each swept value is inserted at its sorted position (`top.insert(pos, v)` with `pos` counted by a `filter(...).count()`), and when the list grows past `k` its first element, the smallest kept value, is removed and subtracted from the running sum; equal-`nums1` groups are likewise answered before insertion; insertion and removal shift the list, so O(n·k) worst case |
| `choose_k_elements_with_maximum_sum_brute.kara` | no sweep and no shared state between positions: for each `i`, collect the `nums2[j]` over every `j` with `nums1[j] < nums1[i]` by a full scan, sort the collected values, and sum the `k` largest as `cand.iter().rev().take(k).sum()`; O(n² log n) |
| `differential.kara` | the three arms against a literal repeated-max-extraction oracle, thirteen more properties |

Idiomatic probing notes. Everything probed worked as
written, with no diagnostics to report: the star
arm's min-first `PriorityQueue.new()` (it pops the
smallest, unlike `PriorityQueue.max_first()`), with
`heap.push`, `heap.len()` and `heap.pop().unwrap_or(0)`,
the lexicographic `pairs.sort()` over
`(i64, i64, i64)` triples, and `Vec.filled(n, 0)` for
the answer; the solution arm's
`pairs.sort_by(|a, b| a.0.cmp(b.0))`, the insertion
position counted by `top.iter().filter(|x| *x < v)
.count()`, `top.insert(pos, v)` and `top.remove(0)`;
the brute arm's `cand.iter().rev().take(k).sum()`;
the harness's flattening of the shown answer vectors
with `results.iter().flat_map(|v| v.iter()).collect()`
joined with `" "`, and `.iter().sum()` for the big
line; and the differential's whole-vector equality
(`a0 == want`), `want.iter().all(...)`,
`nums1.iter().min()`/`max()`, `k.min(...)`, the
`rev().collect()` permutation and the shift/scale
`map` collects. No feature gap found; nothing here
needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `[1]/[100]` at `k = 1`, `[2,1]/[10,20]`
and `[1,2]/[10,20]` at `k = 1` (an element never
counts itself), `[1,1,2]/[10,20,30]` at `k = 2` and
`k = 1` (the equal-`nums1` pair answers `0` and the
`2` sees both, capped at the largest for `k = 1`),
`[3,1,2]/[30,10,20]` at `k = 2`,
`[1,2,3,4]/[5,6,7,8]` at `k = 4` (`k = n`, so every
eligible value is taken), `[1,2,3]/[100,1,1]` at
`k = 1`, the descending `[5,4,3,2,1]/[50,40,30,20,10]`
at `k = 2`, `[1,2,2,3]/[9,8,7,6]` at `k = 2` (the
equal pair shares one answer), `[1,2]` with both
`nums2` at the `10^6` constraint maximum,
`[2,2,1]/[5,6,7]` at `k = 2`, and
`[1,3,2]/[4,5,6]` at `k = 3`, each answer vector
flattened in order and space-joined (`80 30 0 80 50
0 0 0 0 0 20 0 0 10 0 0 30 0 0 20 30 0 10 0 5 11 18
0 100 100 70 50 30 10 0 0 9 9 17 0 1000000 7 7 0 0
10 4`); a big case, `n = 2000` with `nums1[i] = (i *
2654435761) % 1000000 + 1` and `nums2[i] = (i *
2246822519) % 1000000 + 1` at `k = 100`, printing
the sum of the whole answer vector (`big case:
178773979640` -- `n` is held at 2000, not the `10^5`
constraint maximum, so the brute arm's O(n² log n)
stays runnable in the same harness); and 2000 random
cases from the LCG (`n` in `1..30`, `k` in `1..n`,
then per element `nums1` in `1..8`, a narrow range
so equal-`nums1` groups are common, and `nums2` in
`1..1000`, drawn in that order, within the
constraints) (`2000 random cases: checksum
842147020`). The checksum folds in every answer
element in order, each as `check = (check * 131 +
ans + 1) % 1000000007`.
`choose_k_elements_with_maximum_sum.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: for each `i`, gather the
eligible `nums2[j]` (`nums1[j] < nums1[i]`) into a
list, then repeatedly extract the largest remaining
value (`Vec.remove` at the argmax), at most `k`
times, and sum the extractions -- no sort, no heap,
no sweep. 1500 random cases from the LCG (`n` in
`1..12`, `k` in `1..n`, `nums1` in `1..5` so
equal-`nums1` groups are common, `nums2` in `1..20`,
drawn per element in that order).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | every answer is non-negative |
| P3 | an element with the minimum `nums1` answers `0` |
| P4 | no answer exceeds `k` times the largest `nums2` |
| P5 | raising `k` by one never lowers any answer |
| P6 | at `k = 1` the answer is the largest eligible `nums2`, or `0` |
| P7 | at `k = n` the answer is the whole eligible sum |
| P8 | reversing both arrays permutes the answers the same way |
| P9 | tripling every `nums2` triples every answer |
| P10 | shifting every `nums1` by `10` changes no answer |
| P11 | equal `nums1` values answer equally |
| P12 | no answer exceeds its whole eligible sum |
| P13 | adding `7` to every `nums2` raises answer `i` by `7 * min(k, eligible count)` |
| P14 | the arms agree |

All 25,500 checks pass: `1500 cases: checksum
668165663, 25500 checks over 3 arms: 0 failures`.
The checksum folds in every oracle answer element
`+ 1`, as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 random cases of
`n = 100000` (the constraint maximum) at `k = 1000`,
with `nums1` and `nums2` values in `1..1000000` from
the LCG (per element `nums1` drawn, then `nums2`),
folding every answer element `+ 1` into the
checksum. Every implementation prints `20 random
cases: checksum 178853132`; that sink was verified
identical across the Kara (`__mir-run`), Rust, C and
Python mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing. Generation is inside the
timed region for every implementation; per case the
generation loop is a linear pass and the algorithm
is a sort plus `n` heap pushes (and, once the heap
fills, `n` pops) at heap size `1000`, so the
algorithm dominates. The C and Go mirrors hand-roll
the array min-heap where the others use their
standard priority queue; the Go mirror is written
but untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 1.6 at the start and 1.1 at the end, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 430 ms, Rust 566 ms (351 ms overflow-checks; wide run-to-run spread), C 701 ms, Python 6.71 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
