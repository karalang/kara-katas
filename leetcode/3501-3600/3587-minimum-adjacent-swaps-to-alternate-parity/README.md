# 3587. Minimum Adjacent Swaps to Alternate Parity

You are given an array `nums` of distinct
integers. In one operation you may swap any
two adjacent elements. Return the minimum
number of adjacent swaps needed to make the
parities alternate -- every adjacent pair
holding one even and one odd number -- or
`-1` if that is impossible.

```
nums = [2,4,6,5,7] -> 3
nums = [2,4,5,7] -> 1
nums = [1,2,3] -> 0
nums = [4,5,6,8] -> -1
```

In the first example three evens and two
odds force the even-first pattern
even-odd-even-odd-even; the evens sit at
positions `0, 1, 2` and must reach `0, 2, 4`,
a total displacement of `0 + 1 + 2 = 3`, and
three swaps achieve it (for instance
`[2,5,4,7,6]`). In the second, two evens and
two odds allow either pattern: even-first
needs the evens at `0, 2` from `0, 1`, one
swap (`[2,5,4,7]`), while odd-first needs
them at `1, 3`, two swaps, so the answer is
`1`. The third already alternates. The fourth
has three evens and one odd, and no
alternating arrangement of four slots holds
three evens, so it is impossible.

**Constraints:** `1 <= n <= 10^5`,
`1 <= nums[i] <= 10^9`, and all values are
distinct. Each arm is `fn
min_swaps_parity(nums: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.min_swaps_parity`; the brute arm as
`min_swaps_parity_brute`). Only parities
matter, so distinctness is never used beyond
keeping the input well-formed. The answer is
at most about `n^2 / 4` (all of one parity
first), roughly `2.5 * 10^9` at the ceiling,
inside `i64`.

## Approaches

There are only two alternating patterns.
Even-first puts the evens at positions
`0, 2, 4, ...` and odd-first at `1, 3, 5,
...`; a pattern is feasible exactly when the
even count equals its number of even slots,
`(n + 1) / 2` or `n / 2`, so the task is
impossible exactly when the parity counts
differ by more than one. The evens keep their
relative order in any cheapest rearrangement,
so the `k`-th even (0-based) is headed for
target `2k` even-first and `2k + 1` odd-first.
The star arm scores both patterns in one pass
as `sum |pos - target|` over the evens. That
sum is the swap count, not just a bound: an
adjacent swap that helps swaps an even with
an odd, moving exactly one even by one
position, so it changes the sum by at most
one and at least `sum` swaps are necessary;
and bubbling each even toward its target in
order lowers the sum by one per swap until it
reaches zero, so `sum` swaps suffice. (The
differential's BFS brute arm confirms the
formula on every length-7 parity pattern, and
the harness folds every length-10 pattern
through all three arms.) The Solution arm
instead literally performs the swaps
greedily, fixing the parity sequence left to
right and bubbling the nearest wanted parity
into place, once per starting parity. The
brute arm searches the state space of parity
bitmasks breadth-first.

| file | mechanism |
|---|---|
| `min_swaps_parity.kara` ★ | one pass over the evens accumulating `sum \|pos - target\|` for both patterns at once (the `k`-th even targets `2k` even-first, `2k + 1` odd-first); the cheaper pattern whose even-slot count matches the even count wins, `-1` if neither matches; `O(n)` time, `O(1)` space |
| `min_swaps_parity_solution.kara` | the Solution template's arm: for each starting parity, copy the parity sequence and fix it left to right -- if position `i` holds the wrong parity, find the nearest later element of the wanted parity and bubble it left with counted adjacent swaps; infeasible when no wanted parity remains; no displacement sums; `O(n^2)` worst-case time |
| `min_swaps_parity_brute.kara` | the statement literally as a shortest path: states are parity bitmasks, neighbours swap one adjacent differing pair, and BFS from the starting mask gives the distance to the nearer alternating mask, or `-1` when the queue empties; no sums, no greedy fixing; `O(n * 2^n)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (build each pattern's stable target arrangement literally, look up every element's target position by scanning it, and count discordant pairs -- the inversion distance to that arrangement; no displacement sums, no bubbling, no state search), eighteen properties in all, and an exhaustive sweep of every length-7 parity pattern plus the structured harness cases |

Idiomatic probing notes. Every natural
spelling this kata wanted already works:
`(i - 2 * k).abs()` for the displacement,
`nums.contains(v)` for the harness's
distinct-value redraw, `a.swap(j - 1, j)` for
the Solution arm's bubbling,
`Vec.filled(1 << n, -1)` for the brute arm's
distance table, bit tests `(mask >> i) & 1`
and neighbour masks `mask ^ (1 << i) ^ (1 <<
(i + 1))`, and `v.iter().filter(...).count()`
and `i64.MAX` in probes. No gap was found and
no workaround was needed, so there is no
ledger candidate from this kata.

All three arms print the same 3 lines. The
first line is the answers of the four
examples above (`3`, `1`, `0`, `-1`) plus
extras, in order: single odd and single even;
two odds and two evens (impossible); `[2,1]`
and `[1,2]` (already alternating, both
patterns); `[2,4,5]` and `[5,7,2]` (one swap
each way); `[2,4,6,7,9]` (all evens first)
and `[1,3,5,2,4]` (all odds first); ceiling
values `[1000000000,999999999]` and its
reverse, and
`[1000000000,999999998,999999999]`; four odds
and four evens (impossible); `[3,1,4,2]`;
`[6,5,4,3,2,1]` and `[1,2,3,4,5,6]` (already
alternating); and `[2,4,1,3]`: `3 1 0 -1 0 0
-1 -1 0 0 1 1 3 3 0 0 1 -1 -1 1 0 0 1`; a
big case folding the answer for every
length-10 parity pattern (1024 patterns; bit
`i` of the mask decides position `i`, value
`2i + 1` odd / `2i + 2` even, so values stay
distinct) (`big case: checksum 579717639`);
and 1000 random cases from the LCG (seed
`3587`: `n` uniform in `1..10`, values drawn
uniform in `1..20` with repeats redrawn, so
cases are distinct-valued and small enough
for the brute arm's state search) (`1000
random cases: checksum 896421010`). Every
checksum folds each answer as `check =
(check * 131 + (got + 1) % 1000000007) %
1000000007`, the `+1` keeping the `-1`
answers in the fold. `min_swaps_parity.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: for each
starting parity it builds the stable target
arrangement literally (evens and odds in
their original relative order, interleaved),
looks up every element's target position by
scanning that arrangement, and counts the
discordant pairs `i < j` whose target
positions are out of order -- the
adjacent-swap distance to that arrangement,
computed as an inversion count, with no
displacement sums, no greedy bubbling, and no
state search. Cases are 1000 random cases
from the LCG (seed `3587`, the same
generation as the harness), plus an exhaustive
sweep of every length-7 parity pattern, the
structured harness cases,
already-alternating and single-parity arrays,
short arrays, and ceiling cases, each checked
on all three arms where applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the four examples, `3`, `1`, `0` and `-1`, on the star arm |
| P6 | bounds: the answer is `-1` or a swap count between `0` and `n^2` |
| P7 | reversing the array preserves the answer (an alternating arrangement read backwards still alternates, at the same swap distance) |
| P8 | adding `2` to every value preserves the answer (no parity changes, values stay distinct) |
| P9 | adding `1` to every value preserves the answer (every parity flips, which just swaps the two patterns) |
| P10 | feasibility is exactly the parity counts differing by at most one: the answer is `-1` iff `\|evens - odds\| > 1` |
| P11 | already-alternating arrays answer `0` for both starting parities, every length `1..8` |
| P12 | a single parity throughout answers `-1` from length `2` on and `0` at length `1`, for odds and evens, lengths `1..6` |
| P13 | no arm mutates the caller's `nums` |
| P14 | each generated case is in the valid domain: `n` in `1..10`, distinct values in `1..20` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every length-7 parity pattern, plus the structured cases, all arms against the oracle |
| P17 | short arrays: `[]`, `[1]` and `[2]` answer `0`; `[1,3]` and `[2,4]` answer `-1` |
| P18 | at the ceiling, `[1000000000,999999999]` answers `0`, `[1000000000,999999998,999999999]` answers `1`, `[999999999,999999997]` answers `-1`, and `[1000000000]` answers `0` |

All 11,495 checks pass: `1000 cases: checksum
896421010, 11495 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases of `n =
100000` (the constraint ceiling) generated in
the loop from the LCG (seed `3587`,
continuing across cases). Each case is a
shuffled balanced parity sequence -- exactly
50000 evens and 50000 odds, built by drawing
a parity per position and forcing the other
parity once one side runs out -- so both
alternating patterns are feasible and the
displacement sums are large, with answers
around `10^7`. Values are distinct: evens are
`2, 4, 6, ...` and odds `1, 3, 5, ...` in
order of appearance. Generation is inside the
timed region for every implementation. The
sink folds every answer as `check = (check *
131 + (got + 1) % 1000000007) % 1000000007`.
Every implementation prints `20 cases:
checksum 329272490`; that sink was verified
on the Kara bench source (via `karac
__mir-run`), the Rust mirror (`rustc -O`, and
the overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 5.3-5.8, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3
runs): Kara 39 ms, Rust 41 ms (79 ms
overflow-checks), C 60 ms, Python 2265 ms.
Sinks identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
