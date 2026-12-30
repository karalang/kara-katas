# 3685. Subsequence Sum After Capping Elements


You are given an integer array `nums` of
length `n` and an integer `k`. For each cap
`x` from `1` to `n`, replace every element by
`min(nums[i], x)` and determine whether some
subsequence of the capped array sums to
exactly `k`. Return a boolean array whose `x -
1` entry is that answer for cap `x`.

```
nums = [4, 3, 2, 4], k = 5 -> [false, false, true, true]
nums = [1, 2, 3, 4, 5], k = 3 -> [true, true, true, true, true]
```

In the first example, cap `1` gives `[1, 1, 1,
1]`, whose subsequence sums reach only `4`,
and cap `2` gives `[2, 2, 2, 2]`, whose sums
are all even, so `5` is impossible at both.
Cap `3` gives `[3, 3, 2, 3]` and `3 + 2 = 5`;
cap `4` is the array itself and `3 + 2 = 5`
again. In the second example `3` is made at
every cap: three capped `1`s at `x = 1`, `1 +
2` at `x = 2`, and the element `3` itself from
`x = 3` on.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are `1 <=
nums.length <= 4000`, `1 <= nums[i] <=
nums.length` and `1 <= k <= 4000`. Each arm is
`fn subsequence_capping(nums: ref Vec[i64], k:
i64) -> Vec[bool]` (the solution arm as
`Solution.subsequence_capping`; the brute arm
as `subsequence_capping_brute`). The arms also
answer the empty array with the empty array,
`k = 0` with all true (the empty subsequence)
and `k < 0` with all false, all outside the
constraints, and values past `n` simply stay
capped at every `x`.

The whole problem is noticing how the capped
array splits at each cap. Elements below `x`
keep their own values; every other element is
exactly `x`. So a subsequence at cap `x` sums
to some sum made from the small elements plus
`t` copies of `x`, where `t` is at most the
number of capped elements -- and as `x` grows
by one, only the elements equal to the old cap
change sides, joining the small elements. One
subset-sum table over the small elements,
grown element by element as the cap sweeps up,
therefore answers every cap: `k` is reachable
at `x` exactly when `k - t * x` is in the
table for some allowed `t`. The trap is that
the answer is not monotone in `x`: `[3, 3, 3]`
with `k = 2` answers `[true, true, false]`,
made by two capped `1`s and by one capped `2`,
then lost when nothing is capped any more.
Rebuilding the table from scratch per cap, or
enumerating subsets, also works but throws the
split away.

## Approaches


The star arm sorts once and sweeps the cap
upward: before answering cap `x` it folds
every element below `x` into an incremental
subset-sum table `dp` (each element enters
exactly once, descending-sum update), counts
the remaining capped elements, and checks
`dp[k - t * x]` over `t = 0..capped` with `t *
x <= k`. The Solution arm shares nothing
across caps: for each `x` it builds a fresh
subset-sum table over the whole capped array
(`min(*v, x)` per element) and reads off
`dp[k]`. The brute arm maintains no table at
all: for each cap it builds the capped array
in full and recurses over it, branching on
taking or skipping each element while carrying
the sum still needed, so every subset is
tried. The differential checks all three
against an independent oracle that neither
sweeps, tabulates nor enumerates: for each cap
it keeps the set of achievable sums itself,
adding a shifted copy of the set per capped
element, and answers whether `k` is in the
set.

| file | mechanism |
|---|---|
| `subsequence_capping.kara` ★ | sort once, sweep `x = 1..n`: fold elements `< x` into an incremental subset-sum `dp` (each element once), then check `dp[k - t * x]` for `t` up to the capped count; `O(n * k)` time, `O(n + k)` space |
| `subsequence_capping_solution.kara` | the Solution template's arm: a fresh subset-sum DP over the whole capped array for each cap, no sharing across caps; `O(n^2 * k)` time, `O(k)` space |
| `subsequence_capping_brute.kara` | literal subset enumeration per cap: build the capped array, recurse take-or-skip carrying the sum still needed, no DP table; `O(n * 2^n)` time, `O(n)` space, small cases only |
| `differential.kara` | the three arms against an independent oracle (per-cap set of achievable sums, shifted-copy union -- no sweep, no table, no enumeration), twenty-five properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `nums.sorted()` on a
`ref Vec[i64]`, `Vec.filled(n, false)` and
`Vec.filled(k + 1, false)` for `Vec[bool]`
answers and tables, indexed `dp` reads and
writes, `Vec[bool]` equality against a boolean
literal, and `f"{*b}"` printing `true`/`false`
in the harness in the star arm; `min(*v, x)`
over `nums.iter()` in the Solution and brute
arms; plain recursion returning the `or` of
the take and skip branches in the brute arm;
and `Set[i64]` with `insert`, `contains` and
iteration over the achievable sums
(snapshotted into a `Vec` before inserting the
shifted copy), `nums.contains(n)`,
`nums.clone()` and `Vec.filled(n, 1)` /
`Vec.filled(n, n)` for the constructed
property inputs in the differential were all
probed with `karac check` and runs and work as
written. The oracle's `Set` is only ever
tested for membership of `k` and grown by
union, so no output depends on hash order. No
gaps (classification: none).

All three arms print the same 3 lines. The
first line is the two examples plus extras,
each case space-separated with cases separated
by ` | ` (an empty answer as `[]`): the
examples `[4, 3, 2, 4]` with `k = 5` and `[1,
2, 3, 4, 5]` with `k = 3`; the empty array; a
lone `1` and a lone `2`; three `5`s with `k =
3` and `k = 4`; four `1`s with `k = 3`; four
`4`s with `k = 6`; a mixed `[3, 1, 4, 1]` with
`k = 4`; three `2`s with `k = 5`; six `6`s
with `k = 12`; `[1, 2, 3]` with `k = 6` and `k
= 7`; two `10`s, past `n`, with `k = 2`; three
`3`s with `k = 2`, the non-monotone case; `[2,
3, 7, 8]` with `k = 10`; and a lone `1` with
`k = 2`: `false false true true | true true
true true true | [] | true | true | true false
true | false true false | true true true true
| false true true false | true true true true
| false false false | false true true true
false true | false false true | false false
false | true true | true true false | false
false false true | false`; a big case of 200
deterministic cases, case `t` of length `1 + t
% 14` with element `i` equal to `1 + (37 * t +
53 * i) % n`, spanning `1..n` with duplicates,
and `k = 1 + (29 * t) % 25` (`big case:
checksum 782696718`); and 1000 random cases
from the LCG (seed `3685`: length uniform in
`1..12`, each element uniform in `1..n`, `k`
uniform in `1..20` -- 700 cases have a true
entry, 787 a false entry, 487 are mixed, 213
are all true, 300 all false, 307 have `k <=
n`, 693 have `k > n`, 82 are singletons, 845
contain a duplicate, 703 contain the value `n`
and 50 have `k = 1`) (`1000 random cases:
checksum 840331149`). Every checksum folds
each output entry as `1` for true and `0` for
false, in order, as `check = (check * 131 + x)
% 1000000007`. `subsequence_capping.py`
mirrors the ★ arm and its output is byte-
identical.

## Differential


`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it neither
sweeps caps over a sorted array with an
incremental table as in the star arm, rebuilds
a subset-sum table per cap as in the Solution
arm, nor enumerates subsets as in the brute
arm. For each cap it keeps the set of
achievable sums itself -- starting from `{0}`,
each capped value adds a shifted copy of the
set with sums past `k` dropped -- and answers
whether `k` is in the set, so no table is ever
indexed by sum. Cases are 1000 random cases
from the LCG (seed `3685`, the same generation
as the harness), the 200 deterministic big
cases, the structured harness cases, and
degenerate and out-of-constraint inputs (the
empty array, `k = 0`, `k = -1`, `k` far past
any capped total, and values at the `4000`
bound). The checksum folds each oracle output
entry as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | one answer per cap, so the length is `n` |
| P7 | at `x = 1` every element is `1`, so the answer is true exactly when `k <= n` |
| P8 | past the capped total the answer is false, at the capped total it is true, and `k > n * x` is false |
| P9 | reversing the input changes nothing |
| P10 | rotating the input changes nothing |
| P11 | appending an element keeps every true answer at caps up to the old `n` |
| P12 | an all-ones array answers `k <= n` at every cap |
| P13 | an all-`n` array caps to all `x`, so `k` is made exactly when `x` divides `k` with quotient at most `n` |
| P14 | an element equal to `k` makes every cap `x >= k` true |
| P15 | `k = 1` is made at cap `x` exactly when `x = 1` or some element is already `1` |
| P16 | the star arm is deterministic |
| P17 | each generated case is in the valid domain |
| P18 | complement: when `k` is made at cap `x`, so is the capped total minus `k` |
| P19 | sorting the input changes nothing |
| P20 | `k = 0` is true at every cap and `k = -1` false at every cap |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | true and false entries, mixed, all-true and all-false answers, `k` on both sides of `n`, singletons, duplicates, the value `n` and `k = 1` all actually occur among the random cases (700, 787, 487, 213, 300, 307, 693, 82, 845, 703 and 50) |

All 19,697 checks pass: `1000 cases: checksum
840331149, 19697 checks over 3 arms: 0
failures`. The checksum folds each oracle
output entry as in the harness.

## Benchmarks


The bench runs the ★ arm on 64 cases generated
in the loop. The LCG seeded `3685` (`state =
(state * 1103515245 + 12345) % 2147483648`)
continues across cases, and each case is 200
elements, each element `state % 200 + 1` after
one LCG step, so values span `1..200`. Each
case answers all 200 caps for `k = 500` (sort
once, sweep the cap upward with the
incremental subset-sum table and the capped-
count residue check); generation is inside the
timed region for every implementation. The
sink folds every output entry as `1` for true
and `0` for false, `check = (check * 131 + x)
% 1000000007`. Every implementation prints `64
cases: checksum 359854571`; that sink was
verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust mirror
(`rustc -O`), the C mirror (`clang -O3`,
`qsort` over a stack array with a `char`
table) and the Python mirror. The Kara bench
binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1-2.8, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 9 ms |
| Rust (`rustc -O`) | 10 ms |
| Rust (`rustc -O`, overflow-checks) | 12 ms |
| C (`clang -O3`) | 8 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.36 s |
