# 1874. Minimize Product Sum of Two Arrays

Given two arrays `nums1` and `nums2` of the same length, rearrange
the elements of `nums2` so that the sum of `nums1[i] * nums2[i]`
over all `i` is as small as possible, and return that minimum sum.

```
nums1 = [5,3,4,2],   nums2 = [4,2,2,5]    ->  40
nums1 = [2,1,4,5,7], nums2 = [3,2,4,8,6]  ->  65
```

**Constraints:** `nums1.length == nums2.length`,
`1 <= nums1.length <= 10^5`, `1 <= nums1[i], nums2[i] <= 100`. The
harness and bench stay inside these bounds; the big line uses the
full 100000 numbers.

Each arm is `fn min_product_sum(nums1: Vec[i64], nums2: Vec[i64])
-> i64` (the solution arm as `Solution.min_product_sum`, taking
`own Vec[i64]`s; the brute arm as `min_product_sum_brute`). Pairing
the smallest of one array with the largest of the other is optimal
by the rearrangement inequality.

## Approaches

| file | mechanism |
|---|---|
| `min_product_sum.kara` ★ | one array cloned and sorted ascending, the other cloned and sorted descending with `sort_by`, then `zip`/`map`/`sum`. O(n log n) |
| `min_product_sum_solution.kara` | the Solution template's arm: smallest remaining of one array popped from a `PriorityQueue` against the largest remaining of the other (`PriorityQueue.max_first_from`). O(n log n) |
| `min_product_sum_brute.kara` | every rearrangement of the second array by recursive swapping, keeping the smallest sum. O(n! * n) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's two
examples, a single pair, identical arrays, a two-element swap, and
equal values (`40 65 10 10 4 12`); 100000 numbers from 1 to 100 in
each array (`100000 numbers: 170941373`); and 2000 random cases of
1 to 7 numbers from 1 to 9 (`2000 random cases: 168330 in all,
checksum 872428534`). The brute arm prints the same first and third
lines, but its big line runs the same draws on their first 8
numbers only (`first 8 of 100000 numbers: 16792`).
`min_product_sum.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: the smallest sum over every rearrangement of the
second array, enumerated by index order with a used-flag array.
1500 random cases of 1 to 7 numbers from 1 to 9, each with a scale
factor drawn for P4. Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | positive, and no worse than the given pairing |
| P3 | the order of the first array is irrelevant |
| P4 | scaling one array scales the sum |
| P5 | swapping the two arrays changes nothing |
| P6 | the arms agree |

All 12,000 checks pass on every arm: `1500 cases: checksum
112051670, 12000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 20000 numbers from 1 to
100 in each array. Every implementation prints `100 rounds of
20000 numbers: checksum 874477250`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.8
at the start and 2.4 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 65 ms, Rust 123 ms (122 ms with overflow checks on),
C 622 ms, and Python 2.98 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
