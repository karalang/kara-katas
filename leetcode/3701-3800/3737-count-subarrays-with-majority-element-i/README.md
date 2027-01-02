# 3737. Count Subarrays With Majority Element I

Given an array `nums` and an integer
`target`, count the subarrays in which
`target` occurs strictly more than
half the time.

```
nums = [1, 2, 2, 3], target = 2 -> 5
nums = [1, 1, 1, 1], target = 1 -> 10
nums = [1, 2, 3], target = 4 -> 0
```

This is a public problem; the
statement, examples and constraints
follow the LeetCode problem
(Medium). Constraints: `1 <= n <=
1000`, `1 <= nums[i] <= 10^9` (and
`target` likewise). Each arm takes
`nums: ref Vec[i64]` and `target:
i64` and returns `i64` (Solution as
`Solution.count_subarrays_with_majority_element_i`,
brute as
`count_subarrays_with_majority_element_i_brute`).
Outside the constraints the empty
array answers 0 and negative values
follow the same equality rule.

The traps are counting an exactly
half subarray as a majority (`[1, 2]`
with target 2 answers 1, not 2: the
inequality is strict), forgetting the
empty prefix so subarrays starting at
index 0 are lost (`[2]` answers 1,
not 0), inserting a prefix before
querying it so a repeated prefix
counts the empty subarray, and
treating the non-target values as
distinguishable when only equality
with `target` matters
(`[1000000000, 1, 1000000000]` with
target `1000000000` answers 3).
Mapping target to +1 and everything
else to -1 turns the question into
counting prefix-sum pairs `i < j`
with `P[j] > P[i]`, since a subarray
with k hits in length L has mapped
sum `2k - L`.

## Approaches

The star arm sweeps the prefix sums
left to right, keeping every earlier
prefix in a Fenwick tree over the
shifted range `[-n, n]`; the number
of earlier prefixes strictly below
the current one is a tree prefix sum
up to index - 1, taken before the
current prefix is inserted. The
Solution arm divides and conquers on
the prefix array: cross pairs between
the sorted halves are counted with a
single pointer walk (strictly below,
so equal prefixes never count), then
a merge leaves the range sorted, as
in merge sort. The brute arm
transcribes the definition: expand
the right end from each left end
keeping the running hit count, and
count the subarray exactly when twice
the hits exceed its length; it is
`O(n^2)`, about 500k inner steps at
the cap, so even the scale cases can
afford it. The differential oracle
works from the positions of `target`
alone: a qualifying subarray holds k
consecutive occurrences and extends
into the non-target gaps beside them,
and the oracle counts the admissible
left/right extensions for each
occurrence block in closed form -- no
prefix sums, no Fenwick tree, no
divide and conquer and no subarray
expansion.

| file | mechanism |
|---|---|
| `count_subarrays_with_majority_element_i.kara` ★ | prefix +/-1 sweep, Fenwick tree over shifted prefix range, query strictly-below before insert; `O(n log n)` |
| `count_subarrays_with_majority_element_i_solution.kara` | divide and conquer on prefix sums, cross pairs by pointer walk over sorted halves plus merge; `O(n log n)` |
| `count_subarrays_with_majority_element_i_brute.kara` | literal expansion from each left end, count when `2 * hits > length`; `O(n^2)` |
| `differential.kara` | three arms against a positions/gaps oracle; structured cases, exhaustive arrays of length <= 8 over {1, 2} (targets 1..3) and length <= 6 over {1, 2, 3} (targets 1..4), 200 big cases, 1000 random cases, n = 1000 scale cases (all arms) |

Idiomatic probing notes.
`Vec.filled(2 * n + 4, 0)`, a `mut ref
Vec[i64]` Fenwick tree updated in
place, the lowbit step `i & -i`,
recursion over a `mut ref Vec[i64]`
with an aux merge buffer, tuple
harness cases `Vec[(Vec[i64], i64)]`
read as `cases[i].0` / `cases[i].1`
and `shown.join(",")` were probed
with `karac check` and runs and work
as written; the kata needed no
workaround (classification: none).

Mend probing notes. There is no
`karac mend` subcommand in this karac
(kara-wt-kata, checked `--help`
2027-01-02); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
in `/tmp` with likely user mistakes
introduced. Three mistakes were
introduced. (1) Python-style direct
iteration, `for x in nums` over the
`ref Vec[i64]` parameter (with `x ==
target`): this checks clean with no
diagnostics and runs byte-identical
as written, and `karac fix` reports
no fixable diagnostics -- the
spelling is simply accepted. (2)
Python-style `len(nums)` for
`nums.len()`: `error[E0100]:
undefined name 'len': 'len' is a
method: 'v.len()'`, with a
machine-applicable fix; `karac fix`
applied 2 fixes and rewrote it to
`nums.len()`, after which the copy
checks clean and runs byte-identical
(fix: fixed). (3) Rust-style path
`Vec::filled(2 * n + 4, 0)`:
`error[E0001]: 'Vec::filled' is
Rust's '::' path -- Kara writes a
path with '.': 'Vec.filled'`, with a
machine-applicable fix; `karac fix`
applied 1 fix and rewrote it to
`Vec.filled(...)`, after which the
copy is identical to the star arm,
checks clean and runs byte-identical
(fix: fixed). Gaps filed: none by
this kata; duplicate: none found;
unfiled: none -- every mistake was
either accepted as written or
machine-fixed.

All three arms print the same 3
lines: the structured cases
`5,10,0,0,1,0,1,1,4,1,3,4,2,6,3,1,9,9,6,6,11,9`,
a big case of 200 cases of length
120 with values drawn as 2, 2, 1, 3
(LCG seed 3737, target 2, no zero
answers) (`big case: checksum
255349961`), and 1000 random cases
(length 1..12 over values 1..3,
target 1..4, seed fresh; 387 answers
zero) (`1000 random cases: checksum
122747656`).
`count_subarrays_with_majority_element_i.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is between 0 and n(n+1)/2 and at least the occurrence count of target |
| P6 | the answer is 0 exactly when target is absent, and n(n+1)/2 when every element is target |
| P7 | the LeetCode examples and structured cases: 5, 10, 0, 0, 1, 0, 1, 1, 4, 1, 3, 4, 2, 6, 3, 1, 9, 9, 6, 6, 11, 9 |
| P8 | exhaustive arrays of length <= 8 over {1, 2}, targets 1, 2, 3 |
| P9 | exhaustive arrays of length <= 6 over {1, 2, 3}, targets 1, 2, 3, 4 |
| P10 | the 200 big cases fold to 255349961, no zero answers |
| P11-P12 | the 1000 random cases fold to 122747656, 387 zero answers, star deterministic |
| P13-P22 | n = 1000 (all arms and oracle): all target 500500, target absent 0, alternating either phase 125250, half target then half not (either order) 250000, a single target in the middle 1, blocks of ten 226725, all 10^9 with target 10^9 500500, two-thirds target repeating 499169 |

All 43,858 checks pass: `1000 cases:
checksum 122747656, 43858 checks over
3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 1000
cases generated in the loop, each
`nums` of length 1000 (the constraint
cap) with values drawn as 2, 2, 1, 3
uniformly, so target 2 is half the
draws and the prefix sums wander
around 0 instead of drifting, from
the LCG seeded 3737 continuing across
cases; generation is inside the timed
region. Every implementation prints
`1000 cases: checksum 278186078`,
verified on Kara (`karac check` and
the release build), Rust (with and
without overflow checks), C and
Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested,
no Go toolchain here.

BENCHTAB

Measured whole-process medians (kara-build.sh lock, KARAC_AUTO_PAR=0, warmup + median of 5, Python median of 3, load ~1.0; relative only, sinks identical kara/rust/rust-overflow/c/python; Go untested, no Go toolchain):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 29 ms |
| Rust (`rustc -O`) | 30 ms |
| Rust (`rustc -O`, overflow-checks) | 33 ms |
| C (`clang -O3`) | 21 ms |
| Go (seq) | untested |
| Python 3 | 1.74 s |
