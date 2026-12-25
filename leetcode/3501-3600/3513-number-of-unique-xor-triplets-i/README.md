# 3513. Number of Unique XOR Triplets I

You are given an integer array `nums` of
length `n`, where `nums` is a permutation of
the numbers in the range `[1, n]`. A XOR
triplet is defined as the XOR of three
elements `nums[i] ^ nums[j] ^ nums[k]` where
`i <= j <= k`. Return the number of unique
XOR triplet values from all possible triplets
`(i, j, k)`.

```
nums = [1,2]   -> 2
nums = [3,1,2] -> 4
```

**Constraints:** `1 <= n == nums.length <=
10^5`; `nums` is a permutation of `1..=n`.
Each arm is `fn unique_xor_triplets(nums: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.unique_xor_triplets`; the brute arm
as `unique_xor_triplets_brute`), keeping
LeetCode's own method name
(`uniqueXorTriplets`) for the question. The
arms also handle the out-of-constraint empty
array (answer 0).

## Approaches

Only `n` matters, never the order -- or even
the values beyond being `1..=n`. For `n <= 2`
the only triplet XORs are the values
themselves: reusing an index twice cancels
it (`a ^ a ^ b = b`), and there is no third
distinct value, so the answer is `n`. For
`n >= 3`, let `P` be the smallest power of
two above `n`, so `P / 2 <= n < P`. No XOR
reaches `P`, since every value is below `P`
and XOR cannot set a bit none of its inputs
has. And every value below `P` is attained:
`0 = 1 ^ 1 ^ 1`; any `x` in `1..=n` is
`x ^ 1 ^ 1`; and any `x` in `(n, P)` has the
form `P / 2 + r` with `1 <= r < P / 2`, and
is `(P / 2) ^ 1 ^ (r ^ 1)` when `r != 1`
(all three factors in `1..=n`), or
`(P / 2) ^ 2 ^ 3` when `r == 1`. So the
answer is exactly `P`. The three arms differ
in how they obtain it: the brute arm does not
use the insight at all.

| file | mechanism |
|---|---|
| `unique_xor_triplets.kara` ★ | the closed form in `n` alone: `n` for `n <= 2`, else `1 << (n.ilog2() + 1)`, shifting 1 past `n`'s highest set bit; the values are never read; O(1) time, O(1) space |
| `unique_xor_triplets_solution.kara` | the Solution template's arm: the same closed form reached by doubling `p` from 1 while `p <= n`, with no bit-length builtin; the values are never read; O(log n) time, O(1) space |
| `unique_xor_triplets_brute.kara` | the statement literally: every triplet `i <= j <= k` enumerated, `nums[i] ^ nums[j] ^ nums[k]` inserted into a `Set`, answer the set's size; no closed form, no use of the permutation; O(n^3) time, O(answer) space |
| `differential.kara` | the three arms against an independent oracle (the set of pair XORs over all index pairs, then the set of triple XORs formed by XORing each pair value with each element -- sorting any three indices gives `i <= j <= k` with the same XOR), thirteen more properties |

Idiomatic probing notes. The gap: the natural
Python spelling `n.bit_length()` is rejected
with ``error[E0236]: no method 'bit_length'
on type 'i64'`` -- so the star arm uses the
spelling that exists, `1 << (n.ilog2() + 1)`
(ledger row B-2026-12-24-9),
as written above; no silent workaround is
hidden anywhere else. Everything else probed
worked as written: `n.leading_zeros()` and
`n.count_ones()` also exist on `i64`, the
`^` and `&` operators, `Set[i64]` with
`Set.new()`, `insert`, `contains` and `len`,
`nums.swap(i, j)` for the Fisher-Yates
shuffle, `(0..n).map(|i| i + 1).collect()`
for the sorted permutation, and closures
capturing `nums` by reference for the
reversal and rotation properties.

All three arms print the same 3 lines: the
two examples above plus `[]`, `[1]`, `[2,1]`,
`[2,3,1]`, `[4,1,3,2]`, `[5,3,1,4,2]`,
`[6,1,5,2,4,3]`, `[7,3,6,1,5,2,4]` and
`[8,1,7,2,6,3,5,4]` -- a permutation of each
length `1..=8` -- in order (`2 4 0 1 2 4 8 8
8 8 16`); a big case, a shuffled permutation
of length 60 from the LCG (seed 1234567;
Fisher-Yates from the end), which answers
`big case: checksum 64`; and 1000 random
cases from the LCG (seed 3513: length in
`1..=12` drawn first, then the permutation
`1..=n` shuffled) (`1000 random cases:
checksum 314421864`). Small `n` in both lines
keeps the brute arm's triple loop feasible on
the identical generation. The checksums fold
in each answer as `check = (check * 131 +
got) % 1000000007`. `unique_xor_triplets.py`
mirrors the ★ arm (`1 << n.bit_length()`)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle: it first
builds the set of pair XORs `nums[i] ^
nums[j]` over all index pairs (deduplicated
in a `Vec` alongside the `Set`), then the set
of triple XORs formed by XORing each pair
value with each element. Sorting any three
indices gives `i <= j <= k` with the same
XOR, so this unrestricted two-stage set is
exactly the statement's set, reached without
the closed form and without the brute arm's
ordered triple loop. 1000 random cases from
the LCG (seed 3513, the same generation as
the harness: length in `1..=12`, then `1..=n`
shuffled).

| | property |
|---|---|
| P1 | the three arms equal the pair/triple-set oracle |
| P2 | shape: `n` for `n <= 2`; a power of two in `(n, 2n]` for `n >= 3` |
| P3 | reversing the permutation changes nothing |
| P4 | the sorted permutation `1..=n` answers the same |
| P5 | rotating the permutation by one answers the same |
| P6 | base cases: `[1]` answers 1, `[2,1]` answers 2 |
| P7 | the two examples: `[1,2]` answers 2, `[3,1,2]` answers 4 |
| P8 | monotone in `n`: length `n + 1` answers at least as much |
| P9 | just below the threshold: for `n >= 3`, length `want - 1` still answers `want` |
| P10 | at the threshold: for `n >= 3`, length `want` answers `2 * want` |
| P11 | completeness: for `n >= 3` every value in `0..want` is attained; for `n <= 2` every element is attained and 0 is not |
| P12 | nothing beyond: for `n >= 3` no value in `want..2*want` is attained |
| P13 | the empty permutation answers 0 |
| P14 | the arms agree |

All 19,000 checks pass: `1000 cases: checksum
314421864, 19000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 200000 cases
whose lengths `n` are drawn from `1..=100000`
from the LCG (seed 3513; each length
combining two LCG outputs, since one output
spans only `0..32767`), folding every answer
into the checksum. The permutation `1..=n`
is implied by `n` and no array is
constructed, so the bench measures the closed
form over `n` values -- generation and the
checksum fold are comparable shares, and the
closed form itself is a handful of operations
per case. Every implementation prints
`200000 random cases: checksum 867596573`;
that sink was verified identical across the
Kara, C and Python mirrors, and `bench.sh`
checks the compiled Kara sink against the
mirrors before timing. Generation is inside
the timed region for every implementation.
The Go mirror is written but untested -- no
Go toolchain on this machine; the Rust mirror
is likewise untested here, no `rustc` on this
machine.

BENCHTAB

Measured by hand under the build lock (load about 1.5--1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 3 ms, Rust 3 ms (3 ms overflow-checks), C 3 ms, Python 215 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
across Kara/C/Python; Go mirror untested, no
Go toolchain (Rust mirror also untested, no
`rustc`).
