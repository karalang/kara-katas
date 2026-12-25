# 3605. Minimum Stability Factor of Array

You are given an array `nums` and
an integer `maxC`. A subarray is
stable when the gcd of its
elements is at least `2` -- a lone
element is stable exactly when it
is at least `2`. The stability
factor of an array is the length
of its longest stable subarray,
or `0` when there is none. You may
modify at most `maxC` elements,
each to any integer. Return the
minimum possible stability factor.

```
nums = [3,5,10], maxC = 1 -> 1
nums = [2,6,8], maxC = 2 -> 1
nums = [2,4,9,6], maxC = 1 -> 2
```

In the first example the whole
array has gcd `1` but the pair
`[5,10]` is stable; one
modification can break that pair
yet still leaves a stable single
element, so the answer is `1`. In
the second, two modifications
leave one of the three elements
untouched and stable, and `0`
would need all three changed. In
the third, modifying the `9`
leaves `[2,4]` and `[6]`, a factor
of `2`, and one modification
cannot hit both stable pairs
`[2,4]` and `[9,6]`, so `1` is out
of reach.

**Constraints:** `1 <= n <= 10^5`,
`1 <= nums[i] <= 10^9`, `0 <= maxC
<= n`. Each arm is `fn
min_stable(nums: ref Vec[i64],
max_c: i64) -> i64` (the solution
arm as `Solution.min_stable`; the
brute arm as `min_stable_brute`).
An empty array answers `0` and a
negative `max_c` is treated as `0`
in every arm.

## Approaches

A modified element is best spent
as a breaker: setting it to `1`
makes every subarray through it
have gcd `1`, so no other value
destroys more stable subarrays.
With that, the answer is at most
`K` exactly when at most `maxC`
breakers hit every stable window
of length `K + 1` -- after the
modifications no stable window of
that length survives, and a longer
stable subarray would contain one,
since a subarray of a stable
subarray is stable (its gcd is a
multiple of the whole's). That
test is monotone in `K`. The star
arm binary-searches `K` and
decides each test by greedy
interval hitting: scan the
length-`(K + 1)` windows left to
right, and whenever a stable
window is not already hit, put the
breaker at its right end, which
hits every later window any other
choice inside it could. Window
gcds come from a sparse table,
`st[j][i]` the gcd of the `2^j`
elements starting at `i`, a
length-`L` window being the gcd
of two overlapping blocks.

The Solution arm finds the stable
windows differently. One pass
maintains the distinct gcds of the
subarrays ending at `i` -- as the
start moves left each gcd divides
the previous one, so there are
only logarithmically many -- each
with the leftmost start achieving
it. From those, `left[i]` is the
leftmost start of a stable
subarray ending at `i` (`i + 1`
when there is none), so the
longest stable subarray ending at
`i` starts at `left[i]` and the
length-`(K + 1)` window ending at
`i` is stable exactly when
`left[i] <= i - K`. Feasibility
for `K` is a greedy jump over the
right end: whenever the window
ending at `i` is stable, spend a
breaker at `i` and jump past it
to the next window lying wholly
after it, still under a binary
search on `K`. The brute arm
assumes none of this: it
enumerates every subset of at
most `maxC` positions, sets those
elements to `1`, and scores the
result literally over all
subarrays. The differential
checks all three against an
independent oracle that scans `K`
upward from `0` and counts the
minimum breakers for each `K` by
dynamic programming over breaker
placements.

| file | mechanism |
|---|---|
| `min_stable.kara` ★ | binary search `K`; each test is greedy interval hitting over the stable length-`(K + 1)` windows (breaker at the right end of the first unhit stable window), window gcds read in O(1) from a sparse table of block gcds; `O(n log n)` time and space |
| `min_stable_solution.kara` | the Solution template's arm: one gcd-interval-compression pass computing `left[i]`, the leftmost start of the longest stable subarray ending at `i` (distinct subarray gcds ending at `i`, each with its leftmost start), then binary search `K` with a greedy jump -- window ending at `i` stable iff `left[i] <= i - K`, breaker at `i`, jump past it; `O(n log n)` time, `O(n)` space |
| `min_stable_brute.kara` | the statement literally: enumerate every subset of at most `maxC` positions as a bitmask, set those elements to `1` (a breaker destroys every stable subarray through it, the most any value can do), score the changed array over all subarrays with the gcd folded element by element, and keep the smallest stability factor; exponential, small arrays only |
| `differential.kara` | the three arms against an independent oracle (scan `K` upward from `0`; for each `K` the minimum breaker count by dynamic programming over breaker placements, segment validity checked by folding every length-`(K + 1)` window's gcd from scratch -- no binary search, no sparse table, no compression, no greedy, no subset enumeration), twenty-one properties in all, plus the structured harness cases, the 200 big-case arrays, degenerate inputs, and value-ceiling arrays of length 2000 |

Idiomatic probing notes. There is
no std gcd in kara: `gcd(a, b)`,
`a.gcd(b)`, `i64.gcd(a, b)` and
`math.gcd(a, b)` were all probed
with `karac check` and are all
undefined (classification: known
duplicate gap B-2026-12-21-3, std
gcd missing, already filed), so
each arm spells out Euclid's
algorithm in its own helper
(`star_gcd`, `sol_gcd`,
`brute_gcd`, and `oracle_gcd` in
the differential) rather than
silently working around it. The
array is a `ref Vec[i64]`
parameter read by direct indexing
with no `ref` marker at call
sites, `Vec.filled(n, 0)` builds
the logs, `left` and DP tables,
block sizes are `1 << j` shifts,
harness cases are `(nums, max_c)`
tuples, and answers print through
`f"{ans}"` collected into a
`Vec[String]` and joined. All of
these checked and ran as written.
No other gaps (classification:
none beyond the gcd duplicate
above).

All three arms print the same 3
lines. The first line is the
answers of the three examples
above (`1`, `1`, `2`) plus extras,
in order: a lone `1` (`0`), a lone
`2` plain (`1`) and changed (`0`),
all ones (`0`), `[6,10,15]` plain
(`2`: the pairs are stable, the
triple has gcd `1`) and with one
change (`1`: break the middle),
four evens at `maxC = 0, 1, 2, 3,
4` (`4`, `2`, `1`, `1`, `0` -- `0`
needs every element changed),
three distinct primes plain (`1`:
only the singles are stable) and
with one change (still `1`),
`[30,42,70,105]` plain (`3`) and
with one change (`2`: the three
stable pairs need two breakers to
hit them all), a pair at the value
ceiling plain (`2`) and changed
(`1`), two stable pairs fenced by
ones at `maxC = 0, 1, 2` (`2`,
`2`, `1`: one breaker cannot hit
both pairs), `[9,6,4]` plain (`2`)
and with the middle broken (`1`),
the empty array (`0`), five primes
with two changes (`1`), `[4,6,9,
12]` with one change (`2`:
breaking the `9` leaves `[4,6]`),
a pair sharing a nine-digit
factor (`2`), and `[6,35,10,15]`
plain (`3`) and with one change
(`1`: break the `10`): `1 1 2 0 1
0 0 2 1 4 2 1 1 0 1 1 3 2 2 1 2 2
1 2 1 0 1 2 2 3 1`; a big case
folding the answers of 200
deterministic arrays of length
`9` -- `nums[i] = 1 + (3i^2 + 7i +
5t) % 12` and `maxC = t % 4`, for
`t` in `0..200` (`big case:
checksum 852328212`); and 1000
random cases from the LCG (seed
`3605`: `n` uniform in `1..9`,
values uniform in `1..12`, and
`maxC` uniform in `0..n`, so
answers `0`, `1` and at least `2`
all recur) (`1000 random cases:
checksum 344691701`). Every
checksum folds an answer as
`check = (check * 131 + ans) %
1000000007`. `min_stable.py`
mirrors the ★ arm and its output
is byte-identical.

## Differential

`differential.kara` holds copies
of the three arms and an
independent oracle. The oracle
shares no mechanism with any arm:
it scans `K` upward from `0` and
returns the first `K` whose
minimum breaker count fits the
budget, counting breakers by
dynamic programming over breaker
placements (`dp[p]`, the fewest
breakers before `p` when `p` is
just after a breaker, transitions
to the next breaker position past
a segment with no stable
length-`(K + 1)` window, segment
validity folded window by window
from scratch). No binary search
with a sparse table, no
gcd-interval compression, no
greedy rightmost choice, and no
subset enumeration. Cases are
1000 random cases from the LCG
(seed `3605`, the same generation
as the harness), the 200 big-case
arrays, the structured harness
cases, degenerate inputs, and
value-ceiling arrays of length
2000 (star and Solution arms only
-- the brute arm enumerates
subsets and the oracle scans `K`
with a quadratic DP).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `1`, `1` and `2`, on the star arm |
| P6 | the answer is between `0` and `n` |
| P7 | one more modification never raises the answer |
| P8 | with `maxC = 0` the answer is the longest stable subarray, computed literally |
| P9 | with `maxC = n` the answer is `0` |
| P10 | reversing the array leaves the answer unchanged |
| P11 | appending a `1` (already a breaker) leaves the answer unchanged |
| P12 | prepending a `1` leaves the answer unchanged |
| P13 | the answer is `0` exactly when the count of elements at least `2` is at most `maxC` |
| P14 | doubling the array never lowers the answer |
| P15 | dropping the last element never raises the answer |
| P16 | dropping the first element never raises the answer |
| P17 | each generated case is in the valid domain: `n` in `1..9`, values in `1..12`, `maxC` in `0..n` |
| P18 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P19 | the structured harness cases and degenerate inputs, all arms against the oracle; value-ceiling arrays of length 2000 (constant `1000000000` at `maxC = 3, 0, 1999` answering `500`, `2000`, `1`, constant `999999999` at `maxC = 3` answering `500`, all ones answering `0`) on the star and Solution arms |
| P20 | the 200 big-case arrays, star arm against the oracle, folding to the harness big checksum |
| P21 | answers `0`, `1` and at least `2` all actually occur among the random cases |

All 16,329 checks pass: `1000
cases: checksum 344691701, 16329
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 8
cases generated in the loop. Each
case has `n = 20000` values drawn
from the LCG seeded `3605`
(`state = (state * 1103515245 +
12345) % 2147483648`, draw `state
/ 65536`), continuing across
cases. First `maxC` is drawn
uniform in `0..2000`. Then each
value is `1 + (draw * 32768 +
draw) % 1000000000`, two draws per
element, so values lie in
`1..1000000000` and the answers
land between `2` and `6`.
Generation is inside the timed
region for every implementation.
The sink folds every answer as
`check = (check * 131 + ans) %
1000000007`. Every implementation
prints `8 cases: checksum
130751088`; that sink was verified
on the Kara bench source
(`karac check` and `karac
__mir-run`), the Rust mirror
(`rustc -O`, and the
overflow-checks twin), the C
mirror (`clang -O3`) and the
Python mirror. The Kara bench
binary is built and measured by
the coordinator; the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.3-1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 45 ms, Rust 68 ms (67 ms overflow-checks), C 40 ms, Python 752 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
