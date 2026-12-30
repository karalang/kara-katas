# 3654. Minimum Sum After Divisible Sum Deletions


You are given an integer array `nums`
and an integer `k`. You may repeatedly
choose any contiguous subarray of
`nums` whose sum is divisible by `k`
and delete it; after each deletion,
the remaining elements close the gap.
Return the minimum possible sum of
`nums` after performing any number of
such deletions.

```
nums = [1,1,1], k = 2 -> 1
nums = [3,1,4,1,5], k = 3 -> 5
```

In the first example, delete
`nums[0..1] = [1, 1]`, whose sum is 2,
leaving `[1]`. In the second, delete
`nums[1..3] = [1, 4, 1]`, whose sum
is 6, leaving `[3, 5]`, then delete
`[3]`, leaving `[5]`.

**Constraints:** `1 <= nums.length <=
10^5`, `1 <= nums[i] <= 10^6`, `1 <= k
<= 10^5`. The total is at most `10^11`,
so answers fit comfortably in an
`i64`, and the arms' sentinel `4 *
10^14` sits safely above any total.
Each arm is `fn min_array_sum(nums:
ref Vec[i64], k: i64) -> i64` (the
solution arm as
`Solution.min_array_sum`; the brute
arm as `min_array_sum_brute`). The
arms also answer the degenerate cases
outside the constraints: an empty
array answers 0 and `k < 1` answers
-1.

The key observation is that a deletion
sequence is a choice of survivors.
What is kept is a subsequence whose
gaps -- before the first kept
element, between kept elements, and
after the last -- each sum to a
multiple of `k`. No deletion can
straddle a kept element, since kept
elements are present throughout, so
every gap is deleted in divisible
pieces and its total is divisible;
conversely, any subsequence with
divisible gaps is reachable by
deleting each gap, in pieces or
whole. Merging after a deletion is
exactly a gap whose pieces were
deleted in some order. So with `f(i)`
the answer for the first `i`
elements, either `nums[i - 1]` is
kept, giving `f(i - 1) + nums[i - 1]`,
or it ends a deleted gap, giving
`f(j)` for some `j < i` whose prefix
sum matches the `i`-th prefix sum
modulo `k`. The answer also keeps the
total's remainder modulo `k`, since
everything deleted is a multiple of
`k`, and it is 0 exactly when the
total itself is divisible.

## Approaches


The star arm scans left to right
keeping only `cur = f(i)` and a table
`dp[r]` of the best `f(j)` seen at
prefix remainder `r`. The invariant
`cur % k` equals the current prefix
remainder -- keeping an element
preserves it, and falling to `dp[r]`
lands on an earlier `f(j)` with that
remainder -- so no prefix sum is ever
formed: add `x`, reduce modulo `k`,
and let `cur` fall to `dp[r]` if that
is smaller, which is deleting the gap
back to the best matching prefix.
`dp[r]` then becomes `cur`, no larger
than the entry it replaces, so `f`
values at one remainder never
increase and one slot per remainder
suffices. The Solution arm scans
right to left instead: `g(i)`, the
answer for the suffix starting at
`i`, is the cheaper of keeping
`nums[i]` and deleting a gap that
opens at `i`, and a `Map` from prefix
remainder to the best `g(t)` seen so
far answers the gap option in one
lookup, with each endpoint offered
only to strictly earlier starts so no
empty gap is deleted. Only remainders
that occur get entries, where the
star arm pays for all `k` slots; the
price is hashing every prefix
remainder and carrying the prefix
array. The brute arm is the statement
literally: the state is the bitmask
of elements still present, every
contiguous run of the surviving
sequence whose sum is divisible by
`k` is deleted and the rest recursed
on, deleting nothing is always a
candidate, and results are memoized
by mask. It assumes nothing about
gaps or prefix remainders, which is
what lets it validate the other arms'
modelling. The differential checks
all three against an independent
oracle that builds the prefix sums
and the full `f(0..n)` table, finding
each gap by scanning every earlier
`j` for a matching remainder.

| file | mechanism |
|---|---|
| `min_array_sum.kara` ★ | forward scan, `cur = f(i)` with the invariant `cur % k` = current prefix remainder, one `dp` slot per remainder in a `Vec` of length `k`, `cur` falling to `dp[r]` deletes the best matching gap; `O(n + k)` time, `O(k)` space |
| `min_array_sum_solution.kara` | the Solution template's arm: right-to-left suffix scan over explicit prefix sums, `Map[i64, i64]` from remainder to best suffix answer seen, endpoints offered only to earlier starts; expected `O(n)` time, `O(n)` space |
| `min_array_sum_brute.kara` | literal definition: recursion over the bitmask of surviving elements, deleting every divisible contiguous run of the surviving sequence, memoized by mask; exponential, small arrays only |
| `differential.kara` | the three arms against an independent oracle (prefix sums plus the full `f` table, each gap found by scanning every `j` -- no remainder table, no suffix map, no deletion enumeration), twenty-two properties in all, plus the structured harness cases, degenerate inputs, arrays at the `n = 10^5` ceiling, the 200 big-case arrays, and the 1000 random cases |

Idiomatic probing notes. Iterating
the borrowed array with `for x in
nums`, `cur.min(dp[r])`, and
`Vec.filled(k, sentinel)` in the star
arm; `Map[i64, i64]` with
`best.get(r).unwrap_or(sentinel)`,
indexing assignment `best[r] = g`,
and the reversed range `for i in
(0..n).rev()` in the Solution arm;
and bit tests `mask & (1 << i)`,
building a segment mask with `seg |=
1 << b`, clearing it with `mask ^
seg`, and recursion carrying `mut ref
Vec[i64]` memo in the brute arm were
all probed with `karac check` and
runs and work as written. No gaps
(classification: none).

All three arms print the same 3 lines.
The first line is the two examples (1,
5) plus extras, in order: a single
divisible element (0); a single
element that cannot go (5); `k = 1`
(0); a pair summing to `k` (0); a
pair with no divisible subarray (5);
`[1, 2, 3]` at `k = 3` (0) and at
`k = 6`, where only the whole array
goes (0); deleting a pair of fours
(4); both sevens going around a one
(1); four ones at `k = 2` (0) and
five ones (1); both sixes going
around a one (1); the whole
`[3, 3, 3]` at `k = 9` (0); no
divisible subarray at all (60); two
pairs each summing to 5 (0); deleting
`[2, 1]` twice (2); the value and `k`
ceilings together (0), and with a one
beside them (1); four fives at
`k = 10` (0); `[1, 2, 4, 8]` at
`k = 15`, where only the whole array
goes (0); `[8, 1]` and `[1, 8]` at
`k = 9` (0); both fours going around
three ones (3); and a merge, deleting
`[3, 1]` so the twos close ranks and
delete together, leaving 5: `1 5 0 5
0 0 5 0 0 4 1 0 1 1 0 60 0 2 0 1 0 0
0 3 5`; a big case folding 200
deterministic arrays of length 10,
`k = 1 + 7t % 11` and `nums[i] = 1 +
(5i + 3t + i * t) % 17` for `t` in
`0..200` (`big case: checksum
360948909`); and 1000 random cases
from the LCG (seed `3654`: length
uniform in `1..11`, `k` uniform in
`1..8`, values uniform in `1..12`,
small enough for the brute arm's
deletion enumeration, with 311 of the
1000 answers equal to 0) (`1000 random
cases: checksum 730090604`). Every
checksum folds an answer as `check =
(check * 131 + ans) % 1000000007`;
answers are never negative, so no
offset is needed. `min_array_sum.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential


`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no mechanism
with any arm: it builds the prefix
sums and the full table `f(0..n)`,
where `f(i)` is the cheaper of keeping
`nums[i - 1]` and deleting a gap back
to any `j < i` with `(pref[i] -
pref[j]) % k == 0`, found by scanning
every `j`. It does share the gap
modelling with the star and Solution
arms; the brute arm, which deletes
contiguous runs of the surviving
sequence literally, is what validates
that modelling against the statement,
and it agrees with the oracle on every
case. Cases are 1000 random cases from
the LCG (seed `3654`, the same
generation as the harness), the 200
deterministic big-case arrays, the
structured harness cases, degenerate
inputs (the empty array, `k = 0`, a
zero element), and arrays at the
length ceiling (ones at `k = 99999`
answering 1, the value ceiling at
`k = 100000` answering 0, and a varied
array at `k = 99991` where the star
and Solution arms must agree; brute
arm excluded, since its enumeration is
for small arrays). The checksum folds
in each oracle answer as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal deletion check) |
| P4 | the arms agree with each other |
| P5 | the examples, 1 and 5 |
| P6 | the answer is between 0 and the total, with the total's remainder |
| P7 | the answer is 0 exactly when the total is divisible by `k` |
| P8 | at `k = 1` the answer is 0 |
| P9 | scaling every value and `k` by 3 scales the answer by 3 |
| P10 | reversing the array changes nothing |
| P11 | appending a divisible element (`2k`) changes nothing |
| P12 | prepending a divisible element (`2k`) changes nothing |
| P13 | appending 7 raises the answer by at most 7, keeping the new total's remainder |
| P14 | raising the first element by `k` raises the answer by 0 or by `k` |
| P15 | solving the two halves separately bounds the answer |
| P16 | the star arm is deterministic |
| P17 | each generated case is in the valid domain |
| P18 | the structured harness cases, all arms against the oracle |
| P19 | the 200 big-case arrays, all arms against the oracle, folding to the harness big checksum |
| P20 | degenerate inputs against the oracle, and arrays at the `n = 10^5` ceiling on the star and Solution arms |
| P21 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P22 | zero and nonzero answers both actually occur among the random cases (311 and 689) |

All 16,700 checks pass: `1000 cases:
checksum 730090604, 16700 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks


The bench runs the ★ arm on 120 cases
generated in the loop. Each case has
`n = 25000` values drawn from the LCG
seeded `3654` (`state = (state *
1103515245 + 12345) % 2147483648`,
draw `state / 65536`), continuing
across cases. The first draw of a case
sets `k = 500 + draw % 1000`, so `k`
varies between 500 and 1499 and no
implementation can specialize the
remainder operation to a constant
divisor; each value is then `1 + draw
% 1000000`, which the draw's range
caps at 32768. Answers land in the
thousands to tens of thousands: the
remainder table is small enough to
stay hot, and the work is the
per-element remainder and table fall,
on top of the same generation loop
every implementation runs. Generation
is inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + ans)
% 1000000007`. Every implementation
prints `120 cases: checksum
272996277`; that sink was verified on
the Kara bench source (`karac check`
and `karac __mir-run`), the Rust
mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror.
The Kara bench binary is built and
measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.4, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 42 ms |
| Rust (`rustc -O`) | 44 ms |
| Rust (`rustc -O`, overflow-checks) | 43 ms |
| C (`clang -O3`) | 38 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.60 s |
