# 3576. Transform Array to All Equal Elements

You are given an array `nums` whose elements
are each `1` or `-1`, and an integer `k`. In
one operation you choose an index `i < n -
1` and multiply both `nums[i]` and `nums[i +
1]` by `-1`; the same index may be chosen
repeatedly. Return `true` if all elements
can be made equal using at most `k`
operations.

```
nums = [1,-1,1,-1,1], k = 3 -> true
nums = [-1,-1,-1,1,1,1], k = 5 -> false
```

In the first example two operations suffice:
flipping the pair at index `1` gives
`[1,1,-1,-1,1]` and flipping the pair at
index `2` then gives all `1`s. In the
second, no number of operations works at
all: an operation flips two signs, so the
product of the array never changes, the
product here is `-1`, and an all-equal array
of even length has product `1`.

**Constraints:** `n <= 10^5`, every element
of `nums` is `1` or `-1`, and `1 <= k <= n`.
Each arm is `fn can_make_equal(nums: ref
Vec[i64], k: i64) -> bool` (the solution arm
as `Solution.can_make_equal`; the brute arm
as `can_make_equal_brute`).

## Approaches

Fix a target value, `1` or `-1`, and scan
left to right. When the scan reaches
position `i`, the only operation that can
still change `nums[i]` is the one at `i`
itself: the operation at `i - 1` is already
decided and later operations do not touch
`i`. So if the current value at `i` is not
the target, flipping the pair `(i, i + 1)`
is forced, and if it is the target, flipping
would ruin it. Each target therefore has
exactly one candidate sequence of flips, and
it succeeds exactly when the last element
ends up equal to the target (no operation
starts at `n - 1`) and the forced flip count
fits in `k`. The star arm runs this scan
without copying the array, tracking only
whether the previous forced flip also
flipped the current element; the Solution
arm materializes a copy and applies the
flips to it in place; the brute arm ignores
the forcing argument entirely and enumerates
flip subsets literally, so the differential
can check all three against an independent
breadth-first search over array states.

| file | mechanism |
|---|---|
| `can_make_equal.kara` ★ | greedy over both targets with a running carry: `carry` records whether the forced flip at `i - 1` also flipped `nums[i]`, so the current value is `-nums[i]` when `carry` is set; a mismatch with the target forces a flip (counted, and sets `carry` for the next position), a match clears it; the target succeeds when the last element's effective value equals it and the count is at most `k`; `O(n)` time, `O(1)` extra space |
| `can_make_equal_solution.kara` | the Solution template's arm: for each target, clone the array and apply the forced flips to the copy in place -- whenever `copy[i]` is not the target, multiply `copy[i]` and `copy[i + 1]` by `-1` and count it; succeed when `copy[n - 1]` equals the target within budget; `O(n)` time and extra space |
| `can_make_equal_brute.kara` | the statement literally, up to parity: flipping the same pair twice cancels, so any sequence of at most `k` operations equals the subset of positions flipped an odd number of times, of size at most `k`; every subset of the `n - 1` pair positions of size at most `k` is enumerated as a bitmask, its flips applied to an explicit copy, and the copy checked for being all equal; no greedy forcing, no targets; `O(2^n * n)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (breadth-first search over whole array states encoded as bitmasks, each step flipping one adjacent pair of bits, true exactly when an all-`0` or all-`1` state is reached within `k` steps; no forcing, targets or parity subsets), fourteen more properties, and an exhaustive sweep of every array of length `1..6` over `[1,-1]` at every budget plus the structured harness cases |

Idiomatic probing notes. Booleans print as
`true`/`false` through an f-string,
including a `Vec[bool]` mapped with `|x|
f"{*x}"` and joined, which is how the
harness prints its first line. The C-style
ternary is rejected: `b ? 1 : 0` fails with
`error[E0001]: 'c ? a : b' is the
conditional operator of C, Java and
JavaScript: Kāra's 'if' is an expression,
'if c { a } else { b }'`, so the answer-
to-bit conversion is written as the `if`
expression `if b { 1 } else { 0 }` (a `b as
i64` cast was also probed and works). A
repeat literal does not build a `Vec`: `let
v: Vec[bool] = [false; 4];` fails with
`error[E0200]: a '[v; n]' literal builds
an \`Array\`, not a \`Vec\`: write
'Vec.filled(4, false)'`, and `Vec.filled`
is what the oracle's distance table uses.
The oracle's queue is a `Vec` with a head
index rather than a `VecDeque`:
`VecDeque.new()` with
`push_back`/`pop_front` was probed and works
(`pop_front` returns an `Option`, printing
`Some(7)`), but the `[]` literal does not
construct one (`error[E0200]: expected
'VecDeque[i64]', found 'Vec[<error>]'`), and
the head index avoids unwrapping an `Option`
per state. Ledger row B-2026-12-24-2 cites this
gap. Also probed and working as
written: early `return` from inside the
target loop; the bit operators `^`, `|` and
`&` with `1 << i` in the oracle's state
encoding and the brute arm's subset masks; a
`Set[i64]` built from `[]` with `insert` and
`contains` (the oracle uses the denser
distance `Vec` indexed by state instead);
`nums.contains(-1)` and `nums.iter().all(|x|
*x == 1)`; a `Vec[(Vec[i64], i64)]` of
harness cases read as `cases[i].0` and
`cases[i].1`; tuple returns `(Vec[i64],
i64)` for generated cases; and the
`Solution.can_make_equal(nums, k)` call on
the empty `struct Solution {}`. No silent
workarounds were needed.

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (`true`, `false`) plus
extras, in order: the singletons `[1]` and
`[-1]`, already equal; `[1,1]`, already
equal; `[1,-1]` with `k = 1` and `[-1,1]`
with `k = 2`, both `false` because flipping
the only pair preserves the inequality;
`[1,-1,1]` with `k = 1` (`false`, it needs
two operations, to all `-1`) and with `k =
2` (`true`); `[1,1,-1]` with `k = 1`
(`true`, flipping the first pair gives all
`-1`); `[-1,-1,1]` with `k = 1` (`true`,
flipping the first pair gives all `1`);
`[1,-1,-1,1]` with `k = 1` (`true`, flipping
the middle pair gives all `1`); `[-1,1,1,1]`
with `k = 4` (`false` at any budget: product
`-1` at even length); and the alternating
`[1,-1,1,-1,1,-1]` with `k = 6` (`false` for
the same product reason): `true false true
true true false false false true true true
true false false`; a big case folding the
answer for every length-7 array over
`[1,-1]` (128 arrays, enumerated by bitmask,
a set bit meaning `1`), with `k = 1 + mask %
7` so every budget `1..7` occurs (`big case:
checksum 713456900`); and 1000 random cases
from the LCG (seed `3576`: `n` uniform in
`1..8`, `k` uniform in `1..n`, values
uniform in `[1,-1]`, small enough for the
brute arm's subset enumeration) (`1000
random cases: checksum 502658189`). Every
checksum folds each answer as a bit, `got =
1` for `true` and `0` for `false`, as `check
= (check * 131 + got % 1000000007) %
1000000007`. `can_make_equal.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm: it
is a breadth-first search over whole array
states, encoded as a bitmask (a set bit
meaning `1`), starting from the given array,
where each step flips one adjacent pair of
bits, and it answers `true` exactly when an
all-`0` or all-`1` state is reached within
`k` steps. No greedy forcing, no targets, no
parity subsets. Cases are 1000 random cases
from the LCG (seed `3576`, the same
generation as the harness), plus an
exhaustive sweep of every array of length
`1..6` over `[1,-1]` at every budget, the
structured harness cases, all-equal arrays,
length-2 arrays and alternating arrays, each
checked on all three arms.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `true` and `false`, on the star arm |
| P6 | a larger budget never hurts: if `f(k)` then `f(min(k+1, n))` |
| P7 | negating every element preserves the answer |
| P8 | reversing the array preserves the answer |
| P9 | the product obstruction: an even-length array of product `-1` never answers `true` (an operation flips two signs, so the product is invariant) |
| P10 | at full budget `k = n` the answer is exactly the product condition: always `true` for odd `n`, and for even `n` exactly when the product is `1` |
| P11 | no answer needs more than `n - 1` operations, so budgets `n - 1` and `n` agree (a singleton answers `true`) |
| P12 | no arm mutates the caller's `nums` |
| P13 | each generated case is in the valid domain: `n` in `1..8`, `k` in `1..n`, values in `[1,-1]` |
| P14 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P15 | every array of length `1..6` over `[1,-1]` at every budget, plus the structured cases, all arms against the oracle |
| P16 | all-equal arrays answer `true` at every budget, for both values, `n` in `1..6`, every `k` |
| P17 | length 2: `[1,1]` and `[-1,-1]` answer `true`, `[1,-1]` and `[-1,1]` answer `false`, at `k` in `1..2` |
| P18 | alternating arrays at their exact thresholds: length 3, 4 and 5 answer `false` at `k = 1` and `true` at `k = 2`; length 6 answers `false` even at `k = 6` |

All 14,028 checks pass: `1000 cases:
checksum 502658189, 14028 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as a bit, as in the
harness.

## Benchmarks

The bench runs the ★ arm on 30 cases of `n =
100000` with `k = 50000` generated in the
loop from the LCG (seed `3576`, continuing
across cases): each value is `1 - 2 * (draw
% 2)`, so `1` or `-1` with equal chance. The
budget sits at the mean forced-flip count,
so the sink is not degenerate: 16 of the 30
cases answer `true`. Generation is inside
the timed region for every implementation.
The sink folds every answer as a bit, `got =
1` for `true` and `0` for `false`, as `check
= (check * 131 + got % 1000000007) %
1000000007`. Every implementation prints `30
cases: checksum 753832879`; that sink was
verified on the Kara bench source (via
`karac __mir-run`), the Rust mirror (`rustc
-O`, and again with overflow checks on), the
C mirror (`clang -O3`) and the Python
mirror. The Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 2.7-3.3, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 53 ms, Rust 55 ms (54 ms overflow-
checks), C 48 ms, Python 1711 ms. Sinks
identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
