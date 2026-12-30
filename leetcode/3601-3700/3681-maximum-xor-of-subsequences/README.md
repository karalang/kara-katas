# 3681. Maximum XOR of Subsequences


You are given an integer array `nums` of
length `n` where each element is a
non-negative integer. Select two
subsequences of `nums` (they may be empty
and are allowed to overlap), each
preserving the original order of elements,
and let `X` be the bitwise XOR of all
elements in the first subsequence and `Y`
the bitwise XOR of all elements in the
second. Return the maximum possible value
of `X XOR Y`. The XOR of an empty
subsequence is 0.

```
nums = [1, 2, 3] -> 3
nums = [5, 2] -> 7
```

In the first example, subsequences `[2]`
and `[2, 3]` give `X = 2` and `Y = 1`, so
`X XOR Y = 3`, and no pair does better. In
the second, `[5]` and `[2]` give
`5 XOR 2 = 7`.

This is a public (Hard) problem; the
statement, examples and constraints here
follow the LeetCode problem as briefed for
this kata. The constraints are `2 <=
nums.length <= 10^5` and `0 <= nums[i] <=
10^9`. Each arm is `fn
max_xor_subsequences(nums: ref Vec[i64])
-> i64` (the solution arm as
`Solution.max_xor_subsequences`; the brute
arm as `max_xor_subsequences_brute`). The
arms also answer the empty array, outside
the constraints, with 0.

The whole problem is noticing that the two
subsequences collapse into one subset. An
element in both subsequences contributes
`nums[i] ^ nums[i] = 0` to `X XOR Y`, an
element in exactly one contributes
`nums[i]`, and an element in neither
contributes 0, so `X XOR Y` is the XOR of
the symmetric difference of the two index
sets. Conversely, every subset `S` is
realised by taking the first subsequence
to be `S` and the second empty. So the
answer is the maximum XOR of any subset of
`nums` -- the largest vector in the GF(2)
span of `nums` -- and the overlap the
statement emphasises buys nothing. Since
every element is below `2^30`, the answer
is too, and it can exceed the input
ceiling: `[536870912, 536870911]` answers
`1073741823 = 2^30 - 1`.

## Approaches


The star arm builds a linear basis indexed
by leading bit. Each value is reduced
against the basis -- while `x > 0`, if no
basis vector has `x`'s leading bit then
`x` becomes that vector, otherwise
`x ^= basis[b]` clears the bit and the
reduction continues lower -- and the
answer is the descending greedy pass,
keeping `ans ^ basis[b]` whenever it is
larger, which is optimal because no lower
vector can undo the decision at bit `b`.
The Solution arm keeps the basis as a
plain list sorted descending, maintained
in reduced form: a new value is shrunk by
every basis vector that makes it smaller,
and if it survives nonzero it is
eliminated from every existing vector it
can shrink before being pushed and the
list re-sorted. The brute arm assumes
neither the collapse nor any basis: it
tabulates the XOR of every mask and tries
every pair of masks -- all pairs of
subsequences, overlap included -- keeping
the largest `sub[a] ^ sub[b]`. The
differential checks all three against an
independent oracle that tracks the set of
achievable values directly, growing it by
`S union {s ^ x : s in S}` per element.

| file | mechanism |
|---|---|
| `max_xor_subsequences.kara` ★ | leading-bit linear basis: reduce each value against the vector sharing its leading bit, then the descending greedy pass; `O(n * 31)` time, `O(31)` space |
| `max_xor_subsequences_solution.kara` | the Solution template's arm: reduced basis as a descending list, shrink-by-min insertion with elimination from existing vectors; `O(n * 30)` time, `O(30)` space |
| `max_xor_subsequences_brute.kara` | literal pair enumeration: XOR of every mask tabulated, every pair of masks tried; `O(4^n)` time, `O(2^n)` space, harness lengths at most 8 |
| `differential.kara` | the three arms against an independent oracle (reachable-value set grown by `S union {s ^ x}` per element -- no basis, no mask pairs), twenty-four properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes.
`Vec.filled(31, 0)` for the basis,
`x.bit_length() - 1` for the leading bit,
`x ^= basis[b]` in the reduction,
`(0..31).rev()` for the descending greedy
pass and `ans.max(ans ^ basis[b])` in the
star arm; `x.min(x ^ *b)` for the shrink
step, `basis[i] ^= x` for the elimination
and `basis.sort()` with `basis.reverse()`
in the Solution arm; `Vec.filled(1 << n,
0)`, `(mask & (1 << bit)) == 0` for the
lowest set bit and nested iteration over
`sub.iter()` in the brute arm; and
`Set[i64]` with `Set.new()`, `insert`,
`contains`, `len` and `iter().max() ?? 0`,
plus `clone()` with `pop()` and
`reverse()` on a clone, in the
differential were all probed with `karac
check` and runs and work as written. No
gaps (classification: none).

All three arms print the same 3 lines. The
first line is the two examples plus
extras, space-separated: the examples
`[1, 2, 3]` and `[5, 2]`; the empty array,
a lone 0 and two 0s; a lone 7 and `[7, 7]`,
where the second 7 can only cancel the
first; `[8, 1, 2]`; three 8s; `[1, 2, 4,
8, 16]`, every bit set; four 10s; two
copies of the `10^9` ceiling; `[1000000000,
999999999]`; `[536870912, 536870911]`
answering `2^30 - 1`, above the input
ceiling; three 3s; `[6, 10, 15]`; `[12, 7,
9, 14]`; `[0, 5, 0, 5]`; `[255, 15, 240]`;
the ceiling padded with zeros; `[1, 2, 3,
4, 5, 6, 7, 8]`; and five 9s: `3 7 0 0 0 7
7 11 8 31 10 1000000000 1000000000
1073741823 3 15 14 5 255 1000000000 15 9`;
a big case of 200 deterministic cases,
case `t` of length `4 + t % 5` with element
`i` equal to `((37 * i + 11 * t + 17 * i *
t) * 1234567) % 1000000001`, so values span
the full range up to the ceiling -- no case
answers 0 and 188 answer at least `2^29`
(`big case: checksum 98305727`); and 1000
random cases from the LCG (seed `3681`:
length uniform in `1..8`, a value cap
uniform over 2, 16, 256 and 32768, each
element uniform below the cap -- 32 cases
answer 0, 559 answer exactly their largest
element and 441 answer more, and 428
answer `cap - 1`, every bit below the cap
set) (`1000 random cases: checksum
318350851`). Lengths stay at most 8 so the
brute arm's pair enumeration stays
feasible. Every checksum folds each answer
as `check = (check * 131 + ans) %
1000000007`. `max_xor_subsequences.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential


`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it builds no leading-bit basis as in the
star arm, keeps no reduced list basis as
in the Solution arm, and enumerates no
mask pairs as in the brute arm. Instead it
tracks the set of achievable values
directly: starting from `{0}`, each
element `x` either joins exactly one
subsequence, turning every reachable `s`
into `s ^ x`, or joins both or neither,
leaving `s` reachable, so the set grows by
`S union {s ^ x : s in S}` per element and
the oracle answers its maximum. Cases are
1000 random cases from the LCG (seed
`3681`, the same generation as the
harness), the 200 deterministic big cases,
the structured harness cases, and
degenerate and boundary inputs (the empty
array, and the `2^30 - 1` answer ceiling).
The checksum folds each oracle answer as
in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples |
| P6 | the answer is between 0 and `2^30 - 1` |
| P7 | the answer is at least the largest element |
| P8 | the answer's bits are within the OR of all elements |
| P9 | the answer is in the reachable set |
| P10 | the reachable set's size is a power of two |
| P11 | the reachable set is closed under XOR with every element |
| P12 | appending a 0 leaves the answer unchanged |
| P13 | appending a duplicate of an existing element leaves the answer unchanged |
| P14 | appending the answer itself leaves it unchanged |
| P15 | reversing the array leaves the answer unchanged |
| P16 | doubling every element doubles the answer |
| P17 | dropping the last element does not increase the answer |
| P18 | the star arm is deterministic |
| P19 | each generated case is in the valid domain (`1 <= n <= 8`, cap in {2, 16, 256, 32768}, elements below the cap) |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | degenerate and boundary inputs, all arms against the oracle, including the `1073741823` answer ceiling |
| P22 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum, and zero answers, answers equal to and above the largest element, full-cap answers, length-1 and length-8 cases and every value cap all actually occur among the random cases (32, 559, 441, 428, 111, 131, 263, 251, 242 and 244) |
| P24 | the reachable set contains 0 and its maximum is the oracle answer |

All 19,700 checks pass: `1000 cases:
checksum 318350851, 19700 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 20 cases
generated in the loop. Each case is 100000
elements -- the length ceiling -- drawn by
the LCG seeded `3681` (`state = (state *
1103515245 + 12345) % 2147483648`,
continuing across cases, one step per
element giving value `((state / 65536) *
1103515245) % 1000000001`), so values span
the full range up to the `10^9` ceiling.
Each case runs the full star arm, the
leading-bit basis insertion and the
descending greedy pass; with 100000
full-range values the basis saturates at
full rank and every case answers
`1073741823 = 2^30 - 1`, so the timed work
is the insertion throughput at the
ceiling. Generation is inside the timed
region for every implementation. The sink
folds every answer as `check = (check *
131 + ans) % 1000000007`. Every
implementation prints `20 cases: checksum
755740002`; that sink was verified on the
Kara bench source (`karac check` and
`karac __mir-run`), the Rust mirror (`rustc
-O`, and the overflow-checks twin), the C
mirror (`clang -O3`, with the elements in
a flat static array where the other
mirrors allocate a vector per case) and
the Python mirror. The Kara bench binary
is built and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.4-2.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 185 ms |
| Rust (`rustc -O`) | 172 ms |
| Rust (`rustc -O`, overflow-checks) | 175 ms |
| C (`clang -O3`) | 208 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 4.91 s |
