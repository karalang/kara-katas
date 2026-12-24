# 3512. Minimum Operations to Make Array Sum Divisible by K

You are given an integer array `nums` and an
integer `k`. In one operation, you can select
any element of `nums` and decrement it by 1.
Return the **minimum** number of operations
required to make the sum of the array divisible
by `k`.

```
nums = [3,9,7], k = 5 -> 4
nums = [4,1,3], k = 4 -> 0
nums = [3,2],   k = 6 -> 5
```

In the third example the sum is 5, below `k`,
so every element is decremented to 0 and the
resulting sum 0 is divisible by 6.

**Constraints:** `1 <= n == nums.length <=
1000`; `1 <= nums[i] <= 1000`; `1 <= k <= 100`.
Each arm is `fn min_operations(nums: ref
Vec[i64], k: i64) -> i64` (the solution arm as
`Solution.min_operations`; the brute arm as
`min_operations_brute`), keeping LeetCode's own
method name (`minOperations`) for the question.
The arms also handle the out-of-constraint
empty array, whose sum 0 needs no operations.

## Approaches

Each operation lowers the total sum by exactly
1, so after `t` operations the sum is
`sum - t`, and the first `t` that makes it a
multiple of `k` is the remainder `sum % k`
(which also covers `sum < k`: decrementing
everything to 0). The three arms differ in how
they obtain it: the brute arm does not use the
insight at all.

| file | mechanism |
|---|---|
| `min_operations.kara` ★ | one iterator pipeline: `nums.iter().sum() % k`; O(n) time, O(1) extra space |
| `min_operations_solution.kara` | the Solution template's arm: an explicit loop over `nums.iter()` folding each element into a hand-carried running remainder, `rem = (rem + *x) % k`, never forming the whole sum; no iterator pipeline, no simulation; O(n) time, O(1) extra space |
| `min_operations_brute.kara` | the statement literally: work on a clone of the array and, while its sum is not divisible by `k`, perform one operation -- decrement the first positive element by 1 -- and count it, stopping when the simulated array first becomes divisible; no remainder insight; O(n * k) time (under `k` operations, each rescanning the copy), O(n) space |
| `differential.kara` | the three arms against an independent oracle (explicit-loop total, then repeated subtraction of `k` until below `k`; no `%` operator, no iterator sum), thirteen more properties |

Idiomatic probing notes. The star spelling
worked as written: `nums.iter().sum() % k`
totals the borrowed elements directly, and the
`fold` spelling `nums.iter().fold(0, |acc, x|
acc + *x) % k` also checks and runs. Two
nearby spellings are rejected with pointed
diagnostics, recorded here rather than worked
around silently: `nums.sum()` gives
``error[E0236]: no method 'sum' on a
collection: `sum` is an iterator method, so
write `.iter().sum()` ``, and the Rust spelling
`nums.iter().copied().sum()` gives
``error[E0236]: no method 'copied' on type
'VecIter[i64]': an iterator copies its items
out with `.cloned()`, which is Rust's
`copied()` for `Copy` items`` -- neither is
needed, since `.iter().sum()` already works.
Everything else probed worked as written:
`Vec[Vec[i64]]` case literals with an empty
inner array beside a parallel `ks` array,
`clone()` plus index assignment and `push` for
the brute copy and the append properties,
`iter().rev().collect()` for reversal,
`iter().take(half)` / `iter().skip(half)` for
the split property, `Vec.filled(n, k)` for the
constant arrays, and elementwise
`map(|x| *x * k)` for the scaling property.

All three arms print the same 3 lines: the
three examples above plus `[]` with `k = 5`,
`[1]` with `k = 1`, `[1]` with `k = 100`,
`[1000]` with `k = 100`, `[1000]` with
`k = 97`, `[1,1,1]` with `k = 3`, `[1,1,1]`
with `k = 2`, `[10,10,10]` with `k = 7`, `[5]`
with `k = 5`, `[5]` with `k = 6`, `[999,1]`
with `k = 100`, `[2,3,4]` with `k = 100` and
`[100,200,300]` with `k = 7`, in order
(`4 0 5 0 0 1 0 30 0 1 2 0 5 0 9 5`); a big
case, an array of length 1000 (the constraint
maximum) with values in `1..=1000` from the LCG
(seed 1234567) and `k = 97`, which answers
`big case: checksum 34`; and 1000 random cases
from the LCG (seed 3512: length in `1..=20`
drawn first, then values in `1..=1000`, then
`k` in `1..=100`) (`1000 random cases: checksum
254168174`). The checksums fold in each answer
as `check = (check * 131 + got) % 1000000007`.
`min_operations.py` mirrors the ★ arm
(`sum(nums) % k`) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle: it totals the
array with an explicit loop and then subtracts
`k` over and over until what is left is below
`k`, using no `%` operator and no iterator
sum, so it shares no mechanism with any arm.
1000 random cases from the LCG (seed 3512, the
same generation as the harness: length in
`1..=20`, values in `1..=1000`, then `k` in
`1..=100`).

| | property |
|---|---|
| P1 | the three arms equal the repeated-subtraction oracle |
| P2 | range and quotient: the answer is in `0..k`, at most the total, and removing it leaves a whole number of `k`s |
| P3 | `k = 1` needs no operations |
| P4 | appending an element equal to `k` changes nothing |
| P5 | appending 1 advances the answer by one, wrapping from `k - 1` to 0 |
| P6 | doubling the array doubles the answer, reduced below `k` |
| P7 | scaling every element by `k` needs no operations |
| P8 | reversing the array changes nothing |
| P9 | adding `k` to the first element changes nothing |
| P10 | `n` copies of `k` need no operations; `n` copies of 1 need the reduction of `n` |
| P11 | splitting the array: the halves' answers add up to the whole answer, reduced below `k` |
| P12 | collapsing the array to its total as one element changes nothing |
| P13 | the empty array and a lone `k` need no operations |
| P14 | the arms agree |

All 19,000 checks pass: `1000 cases: checksum
254168174, 19000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 2000 random arrays
of length 1000 (the constraint maximum) with
values in `1..=1000` from the LCG (seed 3512);
per case the 1000 values are drawn first and
then `k` in `1..=100`, identically in every
mirror, and every answer is folded into the
checksum. Every implementation prints `2000
random cases: checksum 144302521`; that sink
was verified identical across the Kara, C and
Python mirrors, and `bench.sh` checks the
compiled Kara sink against the mirrors before
timing. Generation is inside the timed region
for every implementation; per case it draws
1000 values and then sums them, so generation
and the sum are comparable shares. The Go
mirror is written but untested -- no Go
toolchain on this machine (likewise no rustc,
so the Rust mirror is also untested here).

BENCHTAB

Measured by hand under the build lock (load about 1.5--1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 8 ms, Rust 7 ms (8 ms overflow-checks), C 7 ms, Python 794 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
