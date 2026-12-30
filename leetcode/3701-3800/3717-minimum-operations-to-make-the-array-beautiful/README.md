# 3717. Minimum Operations to Make the Array Beautiful

You are given an integer array `nums`.
An array is called **beautiful** if
for every index `i > 0`, the value at
`nums[i]` is **divisible** by
`nums[i - 1]`. In one operation, you
may **increment** any element
`nums[i]` (with `i > 0`) by `1`.
Return the **minimum number of
operations** required to make the
array beautiful.

```
nums = [3, 7, 9] -> 2   ([3, 9, 9])
nums = [1, 1, 1] -> 0
nums = [4]       -> 0
```

This is a premium problem; the
statement, examples and constraints
above were verified against two
public mirrors of the problem (both
agree that the operation applies only
to `i > 0`, so `nums[0]` can never
change). Constraints as mirrored:
`1 <= nums.length <= 100`,
`1 <= nums[i] <= 50`. Each arm takes
`nums: ref Vec[i64]` and returns
`i64` (Solution as
`Solution.min_operations`, brute as
`min_operations_brute`). Outside the
constraints the empty array answers 0.

The trap is greedily rounding each
element up to the nearest multiple of
the previous one: `[6, 13, 24]` costs
17 that way (18, then 36), but ending
the middle element at 24 costs 11 in
total. Which value an element ends at
matters as much as what it cost.

## Approaches

All three arms cap ending values at
`2 * max(nums)`. No optimal array
needs more: once a value exceeds
`max(nums)`, an optimal suffix stays
constant (a strict rise at least
doubles it, and lowering the risen
suffix back to the previous value
keeps every divisibility and every
lower bound for less cost), and a
constant suffix above the cap can be
lowered to the smallest multiple of
the value before it that clears every
remaining original, which is at most
the cap. The cap is stated relative
to `max(nums)`, so the arms do not
depend on the mirrored value bound.

The star arm keeps sparse states
`(ending value, cheapest cost)` and
pushes each state forward to every
multiple of its value that clears the
next element. The Solution arm keeps
a dense `dp[v]` over ending values
and pulls: ending at `v` requires the
previous ending value to be a divisor
of `v`, so it reads `dp[d]` over the
divisors of `v`. The brute arm tries
every `(pre, cur)` pair and tests
`cur % pre == 0` literally. The
differential oracle searches the
literal operation graph by memoized
recursion on `(index, previous final
value, current value)` -- increment
by 1, or accept when divisible -- with
a value cap of `3 * max(nums)`,
strictly above the arms' cap, so it
also probes the cap argument.

| file | mechanism |
|---|---|
| `minimum_operations_to_make_the_array_beautiful.kara` ★ | sparse DP over reachable ending values, push to multiples; `O(n * cap log cap)` |
| `minimum_operations_to_make_the_array_beautiful_solution.kara` | dense DP over ending values, pull through divisors; `O(n * cap log cap)` |
| `minimum_operations_to_make_the_array_beautiful_brute.kara` | every `(pre, cur)` pair, literal `cur % pre == 0`; `O(n * cap^2)` |
| `differential.kara` | three arms against a literal-operation oracle; structured cases, every array of length <= 4 over values 1..6, 1000 random cases (oracle), 200 big cases (arms vs each other), length-100 scale patterns |

Idiomatic probing notes.
`Vec[Vec[i64]]` literals including an
empty inner `[]`, iterating them with
`cases.iter()` into a `ref Vec[i64]`
parameter, `Vec.filled(cap + 1, inf)`
tables, and memoized recursion taking
`memo: mut ref Vec[i64]` were probed
with `karac check` and runs and work
as written. No gaps (classification:
none for the kata).

Mend probing notes. There is no
`karac mend` subcommand in the newest
karac (kara-wt-bugs-a, checked
`--help` 2026-12-30); the mend loop
here is `karac check --output=json`
plus `karac fix` on copies of the
star arm with likely user mistakes
introduced. Three mistakes were
introduced into copies of the star
arm. (1) Python `len(nums)`:
`error[E0100]: undefined name 'len':
'len' is a method: 'v.len()'` -- fix
rewrote to `nums.len()`, recheck
clean, byte-identical to the star.
(2) Rust `Vec::new()`:
`error[E0001]: 'Vec::new' is Rust's
'::' path -- Kara writes a path with
'.': 'Vec.new'` -- fix applied,
recheck clean (`Vec.new()` is a valid
spelling here). (3) Python `elif`:
`error[E0001]: 'elif' is Python: Kara
writes 'else if'` -- fix applied,
recheck clean, byte-identical to the
star. No misleads, no unfiled gaps.

All three arms print the same 3 lines:
the structured cases `2 0 0 11 4 1 3
48 49 3 0 0 0 1 4 20 11 9 14 0 4 10
96 0`, a big case of 200 arrays of
length 30 with values in 1..50 (LCG
seed 3717; answers range 530..1978)
(`big case: checksum 553247150`), and
1000 random cases (length 1..8,
values 1..12, seed fresh) (`1000
random cases: checksum 700532078`).
`minimum_operations_to_make_the_array_beautiful.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is 0 exactly for already-beautiful arrays, and never exceeds the greedy nearest-multiple cost |
| P6 | the LeetCode examples and structured cases: 2, 0, 0, 11, 4, 1, 3, 48, 49, 3, 0, 0, 0, 1, 4, 20, 11, 9, 14, 0, 4, 10, 96, 0 |
| P7 | exhaustive arrays of length <= 4 over values 1..6 |
| P8 | the 200 big cases fold to 553247150 (arms vs each other; oracle state space too large there) |
| P9 | the 1000 random cases fold to 700532078 |
| P10 | answer 0 (175) and answer >= 20 (386) occur in those counts |
| P11 | the star arm is deterministic |
| P12-P14 | length 100: `[49, 1]` repeated answers 2400, `[50, 49]` repeated answers 50, `1..50` twice answers 1721 (all three arms) |

All 16,911 checks pass: `1000 cases:
checksum 700532078, 16911 checks over
3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 300 cases
generated in the loop, each an array
of length 100 with values in 1..50,
LCG seeded 3717 continuing across
cases; generation is inside the timed
region. Every implementation prints
`300 cases: checksum 563335010`,
verified on Kara (`karac check` and
the built binary), Rust (with and
without overflow checks), C and
Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested,
no Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1 at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 7 ms |
| Rust (`rustc -O`) | 8 ms |
| Rust (`rustc -O`, overflow-checks) | 8 ms |
| C (`clang -O3`) | 5 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.15 s |
