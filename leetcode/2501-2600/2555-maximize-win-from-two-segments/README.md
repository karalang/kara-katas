# 2555. Maximize Win From Two Segments

There are some prizes on the X-axis. You are given an integer array
`prizePositions` that is sorted in non-decreasing order, where
`prizePositions[i]` is the position of the `i`th prize. There could be
different prizes at the same position on the line. You are also given
an integer `k`.

You are allowed to select two segments with integer endpoints. The
length of each segment must be `k`. You will collect all prizes whose
position falls within at least one of the two selected segments
(including the endpoints of the segments). The two selected segments
may intersect.

Return the **maximum** number of prizes you can win if you choose the
two segments optimally.

```
prizePositions = [1,1,2,2,3,3,5], k = 2  ->  7    [1, 3] and [3, 5]
prizePositions = [1,2,3,4],       k = 0  ->  2    [3, 3] and [4, 4]
```

**Constraints:** `1 <= prizePositions.length <= 10^5`; `1 <=
prizePositions[i] <= 10^9`; `0 <= k <= 10^9`; `prizePositions` is sorted
in non-decreasing order.

## Approaches

| file | mechanism |
|---|---|
| `win.kara` ★ | a sliding window: for each right end, the left end moves up until the window spans at most `k`. The best pair is this window plus the best window ending before its left end, kept in `best[i]`, the most one window takes among the first `i` prizes. O(n) |
| `win_binary.kara` | each window's end found with `partition_point`, a suffix maximum of window sizes from the back, and each window added to the best one starting at its end. O(n log n) |
| `win_naive.kara` | the statement as written over starts at prizes: every pair of segments starting at a prize position, every prize tested against both. O(n^3) |
| `win_rec.kara` | recursion with a memo: from prize `i` with `left` segments to place, either skip the prize or start a segment there and continue past it, over a `3 x n` table |
| `win_iter.kara` | iterators: the window ends from `partition_point` in a `map`, the suffix maximum from a reversed `scan`, and the answer from `enumerate` and `max` |
| `win_solution.kara` | LeetCode's Rust template: `i32` positions, the two-pointer window and a `dp` in `usize`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more; then 2000 random cases of 1 to 10 positions to 30 with a `k` to
10, and 20 cases of 1 to 60 positions to 10^9 with a `k` to 10^8, as a
total and a checksum. `win.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every pair of segments
starting at prize positions on 20000 random cases of 1 to 9 positions
to 20 with a `k` to 8, and the two agreed on all of them. A segment can
always slide right until it starts at a prize without losing one, so
those starts suffice.

## Check and fix

`check` reported nothing on the five Kāra arms as first written.

The template wrote `struct Solution;`, `Vec<i32>`, `vec![0usize; n +
1]` and a `Solution::maximize_win(..) as i64` call. `check` reports 3
errors and `karac fix` carries the arm in one call, reporting 7 edits:
`struct Solution {}`, `Vec[i32]`, `Vec.filled(n + 1, 0)`, the call
through `Solution.`, and the `as i64` widening dropped, the `i32`
result widening on its own. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every pair of segments `[a, a + k]` and `[b, b + k]` with `a`
and `b` at every integer from the first position less `k` to the last,
and the most prizes the two cover together. It checks 400 random cases
of 1 to 10 sorted positions from 1 to 30 (repeats allowed) and a `k`
from 0 to 10; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | every position doubled and `k` doubled plus one: the same answer |
| P3 | the positions mirrored (31 less each, sorted again): the same answer |
| P4 | every prize doubled: twice the answer |
| P5 | `k` one larger: no fewer |
| P6 | each arm agrees with at least three of the other five |

P2 holds because a gap `g` fits in `k` exactly when `2g` fits in `2k +
1`; an arm that tests the gap with `<` instead of `<=` reads the two
differently. The first draft's P2 (every position moved up by 1000:
the same answer) killed none of the thirty-one edits, since no edit
reads a position on its own, so it was replaced.

The differential prints `400 cases, total 1664: checksum 265367942,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the best before the window read one late | P1 137, P4 220, P6 137 |
| M4 | ★: the window one short | P1 400, P4 400, P6 400 |
| M5 | ★: the second window dropped | P1 345, P6 345 |
| M7 | binary: the suffix max not carried | P1 43, P6 43 |
| M8 | binary: the second window from one past its end | P1 177, P4 177, P6 177 |
| M10 | binary: the last start skipped | P1 39, P4 39, P6 39 |
| M12 | naive: a prize at the segment end missed | P1 83, P2 83, P3 61, P6 83 |
| M13 | naive: a prize in both counted twice | P1 264, P6 264 |
| M14 | naive: the last pair kept, not the best | P1 360, P3 58, P6 360 |
| M16 | rec: the window stops before p + k | P1 135, P2 135, P6 135 |
| M19 | rec: the skip spends a window | P1 111, P3 130, P6 111 |
| M20 | rec: the memo keyed on i alone | P1 230, P6 230 |
| M22 | iter: the suffix not reversed | P1 135, P3 77, P4 66, P5 4, P6 135 |
| M24 | iter: the window from position 0 | P1 181, P3 97, P4 114, P6 181 |
| M25 | iter: the first start dropped | P1 237, P3 93, P4 237, P6 237 |
| M26 | solution: the window may span k + 1 | P1 86, P6 86 |
| M29 | solution: k halved on the way in | P1 197, P6 197 |

P1 and P6 kill all seventeen, P4 seven, P3 six, P2 two and P5 one:
only the iter arm's suffix left unreversed makes a larger `k` win
fewer.

One of the thirty-one first edits was replaced, equivalent and
surviving: the naive arm's second segment placed to end at a prize
rather than start at one (a segment can slide left until it ends at a
prize just as it can slide right until it starts at one). It became
M14.

Fourteen are not kept, and none survives. Thirteen fail exactly as
another edit, since the arms share their steps: the window allowed
`k + 1` in the ★ arm and the template (M1, M26); the best so far not
carried in the ★ arm, the binary and iter arms' suffix and the
template's `dp` (M3, M7, M23, M28); the window end found with `<` in
the binary, rec and iter arms (M6, M16, M21); the window measured from
0 in the binary arm and the memo keyed on `i` alone (M9, M20); the
last start skipped and the second segment never the first (M10, M11);
one window only in the ★ arm and the rec arm (M5, M17); the best before
the window read one late in the ★ arm, the rec arm's take restarting
one past `i` and the template's `dp[i]` (M2, M18, M27); the iter arm's
first start dropped and the template's first prize dropped (M25, M30);
and the ★ arm's best taken at `left - 1` and the binary arm's second
window from one past its end (M31, M8). The other one (M15, the naive
arm's first start skipped) fails in a way of its own and is left out
only because each arm keeps three.

## Verification

Every arm prints the same output as `win.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 1.2 s (the naive arm the slowest) and
the differential 2.6 s; under `karac __mir-llvm-asan` the arms take 0.4
to 0.6 s and the differential 0.9 s.

## Benchmarks

The bench builds 40 cases of 10^5 sorted positions to 10^9 once from
its own generator, then makes 10 passes. Each pass asks every case,
starting at an offset the checksum so far picks, with a `k` the pass
sets (5000, then 20000 more each pass), and folds each answer plus the
pass into the checksum. The bench uses the ★ arm in all five
languages. Every implementation prints `10 passes over 40 cases of
100000 prizes: checksum 843481958`.

BENCHTAB
