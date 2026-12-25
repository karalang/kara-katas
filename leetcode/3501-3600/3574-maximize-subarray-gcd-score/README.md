# 3574. Maximize Subarray GCD Score

You are given an array `nums` of positive
integers and an integer `k`. You may perform
at most `k` operations, each operation
doubling one element of `nums`, and each
element may be doubled at most once. After
the operations, choose a contiguous
subarray; its score is its length multiplied
by the gcd of its elements. Return the
maximum score achievable over all choices of
operations and subarray.

```
nums = [2,4], k = 1 -> 8
nums = [3,5,7], k = 2 -> 14
nums = [5,5,5], k = 1 -> 15
```

In the first example, doubling the `2`
gives `[4,4]`, whose gcd is `4`, so the
whole array scores `2 * 4 = 8`. In the
second, doubling `3` and `7` gives
`[6,5,14]`; no multi-element subarray
there has gcd above `1`, but the doubled
singleton `[14]` scores `14`, and nothing
beats it. In the third, one doubling
cannot raise the gcd of all three `5`s
(that would need all three doubled), and
a pair with only one element doubled
keeps gcd `5`, so the whole array's
`3 * 5 = 15` wins.

**Constraints:** `n <= 1500`, every value in
`nums` is positive and at most `10^9`, and
`1 <= k <= n`. Each arm is `fn
max_gcd_score(nums: ref Vec[i64], k: i64) ->
i64` (the solution arm as
`Solution.max_gcd_score`; the brute arm as
`max_gcd_score_brute`). Scores fit
comfortably in `i64`: length at most `1500`
times a gcd of at most `2 * 10^9`.

## Approaches

One observation drives two of the three
arms. Doubling elements can only multiply a
subarray's gcd by `2`, never more, and it
does so exactly when every element attaining
the minimum 2-adic valuation (the exponent
of `2` in its factorization) inside the
subarray is doubled: doubling never touches
the odd part of the gcd, and the power of
two dividing the gcd is the minimum
valuation, which rises by one exactly when
all minimum-valuation elements are doubled.
Doubling any other element is wasted. So a
subarray's best achievable gcd is twice its
plain gcd when the count of minimum-
valuation elements fits in the budget `k`,
and its plain gcd otherwise. The star arm
maintains that count incrementally while
expanding each left end; the Solution arm
rebuilds each subarray explicitly and
recomputes its gcd from scratch; the brute
arm ignores the observation entirely and
enumerates doubling subsets literally, so
the differential can check all three against
an independent subset-enumeration oracle.

| file | mechanism |
|---|---|
| `max_gcd_score.kara` ★ | precompute every element's 2-adic valuation once; for each left end, expand the right end maintaining the running gcd, the minimum valuation seen, and how many elements attain it; the subarray scores `length * (2 * gcd)` when that count is at most `k` and `length * gcd` otherwise; `O(n^2)` gcd steps |
| `max_gcd_score_solution.kara` | the Solution template's arm: enumerate every subarray, rescan it for its minimum valuation and the count attaining it, build an explicitly modified copy with those minimum-valuation positions doubled when the count fits in `k`, recompute the copy's gcd from scratch, and score `length * gcd`; nothing is maintained incrementally across subarrays; `O(n^3)` elementary steps |
| `max_gcd_score_brute.kara` | the statement literally: every subset of positions of size at most `k` is enumerated as a bitmask, the doubled array is built explicitly, and every contiguous subarray of it is scored as length times its literal running gcd; no valuation reasoning at all; `O(2^n * n^2)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (recursive enumeration of every choice of at most `k` positions to double, building the modified array element by element, then scoring every subarray by its literal gcd; no valuations), fourteen more properties, and an exhaustive sweep of every length-4 array over `[1,2,3,4,6]` at every budget plus the structured harness cases |

Idiomatic probing notes. There is no
standard-library gcd to call: probed
directly, a bare `gcd(12, 18)` fails with
`error[E0100]: undefined name 'gcd'` and
`x.gcd(18)` on an `i64` fails with
`error[E0236]: no method 'gcd' on type
'i64'`, so Euclid's algorithm is written out
by hand in every arm, the oracle, and every
bench mirror. Probed and working as written:
bitmask subset enumeration with `1 << n`,
`(mask >> i) & 1 == 1`; recursion carrying
`cur: mut ref Vec[i64]` and `best: mut ref
i64`, called with `mut cur, mut best`, with
`cur.pop()` bound to `_popped` to undo a
choice; `and` / `or` / `not` spellings (the
C-style `&&` is rejected with a message
naming `and`); a `Vec[(Vec[i64], i64)]` of
harness cases read as `cases[i].0` and
`cases[i].1`; tuple returns `(Vec[i64],
i64)` for generated cases; and the
`Solution.max_gcd_score(nums, k)` call on
the empty `struct Solution {{}}`. No silent
workarounds were needed.

All three arms print the same 3 lines. The
first line is the answers of the three
examples above (`8`, `14`, `15`) plus
extras, in order: the singleton `[1]` with
`k = 1`; `[2,2]` with `k = 1` (only one of
the two minimum-valuation elements can be
doubled, so the whole array keeps gcd `2`)
and with `k = 2` (both doubled, gcd `4`);
`[6,6,6]` with `k = 2` (a doubled pair beats
the whole array) and `k = 3`; `[4,4,4,4]`
with `k = 1`; `[12,18,24]` with `k = 1`
(doubling `18` alone would double the whole
gcd, but a doubled singleton still wins);
five `3`s with `k = 2` (the whole array
wins); `[10,15,20,25]` with `k = 3` (two
minimum-valuation elements, `15` and `25`);
`[8,12,20,28]` with `k = 2` (three minimum-
valuation elements, more than the budget);
and two copies of `10^9` with `k = 1`, at
the constraint ceiling: `8 14 15 2 4 8 24 36
16 48 15 50 56 2000000000`; a big case
folding the answer for every length-5 array
over the values `[1,2,3,4,6]` (3125 arrays),
with `k = 1 + (a+b+c+d+e) % 5` from the
digit indices so every budget `1..5` occurs
(`big case: checksum 701649745`); and 1000
random cases from the LCG (seed `3574`: `n`
uniform in `1..8`, `k` uniform in `1..n`,
values uniform in `1..24`, small enough for
the brute arm's subset enumeration) (`1000
random cases: checksum 740982929`). Every
checksum folds each answer as `check =
(check * 131 + got % 1000000007) %
1000000007`. `max_gcd_score.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with the star or
Solution arms: it recursively enumerates
every choice of at most `k` positions to
double, building the modified array one
element at a time (where the brute arm
enumerates subsets as bitmasks), and at each
complete choice scores every contiguous
subarray by its literal running gcd. No
valuations anywhere in the oracle. Cases are
1000 random cases from the LCG (seed `3574`,
the same generation as the harness), plus an
exhaustive sweep of every length-4 array
over `[1,2,3,4,6]` at every budget `k` in
`1..4`, the structured harness cases, all-
equal arrays, and singletons, each checked
on all three arms.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `8`, `14` and `15`, on the star arm |
| P6 | bounds: the answer is at least a doubled singleton (`2 * max`), at least the undoubled whole array (`n * gcd`), and at most `2 * n * max` |
| P7 | reversing the array preserves the answer |
| P8 | a larger budget never hurts: `f(k+1) >= f(k)`, capped at `n` |
| P9 | scaling every value by `3` scales the answer by `3` |
| P10 | scaling every value by `2` scales the answer by `2` (every valuation rises together, so minimum-valuation counts are unchanged) |
| P11 | appending an element never hurts |
| P12 | no arm mutates the caller's `nums` |
| P13 | each generated case is in the valid domain: `n` in `1..8`, `k` in `1..n`, values in `1..24` |
| P14 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P15 | every length-4 array over `[1,2,3,4,6]` at every budget, plus the structured cases, all arms against the oracle |
| P16 | all-equal arrays answer `x * max(n, 2k)` (a doubled block of length `k` against the whole array), for `x` in `[3,6]`, `n` in `1..6`, every `k` |
| P17 | a singleton `[x]` with `k = 1` answers `2x`, including `x = 10^9` |

All 21,592 checks pass: `1000 cases:
checksum 740982929, 21592 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases of `n =
1500` with `k = 750` generated in the loop
from the LCG (seed `3574`, continuing across
cases): each value combines two draws as `1
+ (hi * 32768 + lo) % 1000000000`.
Generation is inside the timed region for
every implementation. The sink folds every
answer as `check = (check * 131 + got %
1000000007) % 1000000007`. Every
implementation prints `20 cases: checksum
802867802`; that sink was verified on the
Kara bench source (via `karac __mir-run`),
the Rust mirror (`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror. The Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.4-4.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 232 ms, Rust 229 ms (222 ms overflow-checks), C 205 ms, Python 9224 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
