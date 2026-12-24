# 3500. Minimum Cost to Divide Array Into Subarrays

Given two integer arrays `nums` and `cost` of
the same size and an integer `k`, divide `nums`
into subarrays. The cost of the `i`-th subarray
consisting of elements `nums[l..r]` is
`(nums[0] + nums[1] + ... + nums[r] + k * i) *
(cost[l] + cost[l + 1] + ... + cost[r])`, where
`i` is the order of the subarray (1 for the
first, 2 for the second, and so on). Return the
minimum total cost possible from any valid
division.

```
nums = [3,1,4], cost = [4,6,6], k = 1   ->  110
nums = [4,8,5,1,14,2,2,12,1],
  cost = [7,2,8,4,2,2,1,1,2], k = 7    ->  985
```

In the first example `[3,1]` and `[4]` cost
`(3 + 1 + 1) * (4 + 6) = 50` and
`(3 + 1 + 4 + 2) * 6 = 60`. In the second,
`[4,8,5,1]`, `[14,2,2]` and `[12,1]` cost 525,
250 and 210.

**Constraints:** `1 <= nums.length <= 1000`;
`cost.length == nums.length`;
`1 <= nums[i], cost[i] <= 1000`;
`1 <= k <= 1000`. Each arm is
`fn minimum_cost(nums: Vec[i64], cost: Vec[i64],
k: i64) -> i64` (the solution arm as
`Solution.minimum_cost`; the brute arm as
`minimum_cost_brute`), keeping LeetCode's own
method name (`minimumCost`) for the question.
The arms also handle the out-of-constraint
empty array, returning 0. A single subarray
costs at most `(10^6 + 10^3) * 10^6`, and no
division costs more than about `2 * 10^12`, so
`i64` throughout (the hull's cross-multiplied
intersection comparisons reach about `10^19`
and are done in `i128`).

## Approaches

The `k * i` term is the whole problem: the
price of a cut looks like it depends on how
many cuts came before it. It regroups away.
Paying `i` times the `i`-th subarray's cost
sum, over all subarrays, is the same as paying
once per subarray the cost of everything from
its start to the end of the array, since
`1*c1 + 2*c2 + ... + m*cm` regroups into
`(c1 + ... + cm) + (c2 + ... + cm) + ... + cm`.
So with `pref` the prefix sum of `nums` and
`suffix[i] = cost[i] + ... + cost[n - 1]`, a
subarray `nums[i..j)` really costs
`(pref[j] - pref[i] + k) * suffix[i]`, a number
fixed by its endpoints alone, and
`dp[j] = min over i < j of dp[i] + (pref[j] -
pref[i] + k) * suffix[i]`. The three arms
differ in whether they use that regrouping at
all, and in how they take the minimum.

| file | mechanism |
|---|---|
| `minimum_cost_to_divide_array_into_subarrays.kara` ★ | convex hull trick: the transition expands to lines `y = suffix[i] * x + dp[i] + (k - pref[i]) * suffix[i]` queried at `x = pref[j]`; slopes `suffix[i]` strictly decrease and queries strictly increase (all entries positive), so a monotone `VecDeque` hull pops the front while the next line is no worse and pops the back on insertion while the last line is redundant, redundancy decided by cross-multiplied intersection abscissae in `i128`; O(n) time, O(n) space |
| `minimum_cost_to_divide_array_into_subarrays_solution.kara` | the Solution template's arm: the regrouped DP scanned explicitly, `dp[j]` trying every last-subarray start `i < j` by hand over prefix/suffix arrays built with plain loops; no hull, no lines, every `(i, j)` pair priced exactly once; O(n²) time, O(n) space |
| `minimum_cost_to_divide_array_into_subarrays_brute.kara` | no regrouping, no DP table: `search(pos, idx)` enumerates every division literally, choosing the `idx`-th subarray's end one element at a time and pricing it exactly as written, `(nums[0] + ... + nums[end] + k * idx)` times its own cost sum, both re-summed from the raw entries, recursing with `idx + 1`; nothing memoized, so O(2^n) time, O(n) recursion depth |
| `differential.kara` | the three arms against a cut-mask enumeration oracle (every subset of the internal boundaries priced literally), thirteen more properties, and a max-size `n = 1000` check of the star and solution arms against a backward DP oracle |

Idiomatic probing notes. Everything probed
worked as written, with no diagnostics to
report and no feature gap found: the star
arm's `VecDeque[(i64, i64)]` hull with
`push_back`, indexing `hull[0]` / `hull[1]` /
`hull[hull.len() - 2]`, and `pop_back` /
`pop_front` returning an `Option` discarded
with `let _ = ...`; the `i128` casts in the
cross-multiplied redundancy test; prefix sums
as `[0].iter().cloned().chain(nums.iter()
.scan(0, |acc, x| Some((acc + x, acc + x))))
.collect()` and the suffix array as a reversed
`scan` reversed back with the empty suffix
appended; the harness's tuple-returning
`random_case` destructured as
`let (nums, cost, k) = ...`; the brute arm's
recursion taking `ref Vec[i64]`; and the
differential's bitmask oracle (`1 << (n - 1)`,
`(mask >> r) & 1`), `map(...).collect()`
scalings, `iter().take(n - 1).cloned()
.collect()` prefixes, `clone()` plus `push`
and `extend` for the append and doubling
properties, and `Vec.filled(n, 0)` for the
zeroed arrays. One checker note, not a gap: a
bare `Vec[i64]` parameter only borrows, so the
differential passes `nums` / `cost` directly to
the arms -- cloning them there earns a
`redundant_clone` warning.

All three arms print the same 3 lines: the two
examples above plus `[5]`/`[7]` at `k = 3`,
`[1,1]`/`[1,1]` at `k = 1`, `[2,3]`/`[4,5]` at
`k = 2` and `[1,1,1]`/`[1,1,1]` at `k = 1`
(the further published examples), the empty
array, `[1]`/`[1]` at `k = 1`, the constraint
maximum `[1000]`/`[1000]` at `k = 1000`, a
cheap cut before an expensive tail and its
mirror (`[1,1000]`/`[1000,1]` and
`[1000,1]`/`[1,1000]`, both at `k = 1`, where
splitting wins in the first and not the
second), `[1,1]`/`[1,1]` at `k = 1000` (one
subarray wins when `k` dominates), the first
example with `cost` reversed, a constant
array, a spiked array, rising `nums` against
falling `cost` and its mirror (order matters),
`[7]`/`[1]` at `k = 1000`, expensive ends, and
`[5,5]`/`[5,5]` at `k = 5` (splitting and not
splitting tie) (flattened: `110 985 56 6 61 11
0 2 2000000 3003 1003002 2004 100 66 207 85
130 1007 92 150`); a big case, `n = 20` with
`k`, `nums` and `cost` values in `1..=1000`
(the constraint maximum value) from the LCG
(seed 1234567, `k` drawn first, then `nums`,
then `cost`) -- sized so the brute arm's
enumeration of all `2^19` divisions stays
feasible, while the constraint maximum length
`n = 1000` is exercised by the bench and by
the differential's max-size check -- which
answers `big case: checksum 88551748`; and
1000 random cases from the LCG (seed 3500:
length in `1..=12` drawn first, kept small for
the brute arm, then `k`, `nums` and `cost` with
values in `1..=10`) (`1000 random cases:
checksum 416964271`). The checksums fold in
each answer as `check = (check * 131 + got) %
1000000007`.
`minimum_cost_to_divide_array_into_subarrays.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a cut-mask oracle: every subset of
the `n - 1` internal boundaries, as a bitmask,
defines a division, priced literally as
`(pref[r + 1] + k * idx)` times the subarray's
cost sum -- no regrouping, no DP table, no
recursion. 1000 random cases from the LCG
(seed 3500: length in `1..=10` drawn first,
then `k`, `nums` and `cost` with values in
`1..=10`). A final max-size check runs the
star and solution arms at `n = 1000` with
deterministic values in `1..=1000`
(`nums[i] = (i * 37) % 1000 + 1`,
`cost[i] = (i * 91) % 1000 + 1`, `k = 777`)
against a backward DP oracle: `dp[pos]` prices
the first subarray as if it were the first and
adds `k` times the remaining cost sum, exactly
what shifting every later subarray's index up
by one adds.

| | property |
|---|---|
| P1 | the three arms equal the cut-mask oracle |
| P2 | bounds: between `k * total_cost` and the one-subarray cost `(total_nums + k) * total_cost` |
| P3 | no more than the all-singletons division |
| P4 | doubling every `cost` entry doubles the answer |
| P5 | doubling `nums` and `k` doubles the answer |
| P6 | `k + 1` never helps and adds at most `n * total_cost` |
| P7 | a single element costs `(nums[0] + k) * cost[0]` |
| P8 | dropping the last element strictly lowers the answer |
| P9 | appending `(1, 1)` strictly raises it, by at most the appended singleton's price |
| P10 | doubling the array costs at least the original and at most one subarray over the doubled array |
| P11 | with `nums` zeroed the answer is `k * total_cost` (one subarray) |
| P12 | with `cost` zeroed the answer is 0 |
| P13 | the empty array costs 0 |
| P14 | the arms agree |

All 17,002 checks pass (17 per random case,
plus the 2 max-size checks): `1000 cases:
checksum 227785897, 17002 checks over 3 arms:
0 failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 2000 random cases
of length 1000 (the constraint maximum) with
`k`, `nums` and `cost` values in `1..=1000`
from the LCG (seed 3500; `k` drawn first, then
`nums`, then `cost`), folding each answer into
the checksum. Every implementation prints
`2000 random cases: checksum 851020409`; that sink
was verified identical across the Kara, Rust
(including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for
every implementation; per case it draws 2001
values and then runs the O(n) hull pass over
them, so generation is the larger share. The
Go mirror is written but untested -- no Go
toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load
about 2.6 falling to 2.4, sibling work on the
same VM, so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 92 ms, Rust 79 ms (80 ms
overflow-checks), C 64 ms, Python 6.20 s.
Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go
toolchain.
