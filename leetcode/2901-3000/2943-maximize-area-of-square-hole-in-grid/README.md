# 2943. Maximize Area of Square Hole in Grid

You are given the two integers, `n` and `m` and two integer arrays,
`hBars` and `vBars`. The grid has `n + 2` horizontal and `m + 2`
vertical bars, creating 1 x 1 unit cells. The bars are indexed starting
from `1`.

You can **remove** some of the bars in `hBars` from horizontal bars and
some of the bars in `vBars` from vertical bars. Note that other bars
are fixed and cannot be removed.

Return an integer denoting the **maximum area** of a *square-shaped*
hole in the grid, after removing some bars (possibly none).

```
n = 2, m = 1, hBars = [2, 3], vBars = [2]     ->  4
n = 1, m = 1, hBars = [2], vBars = [2]        ->  4
n = 2, m = 3, hBars = [2, 3], vBars = [2, 4]  ->  4
```

**Constraints:** `1 <= n <= 10^9`; `1 <= m <= 10^9`; `1 <= hBars.length
<= 100`; `2 <= hBars[i] <= n + 1`; `1 <= vBars.length <= 100`; `2 <=
vBars[i] <= m + 1`; all values in `hBars` are distinct; all values in
`vBars` are distinct.

Removing a run of `r` neighbouring bars joins `r + 1` cells into one
gap, and a gap can always be cut shorter by keeping a bar of the run,
so the side is the shorter of the two longest runs, plus one. `n` and
`m` never enter the answer.

## Approaches

| file | mechanism |
|---|---|
| `hole.kara` ★ | each bar list cloned and sorted, the longest run of consecutive bars found in one scan; the side is the shorter run plus one. O(b log b) |
| `hole_set.kara` | with a `Set`: a run is counted only from its first bar, the one whose bar below is not in the set, walking up while the next bar is. O(b) |
| `hole_map.kara` | run lengths in a `Map`, as for the longest consecutive sequence: each bar added sets the run it joins to the lengths on its two sides plus one, written at the run's two ends. O(b) |
| `hole_windows.kara` | the sorted bars read as neighbouring pairs by `windows(2)`, a `fold` carrying the current run and the longest. O(b log b) |
| `hole_solution.kara` | a Rust solution as LeetCode's Rust users write it: a closure over `&mut Vec<i32>` with `-> i32` that sorts and counts, called on each list, the side squared, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; `n = m =
10^9` with 100 bars each way, LeetCode's most, first in one run, then
against every other bar; then an area total and a checksum over 20000
random grids, `n` and `m` up to 6, 60 or 10^9, with 1 to 100 bars
walked up in steps of 1 to 1, 2 or 4 and shuffled. `hole.py` mirrors
the ★ arm and its output is byte-identical.

```
4 4 4
10201 4
20000 random grids: area total 4187559, checksum 277370254
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of bars from 1 to `n + 2` with every bar
strictly between them removable gives a gap, and a square of side `s`
needs a gap of exactly `s` across and of `s` down. It draws 1000 random
grids, `n` and `m` from 1 to 12, each bar from 2 to `n + 1` removable
with chance 1 in 2 to 4 (at least one), the lists shuffled, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the bar lists and `n`, `m` swapped: the same answer |
| P3 | every bar moved down by 3 and `n`, `m` grown by 3: the same answer |
| P4 | each bar list reversed: the same answer |
| P5 | the answer is `s * s` for a side from 2 to the shorter list's length plus 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 grids, area total 5099: checksum
438648344, 30000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the statement over the same
grids gives the same total and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the bars never sorted | P1 157, P4 62, P6 157 |
| M2 | ★: the side the longer gap | P1 600, P5 439, P6 600 |
| M3 | set: a run's length one short | P1 1000, P5 816, P6 1000 |
| M4 | set: a run walked from its top bar | P1 184, P6 184 |
| M5 | map: a run's lower end never written | P1 5, P4 5, P6 5 |
| M6 | map: a bar joins only the longer side | P1 9, P4 12, P6 9 |
| M7 | windows: bars two apart counted as neighbours | P1 143, P6 143 |
| M8 | windows: the first pair's run started at 0 | P1 120, P6 120 |
| M9 | solution: a run restarted at 0 | P1 83, P6 83 |
| M10 | solution: the run returned without the plus one | P1 1000, P5 816, P6 1000 |

## Benchmarks

The bench draws 20000 grids of 100 bars each way, LeetCode's most,
walked up from 2 in steps of 1 or 2 and shuffled, all first, then
answers each 20 times by the ★ arm in all five languages: every call
copies and sorts both lists, as the ★ arm's `clone` does (C's `qsort`,
Rust's `sort`, Go's `slices.Sort`). Every implementation prints `20000
grids of 100 bars each way, 20 rounds: checksum 334204811`.

BENCHTAB

## Verification

All five arms print the same output as `hole.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The windows arm was first written `sorted.windows(2).fold(..)`, as Rust
does. The check refused it (E0236): `windows` gives a `Vec`, not an
iterator, and an adaptor on a `Vec` needs an explicit `.into_iter()`.
It said so, and its fix inserted one. The other arms checked clean as
written.

LeetCode's Rust template took 32 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; the `mut h_bars: Vec<i32>` parameters became `own`
parameters rebound `mut`; `&mut h_bars` became `mut h_bars`;
`Solution::` took `.`, and the `|&x|`s lost their `&`. Its first run
deleted the closure's `-> i32` and left nothing in its place, so `let
(mut ans, mut cnt) = (1, 1)` took the default `i64` and the `i32` area
was refused (E0200), which no further fix could settle. The fix moves
the return type onto the binding as `Fn(..) -> i32` only when the
closure's tail can't type itself, and it did not see a local bound by
a tuple pattern or a tail of arithmetic over one (`ans + 1`). That was
B-2026-12-02-234, fixed in kara `3ea6d677fa`: the binding now reads `let
f: Fn(mut ref Vec[i32]) -> i32`, the literals are typed `1i32` from it,
and `let (mut ans, mut cnt)` became `let mut (ans, cnt)`.
