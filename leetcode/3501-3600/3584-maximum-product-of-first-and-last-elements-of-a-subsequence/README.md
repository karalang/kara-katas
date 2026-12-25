# 3584. Maximum Product of First and Last
Elements of a Subsequence

You are given an integer array `nums` and an
integer `m`. Return the maximum product of
the first and last elements of any
subsequence of `nums` of size exactly `m`.

```
nums = [-1,-9,2,3,-2,-3,1], m = 1 -> 81
nums = [1,3,-5,5,6,-4], m = 3 -> 20
nums = [2,-1,2,-6,5,2,-5,7], m = 2 -> 35
```

In the first example `m = 1`, so the first
and last elements are the same element and
the product is a square; the `-9` squares to
`81`. In the second, the subsequence
`[-5, 5, -4]` (indices `2, 3, 5`) gives
`(-5) * (-4) = 20`, and no size-3
subsequence does better. In the third, any
pair with the earlier index first is a
size-2 subsequence, and `5 * 7 = 35` (indices
`4` and `7`) is the best pair.

**Constraints:** `1 <= n <= 10^5`,
`-10^5 <= nums[i] <= 10^5`, and `1 <= m <=
n`. Each arm is `fn maximum_product(nums: ref
Vec[i64], m: i64) -> i64` (the solution arm
as `Solution.maximum_product`; the brute arm
as `maximum_product_brute`). Products reach
`(10^5)^2 = 10^10` in magnitude, so the
answer needs `i64`, and it can be negative
when every feasible pair straddles zero.

## Approaches

Only the first and last chosen indices
matter. A subsequence of size `m` with first
index `i` and last index `j` exists exactly
when `j - i >= m - 1` (the middle `m - 2`
elements fit strictly between), or `i == j`
when `m == 1`, where the product is a square
maximised by the largest absolute value. For
`m >= 2` the star arm scans the last index
`j` left to right, keeping the minimum and
maximum over the eligible first indices
`i <= j - m + 1`; one new index becomes
eligible at each step. A nonnegative
`nums[j]` pairs best with the prefix maximum,
a negative one with the prefix minimum. The
Solution arm is the mirror image, scanning
the first index right to left over suffix
extremes of the eligible last indices. The
brute arm enumerates subsequences literally,
so the differential can check all three
against an independent per-first-index tail
rescan oracle.

| file | mechanism |
|---|---|
| `maximum_product.kara` ★ | one left-to-right pass over the last index `j`, maintaining prefix min/max over eligible first indices `i <= j - m + 1` (one index joins per step); `nums[j]` pairs with the prefix maximum when nonnegative and the prefix minimum when negative; `m == 1` is the largest square; `O(n)` time, `O(1)` space |
| `maximum_product_solution.kara` | the Solution template's arm: the mirror scan, right to left over the first index `i`, maintaining suffix min/max over eligible last indices `j >= i + m - 1`; `nums[i]` pairs with the suffix maximum when nonnegative and the suffix minimum when negative; `m == 1` is the larger of the squares of the array minimum and maximum; no prefix state; `O(n)` time, `O(1)` space |
| `maximum_product_brute.kara` | the statement literally: every subsequence of size exactly `m` is enumerated by recursion over the indices, remembering the first and most recent chosen values, and their product competes when `m` elements are chosen; no prefix/suffix extremes, no index-distance reduction; `O(C(n, m))`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (for each first index, rescan the whole eligible tail `j >= i + m - 1` from scratch for its min/max; no running state, no subsequence enumeration), twenty properties in all, and an exhaustive sweep of every length-4 array over `[-2,-1,0,2]` at every `m` plus the structured harness cases |

Idiomatic probing notes. The spellings this
kata needs all work as written, verified by
probe before use: `v.iter().max()` and
`v.iter().min()` return `Option` (`Some(3)`,
`Some(-9)` on `[3,-9,2]`), unwrapped in the
Solution arm's `m == 1` case; `x.abs()` on an
`i64`; `i64.MIN` and `i64.MAX` as the
initial answer; `a.max(b)` / `a.min(b)`
methods (and the free `max(a, b)`) for the
running extremes; and recursion carrying a
`mut ref i64` best-so-far in the brute arm.
No feature gaps and no silent workarounds.

All three arms print the same 3 lines. The
first line is the answers of the three
examples above (`81`, `20`, `35`) plus
extras, in order: singletons `[5]` and
`[-5]` at `m = 1`; three zeros at `m = 2`;
`[-2,-3]`, `[2,-3]` and `[-2,3]` at `m = 2`
(the sign combinations, two forced
negative); `[3,100,4]` at `m = 3` (the whole
array, the `100` irrelevant) and at `m = 2`
(`100 * 4`); `[-10,1,1,1,-10]` at `m = 3`
(two negatives far apart) and the same with
a positive tail (only `1 * 10` wins);
`[100000,-100000]` at `m = 2` and
`[-100000,0,100000]` at `m = 1` and `m = 3`,
at the constraint ceiling; `[1,-100,2]` at
`m = 3`; `[5,4,3,2,1]` at `m = 5` and
`m = 2`; `[-5,-4,-3,-2,-1]` at `m = 2`;
`[0,-7,0]` at `m = 2` (zero beats every
negative product); and `[-1,10,-1,10]` at
`m = 4`: `81 20 35 25 25 0 6 -6 -6 12 400
100 10 -10000000000 10000000000
-10000000000 2 5 20 20 0 -10`; a big case
folding the answer for every length-5 array
over the values `[-2,-1,0,1,2]` at every
`m` in `1..5` (3125 arrays, 15625 answers)
(`big case: checksum 823726243`); and 1000
random cases from the LCG (seed `3584`: `n`
uniform in `1..10`, values uniform in
`-10..10`, then `m` uniform in `1..n`, small
enough for the brute arm's subsequence
enumeration and dense in sign changes)
(`1000 random cases: checksum 403252784`).
Answers can be negative, so every checksum
folds each answer as `check = (check * 131 +
((got % 1000000007) + 1000000007) %
1000000007) % 1000000007`.
`maximum_product.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: for each
first index `i` it rescans the whole eligible
tail `j >= i + m - 1` from scratch to find
that tail's minimum and maximum -- no running
prefix or suffix state carried between
indices, and no subsequence enumeration.
Cases are 1000 random cases from the LCG
(seed `3584`, the same generation as the
harness), plus an exhaustive sweep of every
length-4 array over `[-2,-1,0,2]` at every
`m`, the structured harness cases, closed
forms at `m = 1` and `m = n`, short arrays,
and ceiling cases, each checked on all three
arms where applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `81`, `20` and `35`, on the star arm |
| P6 | bounds: the answer is at most the square of the largest absolute value, and at least its negation |
| P7 | reversing the array preserves the answer (a subsequence read backwards swaps its first and last elements) |
| P8 | negating every value preserves the answer, since `(-a) * (-b) = a * b` |
| P9 | scaling every value by `3` scales the answer by `9` |
| P10 | at `m = 1` the answer is the largest square |
| P11 | at `m = n` the answer is the product of the two ends |
| P12 | the answer is nonincreasing in `m` (a smaller `m` admits every pair a larger `m` admits, and the largest square dominates every product) |
| P13 | appending an element never hurts at fixed `m` (every old subsequence remains available) |
| P14 | prepending an element never hurts either, by the same argument at the left end |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every length-4 array over `[-2,-1,0,2]` at every `m`, plus the structured cases, all arms against the oracle |
| P17 | short arrays: a singleton at `m = 1` squares itself (`-100000`, `0`, `7`), and a pair at `m = 2` is forced to its own product |
| P18 | at the ceiling, products reach `10^10` in magnitude with the sign forced by the endpoints at `m = n` |
| P19 | no arm mutates the caller's `nums` |
| P20 | each generated case is in the valid domain: `n` in `1..10`, values in `-10..10`, `m` in `1..n` |

All 18,151 checks pass: `1000 cases: checksum
403252784, 18151 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases of `n =
100000` (the constraint ceiling) generated in
the loop from the LCG (seed `3584`, continuing
across cases): each value is `draw % 2001 -
1000`, so values lie in `-1000..1000` with
both signs dense, and `m` spreads
deterministically over the cases as `2 + (case
* 4999) % 99999`, so the eligible-prefix
boundary lands at a different depth each
case. Generation is inside the timed region
for every implementation. Answers can be
negative, so the sink folds every answer as
`check = (check * 131 + ((got % 1000000007) +
1000000007) % 1000000007) % 1000000007`.
Every implementation prints `20 cases:
checksum 202891289`; that sink was verified
on the Kara bench source (via `karac
__mir-run` and the release build), the Rust
mirror (`rustc -O`, and the overflow-checks
twin), the C mirror (`clang -O3`) and the
Python mirror. The Go mirror is untested, no
Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 4.2-4.7, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 22 ms, Rust 20 ms (19 ms overflow-
checks), C 15 ms, Python 3523 ms. Sinks
identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
