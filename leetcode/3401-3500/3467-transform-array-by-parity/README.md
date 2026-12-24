# 3467. Transform Array by Parity

Given an integer array `nums`, transform it by
performing the following operations in the exact order
specified: replace each even number with `0`, replace
each odd number with `1`, and sort the modified array
in non-decreasing order. Return the resulting array.

```
nums = [4,3,2,1]     ->  [0,0,1,1]
nums = [1,5,1,4,2]   ->  [0,0,1,1,1]
```

**Constraints:** `1 <= nums.length <= 100`;
`1 <= nums[i] <= 1000`. Each arm is
`fn transform_array(nums: Vec[i64]) -> Vec[i64]`
(the solution arm as `Solution.transform_array`; the
brute arm as `transform_array_brute`), keeping
LeetCode's own method name (`transformArray`) for the
question.

## Approaches

| file | mechanism |
|---|---|
| `transform_array_by_parity.kara` ★ | after the replacement the array holds only `0`s (the evens) and `1`s (the odds), so sorting it can only produce every `0` followed by every `1` -- the answer is determined by the even count alone: `nums.iter().filter(|x| x % 2 == 0).count()`, a `Vec.filled(nums.len(), 0)`, and the tail past the even count overwritten with `1`s; no replacement pass and no sort, O(n) |
| `transform_array_by_parity_solution.kara` | the Solution template's arm, the statement read literally with iterators: map each value to its parity (`nums.iter().map(|x| x % 2).collect()` -- values are positive, so `x % 2` is `0` for even and `1` for odd) and `sort()` the mapped vector; O(n log n) |
| `transform_array_by_parity_brute.kara` | no shortcuts and no library sort: clone the input, replace each element in place (even -> `0`, odd -> `1`) with an explicit loop, then insertion-sort by hand, shifting each key left past every larger element; O(n^2) |
| `differential.kara` | the three arms against a literal replace-then-bubble-sort oracle, eleven more properties |

Idiomatic probing notes. Everything probed worked as
written, with no diagnostics to report: the star arm's
`filter(...).count()` even count and `Vec.filled`
output with a range-loop tail overwrite, the solution
arm's parity `map(...).collect()` followed by
`out.sort()`, the brute arm's clone-and-replace loop
and hand-written insertion sort, the harness's
`shown.iter().map(|result| show(result)).collect()`
with `show` taking a `ref Vec[i64]` and joining
f-string parts, and the differential's
`a0.iter().all(|x| x == 0 or x == 1)`,
`a0.iter().sum()`, `nums.iter().rev().collect()` and
`Vec[i64]` equality in `eq_vec`. No feature gap found;
nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `[2]`, `[1]`, all-even `[2,4,6,8]`, all-odd
`[1,3,5,7]`, `[1000,999]` and its reverse,
`[10,9,8,7,6,5]`, `[1,1,1,2]`, `[2,2,2,1]`,
`[100,200,300,401,501]`, `[7,7,8,8,9,10]`,
`[1,2,3,4,5,6,7,8,9,10]`, `[1000]` and `[999]`, each
result space-joined and the cases separated by ` | `
(`0 0 1 1 | 0 0 1 1 1 | 0 | 1 | 0 0 0 0 | 1 1 1 1 |
0 1 | 0 1 | 0 0 0 1 1 1 | 0 1 1 1 | 0 0 0 1 |
0 0 0 1 1 | 0 0 0 1 1 1 | 0 0 0 0 0 1 1 1 1 1 | 0 |
1`); a big case, `n = 100` (the constraint maximum)
with `nums[i] = ((i * 2654435761) % 1000) + 1`, which
comes out as fifty `0`s followed by fifty `1`s; and
2000 random cases from the LCG (`n` in `1..100`,
values in `1..1000`, within the constraints)
(`2000 random cases: checksum 154242881`). The
checksum folds in each output element as
`check = (check * 131 + got) % 1000000007`.
`transform_array_by_parity.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle: build the replaced array element by
element (even -> `0`, odd -> `1`), then bubble-sort it
with adjacent swaps -- no counting, no parity map, no
library sort. 1500 random cases from the LCG (`n` in
`1..12`, values in `1..20`, so duplicates and both
parities are common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the length is preserved |
| P3 | the zeros are exactly the evens |
| P4 | the ones are exactly the odds (the output sum) |
| P5 | the output is sorted non-decreasing |
| P6 | every output element is `0` or `1` |
| P7 | idempotent: transforming the output changes nothing |
| P8 | reversing the input preserves the answer |
| P9 | doubling every value makes the answer all zeros |
| P10 | adding `1` flips every parity, so the ones become the original evens |
| P11 | appending an even adds one zero and one element, no new ones |
| P12 | appending an odd adds one one and one element, no new zeros |
| P13 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum
25307868, 24000 checks over 3 arms: 0 failures`. The
checksum folds in each element of the oracle's answer.

## Benchmarks

The bench runs the ★ arm on 100 random arrays of
`n = 100000` from the LCG (values in `1..1000`),
scaled far beyond the `n <= 100` constraint so the
work is measurable, folding each output element into
the checksum. Every implementation prints
`100 random cases: checksum 116886550`; that sink was
verified identical across the Rust, C and Python
mirrors, and `bench.sh` checks the compiled Kara sink
against the mirrors before timing. Generation is
inside the timed region for every implementation; per
case the generation loop, the even count, the fill and
the checksum fold are all linear passes over the same
100,000 elements, so generation and the algorithm are
the same order of magnitude.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 2.0
at the start and 1.6 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 136 ms, Rust 132 ms (134 ms with overflow checks on),
C 141 ms, and Python 6.78 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
