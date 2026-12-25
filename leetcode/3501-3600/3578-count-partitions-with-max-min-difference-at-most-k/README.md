# 3578. Count Partitions With Max-Min Difference at Most K

You are given an array `nums` of integers
and an integer `k`. Partition `nums` into
one or more non-empty contiguous segments
so that in every segment, the difference
between the maximum and the minimum
element is at most `k`. Return the number
of such partitions, modulo `10^9 + 7`.

```
nums = [9,4,1,3,7], k = 4 -> 6
nums = [3,3,4], k = 0 -> 2
```

In the first example, look at the last
segment: it can be `[7]` alone, leaving
`[9,4,1,3]`, which has 4 valid partitions,
or `[3,7]` (difference `4`), leaving
`[9,4,1]`, which has 2; a longer last
segment has difference at least `6`. So
the answer is `4 + 2 = 6`. In the second,
every segment must be constant, so the
`4` stands alone and the two `3`s may
stay together or split: `[3,3]|[4]` and
`[3]|[3]|[4]`, giving `2`.

**Constraints:** `2 <= n <= 5 * 10^4`,
`1 <= nums[i] <= 10^9`, and
`0 <= k <= 10^9`. Each arm is `fn
count_partitions(nums: ref Vec[i64], k:
i64) -> i64` (the solution arm as
`Solution.count_partitions`; the brute arm
as `count_partitions_brute`). Counts are
taken modulo `10^9 + 7` in every arm; the
true count can be as large as `2^(n-1)`.

## Approaches

Let `dp[i]` be the number of valid
partitions of the first `i` elements, with
`dp[0] = 1` for the empty prefix. The last
segment of a partition of the first `i`
elements starts at some `j < i`, and it is
valid exactly when `max - min` over
`nums[j..i]` is at most `k`. Extending a
segment leftwards can only widen its
`max - min`, so for each right end the
valid starts form a contiguous range, and
`dp[i]` is the sum of `dp[j]` over that
range. The star arm maintains the range
with a sliding window -- two monotonic
deques hold the window's minimum and
maximum, the left edge only moves forward,
and prefix sums of `dp` turn the range sum
into one subtraction. The Solution arm
keeps the same `dp` but rebuilds the range
from scratch at every right end, walking
the start leftwards with a running minimum
and maximum. The brute arm ignores `dp`
entirely and enumerates cut subsets
literally, so the differential can check
all three against an independent
first-segment recursion oracle.

| file | mechanism |
|---|---|
| `count_partitions.kara` ★ | sliding window over the right end: monotonic `VecDeque`s of indices hold the window minimum and maximum (each index enters and leaves each deque once), `left` advances while `max - min > k`, and `dp[i]` is a prefix-sum subtraction over the valid starts `left..i-1`; `O(n)` time |
| `count_partitions_solution.kara` | the Solution template's arm: the same `dp`, but for each right end the last segment's start walks leftwards maintaining the running minimum and maximum, adding `dp[j]` while `max - min <= k` and stopping at the first start that breaks the bound; no deques, no window, no prefix sums; `O(n^2)` worst case |
| `count_partitions_brute.kara` | the statement literally: every subset of the `n - 1` gaps is enumerated as a bitmask (a set bit is a cut), each resulting segment is rescanned for its literal minimum and maximum, and the partition counts exactly when every segment has `max - min <= k`; no `dp` table at all; `O(2^n * n)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (recursion on the first segment: try every end for the segment starting at the current position, rescan it literally for its minimum and maximum, count one for the empty suffix; no `dp` table, no window), eighteen properties in all, and an exhaustive sweep of every length-4 array over `[1,2,4,7]` at every `k` in `0..6` plus the structured harness cases |

Idiomatic probing notes. `VecDeque` is
the natural spelling for the monotonic
deques and it works as written:
`VecDeque.new()`, `push_back`, `pop_back`,
`pop_front`, `front`, `back`, `is_empty`,
`get`, `contains`, `clear`, and indexing
`d[0]` all probed working. The end
accessors and pops return `Option` (a
probe printed `Some(3)`), and both
spellings used in the star arm work:
`while let Some(b) = minq.back()` with a
`pop_back()` inside the loop body, and
`*maxq.front().unwrap()` for the window
extremes. Two natural construction
spellings do not work: an empty literal,
`let mut d: VecDeque[i64] = [];`, fails
with `error[E0200]: expected
'VecDeque[i64]', found 'Vec[<error>]'`,
and `VecDeque.from([1, 2, 3])` fails with
`error[E0236]: no associated function
'from' on type 'VecDeque'`, whose message
points at `collect` or `VecDeque.new()`
plus `push_back` -- the form used here. Ledger row
B-2026-12-24-2 cites this gap.
For extrema, `v.min()` on a `Vec` fails
with `error[E0236]: no method 'min' on a
collection: 'min' is an iterator method, so
write '.iter().min()'`, and
`v.iter().min()` duly returns `Some(1)`;
the scalar spellings `a.min(b)` and
`min(a, b)` both work, and the Solution
arm uses the free `min` / `max`. The
leftwards walk is `(0..i).rev()`, probed
working; note `5..0` is silently empty, so
the `.rev()` spelling matters. No silent
workarounds were needed.

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (`6`, `2`) plus extras, in
order: the singleton `[1]` with `k = 0`;
`[5,5]` with `k = 0` (the pair may stay
together or split); `[5,6]` with `k = 0`
(forced to split) and with `k = 1` (either
way); `[1,2,3]` with `k = 1` (any pair may
stay, the whole may not) and with `k = 2`
(every partition); `[3,1,2]` with `k = 1`
(only the last pair may stay); four `4`s
with `k = 0` (every partition of four
equal elements); `[1,9,1,9]` with `k = 0`
(only singletons) and with `k = 8` (every
partition); the first example with
`k = 100` (every partition of five);
`[2,2,1,2]` with `k = 0` (only the leading
pair may stay) and with `k = 1` (every
partition); and `[10^9,1]` with `k` one
below the difference (forced to split) and
with `k` equal to it (either way), at the
constraint ceiling: `6 2 1 2 1 2 3 4 2 8 1
8 16 2 8 1 2`; a big case folding the
answer for every length-5 array over the
values `[1,2,4,7,9]` (3125 arrays), with
`k = (a+b+c+d+e) % 7` from the digit
indices so every `k` in `0..6` occurs
(`big case: checksum 894881766`); and 1000
random cases from the LCG (seed `3578`:
`n` uniform in `2..9`, `k` uniform in
`0..6`, values uniform in `1..9`, small
enough for the brute arm's subset
enumeration) (`1000 random cases: checksum
107293827`). Every checksum folds each
answer as `check = (check * 131 + got %
1000000007) % 1000000007`.
`count_partitions.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with the star
or Solution arms and no `dp` table with
either: it recurses on the first segment
instead of the last, trying every end for
the segment starting at the current
position and rescanning that segment
literally for its minimum and maximum
(where the brute arm enumerates cut
subsets as bitmasks), counting one for the
empty suffix. Cases are 1000 random cases
from the LCG (seed `3578`, the same
generation as the harness), plus an
exhaustive sweep of every length-4 array
over `[1,2,4,7]` at every `k` in `0..6`,
the structured harness cases, all-equal
arrays, and singletons and pairs with
closed forms, each checked on all three
arms where applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `6` and `2`, on the star arm |
| P6 | bounds: the answer is at least `1` (all singletons always counts) and at most `2^(n-1)` (every cut subset; small `n`, so the modulo never wraps) |
| P7 | reversing the array preserves the answer |
| P8 | a larger `k` never hurts: `f(k+1) >= f(k)` |
| P9 | shifting every value by the same constant (`+10`) preserves the answer |
| P10 | scaling every value and `k` by `3` preserves the answer |
| P11 | `k` reaching the whole array's range makes every partition valid: the answer is `2^(n-1)` |
| P12 | all-equal arrays answer `2^(n-1)` at any `k`, for values in `[1,5]`, `n` in `1..6`, `k` in `[0,3]` |
| P13 | appending an element never hurts (every old partition extends by a singleton segment) |
| P14 | no arm mutates the caller's `nums` |
| P15 | each generated case is in the valid domain: `n` in `2..9`, `k` in `0..6`, values in `1..9` |
| P16 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P17 | every length-4 array over `[1,2,4,7]` at every `k` in `0..6`, plus the structured cases, all arms against the oracle |
| P18 | a singleton `[x]` answers `1`, including `x = 10^9`; a pair `[x,y]` answers `2` exactly when `k` reaches `|x-y|`, and `1` one below it |

All 19,472 checks pass: `1000 cases:
checksum 107293827, 19472 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 40 cases of
`n = 50000` (the constraint ceiling) with
`k = 50` generated in the loop from the
LCG (seed `3578`, continuing across
cases): each value is `1 + draw % 100`, so
values lie in `1..100` and the sliding
window stays wide against `k = 50`.
Generation is inside the timed region for
every implementation. The sink folds every
answer as `check = (check * 131 + got %
1000000007) % 1000000007`. Every
implementation prints `40 cases: checksum
719374336`; that sink was verified on the
Kara bench source (via `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The
Go mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 2.7-3.3, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 97 ms, Rust 105 ms (106 ms overflow-
checks), C 93 ms, Python 2674 ms. Sinks
identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
