# 3431. Minimum Unlocked Indices to Sort Nums

Given an array `nums` whose values are only 1, 2
and 3, and a binary array `locked` of the same
length, call `nums` **sortable** if it can be
sorted into non-decreasing order by adjacent
swaps, where swapping indices `i` and `i + 1` is
allowed only when `nums[i] - nums[i + 1] == 1`
and `locked[i] == 0`. One operation unlocks any
index, setting `locked[i]` to 0. Return the
minimum number of operations that makes `nums`
sortable, or -1 if no amount of unlocking can.

```
nums = [1,2,1,2,3,2],   locked = [1,0,1,1,0,1]   ->  0
nums = [1,2,1,1,3,2,2], locked = [1,0,1,1,0,1,0] ->  2
nums = [1,2,1,2,3,2,1], locked = [0,0,0,0,0,0,0] -> -1
```

In the first example swapping indices 1 with 2
and 4 with 5 sorts the array, and both gates
(`locked[1]` and `locked[4]`) are already 0. In
the second, unlocking indices 2 and 5 lets the
swaps 1-2, 2-3, 4-5 and 5-6 sort it. In the
third a 3 sits before a 1, and the only swaps
that ever exist are `(2,1) -> (1,2)` and
`(3,2) -> (2,3)`: a 3 and a 1 can never cross,
so the array is unsortable however much is
unlocked. Note the gate is the *left* index of
the swap: `locked[n - 1]` never gates anything,
and unlocking an index does not move any value
by itself -- it only permits swaps across that
gate. This is not a free permutation of unlocked
positions.

**Constraints:** `1 <= n <= 10^5`;
`1 <= nums[i] <= 3`; `locked.length == n`;
`0 <= locked[i] <= 1`. Each arm is
`fn min_unlocked_indices(nums: Vec[i64], locked:
Vec[i64]) -> i64` (the solution arm as
`Solution.min_unlocked_indices`; the brute arm as
`min_unlocked_indices_brute`). The empty array
(outside the constraints) answers 0 on all three
arms; values outside 1..3 and non-binary
`locked` entries are outside the defined problem
and the arms are not required to agree there.

The key observation is which gates sorting must
cross. Let `first2` / `first3` be the first
positions of 2 and 3 and `last1` / `last2` the
last positions of 1 and 2. If `first3 < last1`
some 3 sits before some 1 and the answer is -1.
Otherwise every 2 starting before the last 1
must cross 1s rightward through each gate in
`[first2, last1)`, and every 3 before the last 2
must cross 2s through each gate in
`[first3, last2)`, so every locked gate in the
union of those two intervals must be unlocked --
and unlocking exactly those suffices, by
repeatedly swapping any allowed inverted pair.
The three arms are three ways of reaching that
count: read the intervals off the endpoints and
tally the locked gates in their union, charge
the same gates slice by slice in one sweep, or
try unlock subsets smallest-first and literally
perform the swaps.

## Approaches

| file | mechanism |
|---|---|
| `minimum_unlocked_indices_to_sort_nums.kara` ★ | the two gate intervals: `position` / `rposition` find `first2`, `last1`, `first3`, `last2` (absent values get the sentinels `n` and `-1`, making the interval empty), `first3 < last1` answers -1, and an `enumerate` / `filter` / `count` over `locked` tallies locked gates in `[first2, last1)` union `[first3, last2)`, counting an overlapped gate once. O(n) time, O(1) extra space |
| `minimum_unlocked_indices_to_sort_nums_solution.kara` | the Solution template's arm: one sweep carrying the running maximum `mx` and `cnt`, the locked gates since the last rise to a new maximum or drop one below it. A drop of exactly one (`mx == nums[i] + 1`) charges `cnt` into the answer -- the next slice of one of the two intervals, so the charges telescope; a rise discards `cnt` (gates before the first 2 / first 3 are never crossed); a drop of two is a 1 under a max of 3, a 3 before a 1, and answers -1. O(n) time, O(1) extra space |
| `minimum_unlocked_indices_to_sort_nums_brute.kara` | the definition literally: enumerate subsets of the locked indices to unlock, smallest first (masks over the locked positions grouped by popcount), and test each by performing allowed swaps in passes until none applies, then checking sortedness. The greedy pass order cannot strand a sortable array -- the only overlapping swap pair is on `(3,2,1)`, and both orders leave an uncrossable `(3,1)` -- which the differential's BFS oracle confirms. O(2^m * n^2) time for `m` locked indices, O(n) extra space |
| `differential.kara` | the three arms against a BFS oracle (the same unlock subsets, but sortability by breadth-first search over every reachable arrangement), fifteen more properties, and fixed example / empty / irrelevant-last-gate / `(3,1)` cases |

Idiomatic probing notes. `position` and
`rposition` both exist on `VecIter` and return
an `Option` (`Some(1)` printed for a hit,
probed), and `.unwrap_or(n)` / `.unwrap_or(-1)`
supply the absent-value sentinels directly, so
the star arm needs no hand-rolled endpoint scan.
The tally as
`locked.iter().enumerate().filter(|(i, s)| s == 1
and ((i >= first2 and i < last1) or (i >= first3
and i < last2))).count()` checks as written, with
the endpoints captured by the closure and `count`
returning `i64` (probed); the Python mirror
spells the endpoints with `next(...)` over
`enumerate` and its reverse. Kara's `%` keeps the
sign of the dividend -- `-1 % 1000000007` is `-1`
(probed) -- so the harness checksum folds
`got + 1` rather than `got`, keeping it
nonnegative and byte-identical to the Python
mirror when an answer is -1. In the differential,
the BFS queue's first draft pushed the borrowed
parameter and moved an element out of an index:
`error[E0200]` ("cannot give away parameter
`nums`: a bare parameter borrows ... hand on a
copy with `.clone()`") and
`error[E_INDEX_MOVE_NON_COPY]` on
`let a = queue[head]`, both with the fix named in
the diagnostic; the oracle clones in both places.
`Vec` equality and in-place `sort()` check as
written (probed), as do the brute arm's mask
operations `1 << m`, `(mask >> j) & 1`.
`karac fmt --check` would collapse the harness's
shown-case list onto one line, drop the
parentheses around the filter's interval test and
the mask operations, and expand the differential's
`Tally` struct, exactly as it would for the
neighbouring katas; they stay in the pattern's
shape.

All three arms print the same 3 lines: the
examples above plus `[]`, `[1]`, `[2,1]` locked
at gate 0, `[2,1]` locked only at the irrelevant
last gate, `[3,2]` fully locked, `[3,1]`
unlocked, a sorted `[1,1,2,2,3,3]` fully locked,
`[2,2,1,1]`, `[1,3,2]`, `[2,1,2,1]`, `[1,2,2,1]`,
`[3,2,2]` and `[2,3,2]` fully locked
(`0 2 -1 0 0 1 0 1 -1 0 3 1 3 2 2 1`); a big case
of 10000 values, sorted blocks of 1s, 2s and 3s
with one inverted pair at each boundary (a 2 at
index 3999 before a 1 at 4000, a 3 at 7000 before
a 2 at 7001), so exactly gates 3999 and 7000 must
be unlocked, and only ten indices are locked --
the two required gates and eight irrelevant ones
-- which is what lets the brute arm enumerate
unlock subsets of a 10000-long array at all
(`big case: 2`); and 2000 random cases from the
LCG (`n` in 1..10, values in 1..3, locked bits in
0..1 drawn value-then-locked per index, small
enough for the brute arm's subsets)
(`2000 random cases: checksum 125658420`). The
checksum folds each answer in as
`check = (check * 131 + got + 1) % 1000000007`,
the `+1` absorbing the -1 answers.
`minimum_unlocked_indices_to_sort_nums.py`
mirrors the ★ arm (endpoints by `next(...)`,
locked gates tallied over the interval union)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a BFS oracle: unlock subsets are tried
smallest-first as in the brute arm, but
sortability is decided by breadth-first search
over every reachable arrangement (visited
arrangements encoded in base 4), exploring every
swap sequence rather than the brute arm's single
greedy pass order. No arm searches the
arrangement space: the star counts locked gates
in two intervals, the solution charges them in
one sweep, and the brute performs one maximal
swap sequence per subset. 1500 random cases from
the LCG (`n` in 0..8, values in 1..3, locked bits
in 0..1, so the empty array, missing values,
impossible 3-before-1 orders and irrelevant
locked gates all occur), plus fixed example,
empty, irrelevant-last-gate and `(3,1)` cases on
all three arms and the oracle before the loop.
During authoring the interval and sweep formulas
were also checked exhaustively against the same
subset-plus-BFS definition in Python over every
`nums` / `locked` pair with `n <= 8`
(2,015,539 cases, no mismatch).

| | property |
|---|---|
| P1 | the three arms equal the BFS oracle |
| P2 | bounds: -1, or between 0 and the locked count |
| P3 | unlocking everything up front collapses the answer to 0 exactly when sorting was possible |
| P4 | locking everything is monotone: impossibility persists, the count never drops |
| P5 | unlocking one locked index for free moves the answer by at most one and never rescues an impossible array |
| P6 | appending locked 3s changes nothing |
| P7 | prepending a locked 1 changes nothing (endpoints and intervals shift together) |
| P8 | an already sorted array answers 0 whatever is locked |
| P9 | removing every 3 leaves an always-sortable 1/2 array at the `[first2, last1)` part of the answer |
| P10 | removing every 1 leaves an always-sortable 2/3 array at the `[first3, last2)` part |
| P11 | appending a 1 makes any array containing a 3 impossible, and otherwise never lowers the answer |
| P12 | locking the last gate changes nothing (no swap uses it) |
| P13 | unlocking exactly the two intervals' gates leaves a possible array needing 0 further unlocks (solution arm) |
| P14 | impossibility needs both a 1 and a 3 present |
| P15 | the arms agree |

All 26,243 checks pass: `1500 cases: checksum
42242602, 26243 checks over 3 arms: 0 failures`.
The checksum folds each answer in with a +1
offset, since answers can be -1 on these cases.

## Benchmarks

The bench runs the ★ arm on 200 arrays from the
LCG, each 25000 values -- 1/2 in the first half,
2/3 in the second, so no 3 sits before a 1 and
every answer is a real count rather than -1 --
with random locked bits drawn value-then-locked
per index, folding each answer into the
checksum. Every implementation prints
`200 queries: checksum 354150042`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 3.0 with sibling katas running, so
the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
104 ms, Rust 283 ms, C 184 ms, Python 5.27 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
