# 3599. Partition Array to Minimize XOR

You are given an integer array `nums` and
an integer `k`. Partition `nums` into
exactly `k` non-empty contiguous
subarrays so that the maximum XOR of any
subarray is as small as possible. Return
that minimized maximum XOR.

```
nums = [1, 2, 3], k = 2 -> 1
nums = [2, 3, 3, 2], k = 3 -> 2
nums = [1, 1, 2, 3, 1], k = 2 -> 0
```

In the first example, `[1]` and `[2, 3]`
XOR to `1` and `1`, so the maximum is `1`.
In the second, `[2]`, `[3, 3]` and `[2]`
XOR to `2`, `0` and `2`. In the third,
`[1, 1]` and `[2, 3, 1]` both XOR to `0`.
Note that more parts are not always
better: `[5, 5]` answers `0` with `k = 1`
but `5` with `k = 2`, because splitting a
subarray replaces its XOR by two XORs
that can both be larger.

**Constraints:** `1 <= n <= 250`,
`1 <= nums[i] <= 10^9`, `1 <= k <= n`.
Each arm is `fn min_xor(nums: Vec[i64], k:
i64) -> i64` (the solution arm as
`Solution.min_xor`; the brute arm as
`min_xor_brute`). Values are below `2^30`,
so every subarray XOR is below `2^30` and
no arm's sentinel or search bound comes
near overflow. Inputs outside the
constraints (empty `nums`, `k < 1`, or
`k > n`) answer `-1` in every arm.

## Approaches

The star arm is a minimax DP over part
counts with prefix XORs: `pref[i]` is the
XOR of `nums[0..i]`, so the subarray
`nums[j..i]` XORs to `pref[i] ^ pref[j]` in
one operation, and `cur[i]` -- the best
partition of the first `i` elements into
one more part than `prev` covers -- is the
minimum over last cuts `j` of the larger
of `prev[j]` and that subarray's XOR. The
Solution arm never builds the minimax
table: it binary-searches the answer
between the infeasible `-1` and the
feasible `2^30 - 1`, testing each limit by
a reachable-set sweep -- after each part,
the set of cut positions reachable using
only subarrays whose XOR (accumulated
element by element, no prefix XORs) stays
within the limit. The brute arm assumes
none of this: it recurses over every
choice of cut positions, folding each
subarray's XOR directly and carrying the
largest seen, so the differential can
check all three against an independent
Bellman-Ford oracle.

| file | mechanism |
|---|---|
| `partition_array.kara` ★ | prefix XORs plus a two-row minimax DP over part counts: `cur[i]` is the minimum over last cuts `j` of `max(prev[j], pref[i] ^ pref[j])`; `O(k * n^2)` time, `O(n)` space |
| `partition_array_solution.kara` | the Solution template's arm: binary search the answer in `[-1, 2^30 - 1]`, each limit tested by a reachable-set sweep per part count, subarray XORs accumulated element by element from each reachable start; no prefix XORs, no minimax table; `O(30 * k * n^2)` time |
| `partition_array_brute.kara` | the statement literally: recursion over cut positions, each subarray's XOR folded directly, the largest XOR so far carried down, best completion over every cut; exponential, small inputs only |
| `differential.kara` | the three arms against an independent oracle (Bellman-Ford relaxation of every (parts used, position) graph state, edges weighted by directly folded subarray XORs -- no prefix-XOR rows, no binary search, no cut enumeration), eighteen properties in all, an exhaustive sweep of every array over `{1, 2, 3}` of length `1..5` with every `k`, and the structured harness cases |

Idiomatic probing notes. The array
parameter is declared `nums: ref Vec[i64]`
and passed bare at call sites, including
literal arrays as in `min_xor([1, 2, 3],
2)`; `Vec.filled(n + 1, inf)` builds the
DP rows and `Vec.filled(n + 1, false)` the
reachable sets; the minimax step is
`prev[j].max(pref[i] ^ pref[j])` folded
with `best.min(cand)`; the differential
clones the array with `nums.clone()` to
append its cancelling pair, and the empty
array sits directly in the nested case
literal. All of these checked and ran as
written. No silent workarounds were
needed; gaps: none.

All three arms print the same 3 lines. The
first line is the answers of the three
examples above (`1`, `2`, `0`) plus
extras, in order: `[5]` with `k = 1` (`5`);
`[5, 5]` with `k = 2` and `k = 1` (`5`,
`0` -- more parts can be worse); `[8, 2,
4]` with `k = 3`, `1` and `2` (`8`, `14`,
`8`); `[7, 7, 7, 7]` with `k = 2` and
`k = 3` (`0`, `7`); `[1000000000,
1000000000]` with `k = 1` (`0`) and
`[1000000000, 1]` with `k = 2`
(`1000000000`); `[3, 1, 4, 1, 5, 9]` with
`k = 3` (`9`); `[10, 20, 30, 40]` with
`k = 2` (`34`); `[8, 7, 8]` with `k = 2`
(`15`, above every element); and the
degenerate inputs `[]`, `[1, 2]` with
`k = 0` and `[1, 2]` with `k = 3` (`-1`
each): `1 2 0 5 5 0 8 14 8 0 7 0
1000000000 9 34 15 -1 -1 -1`; a big case
folding the answer for every length `n` in
`1..16` and every `k` in `1..n`, the array
being `(i * 37 + n * 11) % 29 + 1` at each
index `i` (136 cases; the sweep stops at
16 because the brute arm enumerates every
choice of cuts) (`big case: checksum
664333389`); and 1000 random cases from
the LCG (seed `3599`: length uniform in
`1..12`, values uniform in `1..16`, then
`k` uniform in `1..n`) (`1000 random
cases: checksum 124066157`). Every
checksum folds an answer as `check =
(check * 131 + ans + 2) % 1000000007`. The
`n = 250` ceiling is not in the harness
because the brute arm enumerates cuts; the
differential checks it on the star and
Solution arms. `partition_array.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it treats cut positions as graph nodes, an
edge from `i` to `j` weighted by the XOR
of `nums[i..j]` folded directly, and
relaxes every (parts used, position)
state Bellman-Ford style, round after
round, until nothing changes. No
prefix-XOR minimax rows, no binary search
or reachable sets, and no cut enumeration.
Cases are 1000 random cases from the LCG
(seed `3599`, the same generation as the
harness), plus an exhaustive sweep of
every array over `{1, 2, 3}` of length
`1..5` with every `k`, the structured
harness cases, degenerate inputs, and the
`n = 250` ceiling, each checked on all
three arms where applicable (the brute
arm and the oracle are not fed the
ceiling).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `1`, `2` and `0`, on the star arm |
| P6 | the answer lies in `0..2^30` |
| P7 | `k = 1` answers the XOR of the whole array, folded directly |
| P8 | `k = n` answers the largest element |
| P9 | more parts can be worse: `[5, 5]` answers `0` at `k = 1` and `5` at `k = 2` |
| P10 | reversing the array leaves the answer unchanged |
| P11 | the answer is itself the XOR of some subarray, folded directly |
| P12 | doubling every value doubles the answer |
| P13 | appending a cancelling pair `[9, 9]` and allowing one more part never raises the answer |
| P14 | an answer of `0` forces the whole array to XOR to `0` |
| P15 | each generated case is in the valid domain: `n` in `1..12`, values in `1..16`, `k` in `1..n` |
| P16 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P17 | every array over `{1, 2, 3}` of length `1..5` with every `k`, all arms against the oracle |
| P18 | the structured harness cases and degenerate inputs, all arms against the oracle; at the ceiling, 250 copies of `1000000000` answer `0` at `k = 1`, `0` at `k = 125` and `1000000000` at `k = 250` on the star and Solution arms |

All 18,990 checks pass: `1000 cases:
checksum 124066157, 18990 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 8 cases
generated in the loop: each case is an
array of `n = 250` (the constraint
ceiling) partitioned into `k = 75` parts,
values uniform in `1..1000000000` drawn
from the LCG seeded `3599` (`state =
(state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`), two
draws combined as `1 + (d1 * 32768 + d2) %
1000000000` so the values reach the
ceiling range a single 15-bit draw cannot.
Generation is inside the timed region for
every implementation. The sink folds every
answer as `check = (check * 131 + ans +
2) % 1000000007`. Every implementation
prints `8 cases: checksum 951847541`;
that sink was verified on the Kara bench
(`karac run`), the Rust mirror (`rustc
-O`, and the overflow-checks twin), the C
mirror (`clang -O3`) and the Python
mirror. The Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.0-1.3, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python
3): Kara 11 ms, Rust 33 ms (32 ms
overflow-checks), C 17 ms, Python 1644
ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no
Go toolchain.
