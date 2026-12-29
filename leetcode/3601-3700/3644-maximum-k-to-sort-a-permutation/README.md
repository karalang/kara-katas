# 3644. Maximum K to Sort a Permutation

Given a permutation `nums` of `0..n - 1`,
two positions may be swapped only when the
values sitting there have bitwise AND
exactly `k`. Return the maximum `k` for
which the permutation can be sorted into
non-decreasing order by such swaps. If the
permutation is already sorted, return 0.

```
nums = [0, 3, 2, 1] -> 1
nums = [0, 1, 3, 2] -> 2
nums = [3, 2, 1, 0] -> 0
```

In the first example swapping the values 3
and 1 is legal at `k = 1` (`3 & 1 == 1`) and
sorts the array, and no larger `k` works.
In the second, swapping 3 and 2 is legal at
`k = 2` (`3 & 2 == 2`). In the third, every
value is misplaced and the only `k` that
can sort it is 0.

**Constraints:** `1 <= n <= 100000`, and
`nums` is a permutation of `0..n - 1`. Each
arm is `fn sort_permutation(nums: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.sort_permutation`; the brute arm
as `sort_permutation_brute`). The empty
array is outside the constraints but
answers 0 in every arm, as the harness
checks.

## Approaches

The star arm folds one AND over the
misplaced values. Fix `k` below `n` (for an
unsorted permutation no `k >= n` can work,
since `a & b <= min(a, b) < n`, so there
would be no legal swap at all) and look at
the graph on values with an edge `a--b`
when `a & b == k`: swaps permute values
within connected components, so sorting is
possible exactly when `nums[i]` is
connected to `i` for every position `i`. An
edge forces `k` to be a submask of both
endpoints, so a value not containing `k` is
isolated; and the value `k` itself is
adjacent to every value containing `k`
(`k & b == k`), so all `k`-containing
values form one component. Hence an
unsorted permutation is sortable at `k`
exactly when `k` is a submask of every
misplaced value (the misplaced values and
the misplaced indices are the same set, so
the index side of the condition is the same
condition). Every feasible `k` is then a
submask of the AND of all misplaced values,
no submask exceeds that AND, and the AND
itself is feasible, so the maximum `k` is
that AND, with 0 for the already-sorted
case by the statement. The Solution arm
never forms that AND: it decides the answer
one bit at a time, scanning the whole array
once per bit (17 bits, since `n <= 100000 <
2^17` bounds every value) and setting bit
`b` exactly when every misplaced value has
bit `b` set, with the sorted case settled
first since every bit would otherwise pass
vacuously. The brute arm is the literal
definition: candidate `k` descending from
`n` to 0, union-find over the value graph
with an edge `a--b` exactly when `a & b ==
k`, feasible when every `nums[i]` is
connected to `i`, first feasible `k` wins
(the sorted case is settled first, since
there every `k` is vacuously feasible and
the descent would otherwise return `n`).
The differential checks all three against
an independent oracle that breadth-first
searches permutation states under the legal
swaps, sharing no mechanism with any arm.

| file | mechanism |
|---|---|
| `sort_permutation.kara` ★ | one running AND over all misplaced values, 0 when there are none; `O(n)` time, `O(1)` extra space |
| `sort_permutation_solution.kara` | the Solution template's arm: per-bit fold, one full scan per bit (17 bits) setting bit `b` exactly when every misplaced value has it; `O(17n)` time, `O(1)` extra space |
| `sort_permutation_brute.kara` | literal definition: `k` descending from `n` to 0, union-find over the value graph (edge `a--b` iff `a & b == k`), feasible iff every `nums[i]` is connected to `i`; `O(n^3)` worst-case time, `O(n)` extra space, so it does not run at constraint scale |
| `differential.kara` | the three arms against an independent oracle (BFS over permutation states under the legal swaps, reachable sets precomputed per `(n, k)` for `n <= 7`, `k` tried descending -- no AND fold, no per-bit scan, no union-find), twenty-seven properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive sweeps (every permutation of `0..n - 1` for `n` in 1..7, 5913 permutations), and constraint-scale cases against closed-form answers at `n = 100000` (star and Solution arms; the brute arm is `O(n^3)` at that scale) |

Idiomatic probing notes. The bitwise `&`,
`|`, `<<` and `>>` operators, a `bool`
found flag for the empty AND, Fisher-Yates
shuffling through a `mut ref Vec[i64]`
helper, mixed-radix `perm_from_index`
building constructed and exhaustive
permutations from the remaining-values list,
union-find with path compression through a
`mut ref Vec[i64]` parent table, the
oracle's base-`n` state encoding with
reachable sets in one `Map[i64, i64]` keyed
by `((n * 16) + k) * 10000000 + code`
(`Map.get(key).unwrap_or(0)` and indexed
assignment), `Vec.filled` and `clone` for
scale cases, and a `Vec` of `Vec[i64]`
harness cases were all probed with `karac
check` and runs and work as written. No
gaps (classification: none).

All three arms print the same 3 lines. The
first line is the answers of the three
examples above (1, 2, 0) plus extras, in
order: already sorted; the singleton `[0]`;
the swap `[1, 0]`; the cycle `[0, 2, 1]`;
adjacent swaps (4, 5), (3, 7), (5, 1), (12,
13) and (6, 7) in otherwise sorted arrays,
answering the AND of the swapped pair; `[0,
1, 2, 3, 4, 7, 6, 5]`, whose misplaced
values are 7 and 5; the reversal and the
left rotation of `0..7`, both answering 0;
`[0, 7, 2, 3, 4, 5, 6, 1]`, whose misplaced
values are 7 and 1; `[0, 1, 2, 3, 4, 5, 6,
7, 8, 11, 10, 9]`, whose misplaced values
are 11 and 9; two disjoint swaps `[2, 3, 0,
1]`; the sorted pair `[0, 1]`; and the
empty array: `1 2 0 0 0 0 0 4 3 1 5 0 0 1
12 6 9 0 0 0`; a big case folding 125
constructed permutations of `0..5` (for `x`,
`y` and `z` each in 0..4,
`perm_from_index(x * 25 + y * 5 + z, 6)`
picks entries from the remaining list by
mixed-radix digits, 125 distinct
permutations, small enough for the brute
arm) (`big case: checksum 572601715`); and
1000 random cases from the LCG (seed `3644`:
each case first draws a kind; kind 0 draws
a length uniform in 4..7 and shuffles the
whole permutation Fisher-Yates style, while
kind 1 draws a length uniform in 8..12,
picks an aligned block of 4 positions
starting at a multiple of 4, and shuffles
only that block, so the misplaced values
share the block's high bits and nonzero
answers are common; 259 of the 1000 answer
above 0 and 524 have length at most 7)
(`1000 random cases: checksum 795785025`).
Every checksum folds an answer as `check =
(check * 131 + ans) % 1000000007`.
`sort_permutation.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm: it
works on permutation states directly,
breadth-first searching the state graph
whose moves are the legal swaps (positions
`i, j` may swap exactly when `nums[i] &
nums[j] == k`), and answers the largest
`k`, tried descending from `n` to 0, whose
reachable set from the sorted state
contains the given permutation -- no AND of
misplaced values, no per-bit fold, and no
union-find over the value graph. The
reachable sets are precomputed once per
`(n, k)` for `n` up to 7 by BFS from the
identity state, states encoded in base `n`
in one `Map`; the already-sorted
permutation answers 0 by the statement, as
in every arm. Cases are 1000 random cases
from the LCG (seed `3644`, the same
generation as the harness; the 524 cases of
length at most 7 are checked against the
oracle, the rest against each other and the
properties), the 125 constructed cases, the
structured harness cases against their
known answers (some exceed the oracle's
`n <= 7` reach), exhaustive sweeps (every
permutation of `0..n - 1` for `n` in 1..7,
5913 permutations, all three arms against
the oracle), and constraint-scale cases at
`n = 100000` against closed-form answers:
the star and Solution arms run the identity
(0 by the statement), the last adjacent
swap 99998 <-> 99999 (AND 99998), adjacent
swaps inside the aligned block 65536..73727
(every misplaced value has bit 16 and the
low bits AND to 0, so 65536), and the
reversal (0); the star arm also runs the
swap 65536 <-> 65537 (65536), the swap 0
<-> 99999 (0), the left rotation (0, since
0 is misplaced) and every adjacent pair
swapped (0); the `O(n^3)` brute arm runs at
neither scale.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle (tiny random cases, `n <= 7`) |
| P2 | the Solution arm's answer agrees with the oracle (tiny random cases) |
| P3 | the brute arm's answer agrees with the oracle (tiny random cases) |
| P4 | the arms agree with each other at every size |
| P5 | the three examples, 1, 2 and 0, on the star arm |
| P6 | the answer is a `k` below `n`: between 0 and `n - 1` |
| P7 | a sorted permutation answers 0 |
| P8 | the answer is a submask of every misplaced value |
| P9 | the answer is a submask of every misplaced index |
| P10 | the answer itself is feasible in the brute arm's value graph |
| P11 | no larger `k` is feasible, unless the permutation is sorted |
| P12 | the inverse permutation has the same answer |
| P13 | appending the new maximum as a fixed point changes nothing |
| P14 | appending a swapped pair `(n + 1, n)` folds `n & (n + 1)` into the answer (brute arm) |
| P15 | the misplaced count is never exactly one |
| P16 | with exactly two misplaced positions the answer is the AND of the two swapped values |
| P17 | each generated case is in the valid domain: a permutation of `0..n - 1` with `n` in 4..12 |
| P18 | composing the permutation with itself can only shrink the misplaced set, so an unsorted square's answer is a supermask of the original |
| P19 | the answer does not exceed the largest misplaced value |
| P20 | the structured harness cases, all arms against their known answers |
| P21 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P22 | exhaustive: every permutation of `0..n - 1` for `n` in 1..7 (5913 permutations), all three arms against the oracle |
| P23 | constraint scale at `n = 100000`: identity, last adjacent swap, aligned-block adjacent swaps and reversal (star and Solution arms), plus a bit-16 swap, an end swap, the left rotation and all adjacent pairs swapped (star arm) |
| P24 | the oracle actually reached a substantial share of the random cases (524 of 1000) |
| P25 | the star arm is deterministic |
| P26 | the checksum folded from the brute arm's answers is the checksum folded from the star arm's, at the harness random checksum |
| P27 | nonzero, zero and sorted answers all actually occur among the random cases |

All 35,764 checks pass: `1000 cases:
checksum 795785025, 35764 checks over 3
arms: 0 failures`. The checksum folds in
each star answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 queries,
each at the constraint ceiling of `n =
100000` generated in the loop from the LCG
seeded `3644` (`state = (state * 1103515245
+ 12345) % 2147483648`, draw `state /
65536`), continuing across queries. Each
query first draws an aligned segment start
`lo = (draw % 12) * 8192`, fills the
identity permutation `0..99999`, then
Fisher-Yates shuffles only the segment
`lo..lo + 8191`, so the permutation is
sorted outside one aligned 8192 block and
the misplaced values all share the block's
high bits: the answer is `lo` itself on
every query here, varying from 0 to 90112,
rather than the 0 a full shuffle of
`0..99999` would almost surely give. The
star arm still scans all 100000 positions
and folds roughly 8192 misplaced values per
query. Generation is inside the timed
region for every implementation. The sink
folds every answer as `check = (check * 131
+ ans) % 1000000007`. Every implementation
prints `20 cases: checksum 443102057`; that
sink was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`), the C mirror
(`clang -O2`) and the Python mirror. The
Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.3-2.6, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 8 ms |
| Rust (`rustc -O`) | 8 ms |
| Rust (`rustc -O`, overflow-checks) | 8 ms |
| C (`clang -O3`) | 6 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.24 s |
