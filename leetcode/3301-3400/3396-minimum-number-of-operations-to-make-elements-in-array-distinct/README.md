# 3396. Minimum Number of Operations to Make Elements in Array Distinct

Given an integer array `nums`, ensure its elements are
distinct by performing this operation any number of times:
remove 3 elements from the beginning of the array, or all
remaining elements if fewer than 3 remain. An empty array
counts as distinct. Return the minimum number of operations
needed.

```
nums = [1,2,3,4,2,3,3,5,7]   ->  2
nums = [4,5,6,4,4]           ->  2
nums = [6,7,8,9]             ->  0
```

**Constraints:** `1 <= nums.length <= 100`;
`1 <= nums[i] <= 100`. The arms also honour the empty array
(already distinct, so `0`), which the harness exercises.
Each arm is `fn minimum_operations(nums: Vec[i64]) -> i64`
(the solution arm as `Solution.minimum_operations`; the
brute arm as `minimum_operations_brute`).

## Approaches

| file | mechanism |
|---|---|
| `minimum_number_of_operations_to_make_elements_in_array_distinct.kara` ★ | a reverse scan with a `Set` of seen values: the suffix after `k` operations starts at index `3k` and is distinct exactly when it starts past every index whose value repeats later, so the first repeat met from the right, at index `i`, fixes the answer at `i / 3 + 1`; no repeat means `0` |
| `minimum_number_of_operations_to_make_elements_in_array_distinct_solution.kara` | the Solution template's arm: one left-to-right `enumerate().for_each(...)` pass with a `Map` from each value to its most recent index, tracking `cut`, one past the rightmost previous occurrence of a repeated value -- the earliest a distinct suffix can start -- and answering `ceil(cut / 3)` |
| `minimum_number_of_operations_to_make_elements_in_array_distinct_brute.kara` | the operation simulated literally: while the remaining array has a repeated value (checked pair by pair), `drain` its first three elements -- or all of them, if fewer remain -- and count one operation; O(n^3) where the other arms do one pass |
| `differential.kara` | the three arms against a sort-and-dedup oracle, eight more properties |

Idiomatic probing notes. The star arm's
`nums.iter().rev().enumerate()` with a destructured `(k, v)`
pattern, `Set.contains`/`insert`, the solution arm's
`enumerate().for_each(...)` closure mutating a captured
`Map` and `cut`, `Map.get` returning an `Option` matched
inline, and the brute arm's `rest.drain(0..drop)` all work
as written. Two ownership surfaces surfaced while probing:
rebinding `let mut rest = nums;` and then assigning a
collected suffix to it is rejected (`rest` is a `ref
Vec[i64]` bound to a borrow; the diagnostic suggests
`.clone()` at the declaration or taking the parameter as
`own`), so the brute arm clones once and drains in place;
and there is deliberately no `impl Add for Vec[T]` --
`[2000, 2001, 2002] + nums` is rejected with a hint to use
`extend`, which the differential does (noting `extend`
moves its argument, so the differential clones where the
original is still needed). No feature gap is filed: every
surface the arms want is there, and the two rejections are
deliberate, well-diagnosed design.

All three arms print the same 3 lines: the examples above
plus `[]`, `[1]`, `[1,1]`, `[1,1,1]`, `[1,1,1,1]`,
`[1,2,1]`, `[1,2,3,1]`, `[1,2,3,4,1]`, `[1,2,3,3,3]`,
`[5,5,5,5,5]`, `[1,2,3,4,5,6,1]`, and `[3,1,2,3]`
(`2 2 0 0 0 1 1 1 1 1 1 2 2 1 1`); a big case, `1..=100`
repeated 10 times (1000 values, rightmost repeat at index
899) (`big case: 300`); and 2000 random cases from the
LCG (1..100 values drawn from `1..=m` for `m` in 1..20)
(`2000 random cases: checksum 732619476`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`minimum_number_of_operations_to_make_elements_in_array_distinct.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
sort-and-dedup oracle: try every operation count from 0 up,
sort a copy of the surviving suffix, and ask whether
deduplication shrinks it -- no arm sorts or tries counts.
1500 random cases from the same LCG generation as the
harness.

| | property |
|---|---|
| P1 | the three arms equal the sort-and-dedup oracle |
| P2 | shifting every value up by 1000 preserves the answer |
| P3 | scaling every value by 7 and adding 1 preserves the answer |
| P4 | appending three fresh values larger than any present preserves the answer |
| P5 | prepending three fresh distinct values adds one operation, unless the answer was 0 |
| P6 | removing the first three elements drops the answer by one, floored at 0 |
| P7 | minimality literally: the suffix after `want` operations is pairwise distinct, after one fewer it is not, and `want` never exceeds emptying the array |
| P8 | a constant array of length `n` needs `(n + 1) / 3` operations; a strictly increasing array needs 0 |
| P9 | the arms agree |

All 22,500 checks pass: `1500 cases: checksum 447530345,
22500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 10000 random arrays from the
LCG (1000..1500 values in 0..32767, so the first repeat
from the right turns up after a few hundred set inserts
and most of each array is never scanned), folding each
case's answer into the checksum. Every implementation
prints `10000 random cases: checksum 467218823`; that sink
was verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation, and at ~12.5 million LCG steps per run it
is a large share of the compiled times; the rest is hash-set
inserts, a few hundred per case.

BENCHTAB

Measured by hand under the build lock (load average about
2.8 at the start and 2.4 at the end, with
sibling katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 runs: Kara 150 ms,
Rust 123 ms (123 ms with overflow checks on), C
24 ms, and Python 4.4 s (median of 3). The Go mirror is
written but untested -- no Go toolchain on this machine.
