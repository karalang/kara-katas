# 3637. Trionic Array I

Given an integer array `nums` of
length `n`, return whether it is
trionic: there exist indices `p` and
`q` with `0 < p < q < n - 1` such
that `nums[0...p]` is strictly
increasing, `nums[p...q]` is strictly
decreasing, and `nums[q...n - 1]` is
strictly increasing. The three
segments share the turning points
`p` (the peak) and `q` (the valley),
and each segment contains at least
one step, so a trionic array has at
least four elements and no flat step
anywhere.

```
nums = [1, 3, 5, 4, 2, 6] -> true
nums = [2, 1, 3] -> false
```

In the first example `p = 2` and
`q = 4` work: `[1, 3, 5]` strictly
rises, `[5, 4, 2]` strictly falls
and `[2, 6]` strictly rises. In the
second there is no way to pick `p`
and `q`: three elements cannot hold
three nonempty segments.

**Constraints:** `3 <= n <= 100` and
`-1000 <= nums[i] <= 1000`. Each arm
is `fn is_trionic(nums: ref
Vec[i64]) -> bool` (the solution arm
as `Solution.is_trionic`; the brute
arm as `is_trionic_brute`). An array
shorter than 4 is below the segment
minimum (and empty or singleton
arrays are outside the constraints)
but answers false in every arm, as
the harness checks.

## Approaches

The turning points are forced: the
peak `p` must be where the opening
rise stops and the valley `q` where
the following fall stops, so the
star arm decides the question in one
scan of three phases -- walk up
while each step rises, then down
while each step falls, then up
again, accepting exactly when the
walk ends at `n - 1` after moving in
every phase. The Solution arm
commits to no turning points and
tabulates instead: `pref_inc[p]`
says the whole prefix `nums[0..p]`
strictly rises, `suff_inc[q]` says
the whole suffix `nums[q..n - 1]`
strictly rises, and `down_run[p]` is
the length in steps of the strictly
falling run starting at `p`, so a
peak works when some valley in its
falling range has a rising suffix,
which a prefix count of `suff_inc`
answers for the whole range at once.
The brute arm is the literal
definition: every pair `0 < p < q <
n - 1` with all three segments
checked step by step -- only about
5000 pairs at the ceiling, so it
runs at constraint scale too. The
differential checks all three
against an independent oracle that
forgets the values and runs a state
machine over the direction of each
adjacent step, sharing no mechanism
with any arm.

| file | mechanism |
|---|---|
| `is_trionic.kara` ★ | single scan in three phases sharing one index: walk up while steps rise, then down while steps fall, then up again; accept exactly when every phase moved and the walk ends at `n - 1`; `O(n)` time, `O(1)` extra space |
| `is_trionic_solution.kara` | the Solution template's arm: prefix-rise and suffix-rise boolean tables plus falling-run lengths, with a prefix count of suffix-rise entries answering whether any valley in a peak's falling range has a rising suffix; `O(n)` time, `O(n)` space |
| `is_trionic_brute.kara` | literal definition: every pair `0 < p < q < n - 1` with all three segments checked step by step against their strict inequality; `O(n^3)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (a state machine over adjacent-step directions: before any step, first rise, fall, second rise, dead -- no phase scan, no run tables, no pair enumeration), twenty-six properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive sweeps (81 length-4 arrays over -1..1 and 243 length-5 arrays over 0..2), and constraint-scale cases at `n = 100` against closed-form answers (all three arms) |

Idiomatic probing notes. A `Vec` of
`Vec[i64]` harness cases iterated by
reference and passed straight to the
`ref` parameter, a bool-to-bit
helper folded into the checksums,
three `while` phases sharing one
index, `Vec[bool]` tables from
`Vec.filled` with indexed
assignment, a backward `while` loop
filling the suffix tables, a
`Vec[i64]` prefix-count table,
nested index loops over the `ref`
parameter with an ok flag per pair,
and the oracle's direction state
machine were all probed with `karac
check` and runs and work as written.
No gaps (classification: none).

All three arms print the same 3
lines. The first line is the answers
of the two examples above (true,
false) plus extras, printed as bits
(1 for true, 0 for false), in order:
the two shortest trionic shapes;
only increasing and only decreasing;
up-then-down with no final rise and
down-then-up; a flat step in the
middle, first and last segments; an
extra wiggle (up, down, up, down,
up); the constraint extremes -1000
and 1000; all-negative values; all
flat; the two length-3 shapes; a
long trionic array with three steps
in every segment; and the empty and
singleton arrays: `1 0 1 1 0 0 0 0 0
0 0 0 1 1 0 0 0 1 0 0`; a big case
folding the 125 constructed cases
with `x`, `y` and `z` each in 0..4
(`nums = [x, 2 + y, 4 - z, 1 + x, 3
+ z]`, 60 of them trionic) (`big
case: checksum 252509690`); and 1000
random cases from the LCG (seed
`3637`: each case first draws a
kind; kind 0 builds a trionic array
from three segment lengths each
uniform in 1..3 steps, a start
uniform in -2..2 and step sizes
uniform in 1..3, up then down then
up, while kind 1 draws a length
uniform in 3..9 and values uniform
in -3..3; 525 of the 1000 are
trionic) (`1000 random cases:
checksum 935818489`). Every checksum
folds an answer bit as `check =
(check * 131 + bit) % 1000000007`.
`is_trionic.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no
mechanism with any arm: it forgets
the values and runs a state machine
over the direction of each adjacent
step -- state 0 before any step, 1
in the first rise, 2 in the fall, 3
in the second rise, 4 dead. An up
step moves 0 to 1 and 2 to 3 and
holds 1 and 3, a down step moves 1
to 2 and holds 2 but kills 0 and 3,
and a flat step kills every state,
so the array is trionic exactly when
the machine ends in state 3 -- no
phase scan with a shared index, no
prefix/suffix tables, no enumeration
of `p` and `q` pairs. Cases are
1000 random cases from the LCG (seed
`3637`, the same generation as the
harness), the 125 constructed cases,
the structured harness cases,
exhaustive sweeps (every length-4
array over -1..1, 81 cases, and
every length-5 array over 0..2, 243
cases), and constraint-scale cases
at `n = 100` against closed-form
answers where all three arms run (a
rise-fall-rise pattern answering
true; a pure rise, a pure fall, a
rise then a fall with no final rise,
the trionic pattern with one step
flattened in its fall, and a strict
alternation, all answering false).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, true and false, on the star arm |
| P6 | a trionic array has at least 4 elements and its first and last steps both rise |
| P7 | shifting every value by 7 changes nothing |
| P8 | scaling every value by 3 changes nothing |
| P9 | an array and its negation are not both trionic |
| P10 | an array and its reversal are not both trionic |
| P11 | appending a duplicate of the last value answers false |
| P12 | prepending a duplicate of the first value answers false |
| P13 | appending a value far above the last keeps a trionic array trionic |
| P14 | prepending a value far below the first keeps a trionic array trionic |
| P15 | appending a value far below the last answers false |
| P16 | prepending a value far above the first answers false |
| P17 | flattening the first step answers false |
| P18 | cubing every value changes nothing |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P21 | exhaustive: 81 length-4 arrays over -1..1 and 243 length-5 arrays over 0..2, all three arms against the oracle |
| P22 | constraint scale at `n = 100`: the rise-fall-rise pattern true, and the pure rise, pure fall, rise-then-fall, flattened-step and alternating patterns false (all three arms) |
| P23 | each generated case is in the valid domain: length 3..10, values in -20..20 |
| P24 | the star arm is deterministic |
| P25 | the checksum folded from the oracle's answer bits is the checksum folded from the star arm's, at the harness random checksum |
| P26 | trionic and non-trionic answers both actually occur among the random cases |

All 19,772 checks pass: `1000
cases: checksum 935818489, 19772
checks over 3 arms: 0 failures`. The
checksum folds in each oracle answer
bit as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000
queries, each at the constraint
ceiling of `n = 100` generated in
the loop from the LCG seeded `3637`
(`state = (state * 1103515245 +
12345) % 2147483648`, draw `state /
65536`), continuing across queries.
Each query draws a kind, then the
first and middle segment lengths,
each uniform in 20..39 steps (the
last segment takes the remaining
steps), then one step size uniform
in 1..3 per step, walking up from
-300, then down, then up. Kind 0 is
trionic as built; kind 1 flips the
very last step down, so the array
rises, falls, rises and falls once
at the end and is not trionic, while
the scan still walks the whole array
either way -- 9912 of the 20000
queries are trionic, and values stay
within -400..0, inside the
constraint range. Generation is
inside the timed region for every
implementation. The sink folds every
answer bit as `check = (check * 131
+ bit) % 1000000007`. Every
implementation prints `20000 cases:
checksum 867909156`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-
run`), the Rust mirror (`rustc -O`,
and the overflow-checks twin), the C
mirror (`cc -O2` and `clang -O3`)
and the Python mirror. The Kara
bench binary is built and measured
by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`,
builds with `karac build
--release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5,
Python median of 3; KARAC_AUTO_PAR=0;
VM load ~0.4-1.1, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 14 ms |
| Rust (`rustc -O`) | 14 ms |
| Rust (`rustc -O`, overflow-checks) | 14 ms |
| C (`clang -O3`) | 10 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.86 s |
