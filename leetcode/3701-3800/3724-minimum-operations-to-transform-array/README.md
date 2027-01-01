# 3724. Minimum Operations to Transform Array

Given integer arrays `nums1` of
length `n` and `nums2` of length
`n + 1`, transform `nums1` into
`nums2` in as few operations as
possible, where one operation
increments or decrements an element
of `nums1` by 1, or appends a copy
of an element to its end.

```
nums1 = [2,8], nums2 = [1,7,3] -> 4
nums1 = [1,3,6], nums2 = [2,4,5,3] -> 4
nums1 = [2], nums2 = [3,4] -> 3
```

This is a public problem; the
statement, examples and constraints
follow the LeetCode problem
(verified against the official
problem page 2026-12-31).
Constraints: `1 <= n ==
nums1.length <= 100000`,
`nums2.length == n + 1`, and
`1 <= nums1[i], nums2[i] <= 100000`.
Each arm takes `nums1: ref Vec[i64]`
and `nums2: ref Vec[i64]` and
returns `i64` (Solution as
`Solution.min_operations`, brute as
`min_operations_brute`).

Element `i` must travel from
`nums1[i]` to `nums2[i]`, costing
`|nums1[i] - nums2[i]|`, and exactly
one append is forced, so the answer
is `sum |nums1[i] - nums2[i]| + 1 +
extra`. The extra is 0 when the
appended value `nums2[n]` lies
between some `nums1[i]` and
`nums2[i]` -- copy that element as
it passes through `nums2[n]` -- and
otherwise the minimum distance from
`nums2[n]` to any interval endpoint
`nums1[i]` or `nums2[i]`: copy at
the nearest endpoint and walk the
copy the rest of the way. The traps
are forgetting the forced append,
charging the endpoint distance even
when an interval covers `nums2[n]`
(in the second example the nearest
endpoint is 1 away, yet the answer
is the bare lower bound 4), checking
only starting values as copy sources
(the nearest endpoint may be a
target `nums2[i]`, as in the third
example), and treating a descending
travel interval as empty. The answer
is at most `100000 * 99999 + 1 +
99999`, comfortably inside `i64`.

## Approaches

The star arm makes one pass over the
pairs, accumulating each travel
interval's width `hi - lo`, a
`covered` flag for whether some
interval contains `nums2[n]`, and the
minimum endpoint distance; it adds
the distance only when nothing
covered the target. The Solution arm
drops the flag and the endpoint scan:
a helper returns the distance from
`nums2[n]` to the interval `[lo, hi]`
itself -- zero inside, the gap to
the nearer end outside -- and the
extra is the minimum of that
distance over every element. The
brute arm transcribes the definition:
choose the copy source and the value
`v` it holds when copied, then pay
explicitly for the append, walking
the copy from `v` to `nums2[n]`,
walking the source from `nums1[src]`
through `v` to `nums2[src]` (a
detour when `v` is outside its
interval), and walking every other
element straight to its target; an
optimal `v` is a median of
`nums1[src]`, `nums2[src]` and
`nums2[n]`, so enumerating the range
between their minimum and maximum
cannot miss it. The differential
oracle walks every element one step
at a time from `nums1[i]` to
`nums2[i]`, counting steps and
recording the closest any visited
value ever gets to `nums2[n]`; the
answer is steps plus the append plus
that closest approach -- no interval
widths, no cover flag, no endpoint
or interval-distance formula, no
copy-source search.

| file | mechanism |
|---|---|
| `minimum_operations_to_transform_array.kara` ★ | one pass: interval widths, covered flag, minimum endpoint distance added only when uncovered; `O(n)` |
| `minimum_operations_to_transform_array_solution.kara` | interval widths plus minimum distance from `nums2[n]` to each `[lo, hi]` interval via a helper; `O(n)` |
| `minimum_operations_to_transform_array_brute.kara` | literal enumeration of copy source and copy value, every walk paid explicitly; `O(n^2 * value range)` |
| `differential.kara` | three arms against a step-by-step walk oracle; structured cases, every pair with n in 1..4 over {1, 3, 6}, 200 big cases, 1000 random cases, n = 100000 scale cases |

Idiomatic probing notes.
`min`/`max`, `(x - y).abs()`, a bool
`covered` flag, an if/else-if/else
expression helper, nested ranges over
computed bounds, `Vec.filled` scale
arrays with indexed assignment, and
`shown.join(" ")` were probed with
`karac check` and runs and work as
written; the kata needed no
workaround (classification: none).

Mend probing notes. There is no
`karac mend` subcommand in this
karac (kara-wt-bugs-a, checked
`--help` 2026-12-31); the mend loop
here is `karac check --output=json`
plus `karac fix` on copies of the
star arm in `/tmp` with likely user
mistakes introduced. Three probes
were run. (1) Python `abs(nums1[i] -
target)`: `error[E0100]: undefined
name 'abs': 'abs' is a method, called
on its first argument, as `x.abs()``
-- the hint is exactly right, but
`karac fix` reports no fixable
diagnostics even though the rewrite
to `(nums1[i] - target).abs()` is
mechanical. (2) Python chained
comparison `lo <= target <= hi`:
`error[E0001]: comparisons do not
chain ... write `a < b and b < c`` --
again a precise diagnosis naming the
exact rewrite, but `karac fix`
applies nothing and the file is left
unchanged. (3) Python `nums2[-1]` for
the appended target:
`error[E0200]: a position is never
negative: '[-1]' is Python's count
from the end ... 'v[v.len() - 1]', or
... 'v.last()'` -- and here `karac
fix` applied the `nums2[nums2.len()
- 1]` rewrite, after which the copy
rechecked clean and printed output
identical to the star arm. Unfiled
actionable gap candidates (no
duplicate found in the prepared
kata-gap rows, checked 2026-12-31):
machine-applicable fixes for the
`abs(x)` -> `(x).abs()` rewrite in
(1) and the chained-comparison ->
`a <= b and b <= c` rewrite in (2),
both of which the diagnostics
already spell out. Gaps filed: none;
duplicate: none; unfiled: the two
fix candidates in (1) and (2).

All three arms print the same 3
lines: the structured cases `4 4 3 1
5 5 10 10 10 10 11 10 99 8 3 6 4 2
100000 100000 1 17 96 3` (the first
three are the LeetCode examples), a
big case of 200 pairs with `nums1`
of length 18 and `nums2` of length
19, values in 1..10 (LCG seed 3724;
answers range 32..90) (`big case:
checksum 444505191`), and 1000 random
cases (length 1..12, values in 1..8,
seed fresh; 888 answers hit the
lower bound `widths + 1`, i.e. some
interval covered `nums2[n]`) (`1000
random cases: checksum 354959967`).
The checksum fold normalizes into
`0..1000000007` so every language
agrees. `minimum_operations_to_transform_array.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is at least `sum |nums1[i] - nums2[i]| + 1` |
| P6 | the answer is at most that bound plus `|nums1[0] - nums2[n]|`, and at most that bound plus `|nums2[0] - nums2[n]|` (copy element 0 before or after its walk, then walk the copy) |
| P7 | the LeetCode examples and structured cases: 4, 4, 3, 1, 5, 5, 10, 10, 10, 10, 11, 10, 99, 8, 3, 6, 4, 2, 100000, 100000, 1, 17, 96, 3 |
| P8 | exhaustive pairs with n in 1..4 over values {1, 3, 6} (22,140 cases) |
| P9 | the 200 big cases fold to 444505191, answers ranging 32..90 |
| P10 | the 1000 random cases fold to 354959967 |
| P11 | 888 of the random answers equal `widths + 1` (covered) |
| P12 | the star arm is deterministic |
| P13-P15 | n = 100000: all ones to all 100000s with target 100000 answer 9999900001 (star), all 100000s down to ones with target 50000 answer 9999900001 (Solution), all ones with target 100000 answer 100000 (star), all 100000s with target 1 answer 100000 (Solution), `[5]`/`[5,9]` answers 5 and `[1,2]`/`[3,4,10]` answers 11 (brute) |

All 164,582 checks pass: `1000
cases: checksum 354959967, 164582
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 300
cases generated in the loop, each
`nums1` of 1000 values in 1..100000
then `nums2` of 1001 values in
1..100000, LCG seeded 3724
continuing across cases; generation
is inside the timed region. Every
implementation prints `300 cases:
checksum 67087461`, verified on Kara
(`karac check`, `karac run`), Rust
(with and without overflow checks),
C and Python. `bench.sh` is generated
by `scripts/new-bench.sh`; Go
untested, no Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-31 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.4-1.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 6 ms |
| Rust (`rustc -O`) | 5 ms |
| Rust (`rustc -O`, overflow-checks) | 8 ms |
| C (`clang -O3`) | 4 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.55 s |
