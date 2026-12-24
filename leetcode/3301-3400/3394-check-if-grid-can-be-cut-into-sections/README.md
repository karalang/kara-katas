# 3394. Check if Grid can be Cut into Sections

Given an integer `n` for an `n x n` grid with its origin at
the bottom-left corner, and a list of non-overlapping
rectangles, each `[startx, starty, endx, endy]` giving its
bottom-left and top-right corners, determine whether two
horizontal cuts or two vertical cuts can divide the grid
into three sections such that every section contains at
least one rectangle and every rectangle belongs to exactly
one section. A cut may run along a rectangle's edge, but
must not pass through its interior. Return `true` if such
cuts exist, and `false` otherwise.

```
n = 5, rectangles = [[1,0,5,2],[0,2,2,4],[3,2,5,3],[0,4,4,5]]  ->  true
n = 4, rectangles = [[0,0,1,1],[2,0,3,4],[0,2,2,3],[3,0,4,3]]  ->  true
n = 4, rectangles = [[0,2,2,4],[1,0,3,2],[2,2,3,4],
                     [3,0,4,2],[3,2,4,4]]                       ->  false
```

The first cuts horizontally at `y = 2` and `y = 4`; the
second cuts vertically at `x = 2` and `x = 3`.

**Constraints:** `3 <= n <= 10^9`;
`3 <= rectangles.length <= 10^5`;
`0 <= rectangles[i][0] < rectangles[i][2] <= n`;
`0 <= rectangles[i][1] < rectangles[i][3] <= n`; no two
rectangles overlap. The arms also honour fewer than three
rectangles, down to none (three sections cannot each hold
one, so `false`), which the harness exercises. Each arm is
`fn check_valid_cuts(n: i64, rectangles: Vec[Vec[i64]]) -> bool`
(the solution arm as `Solution.check_valid_cuts`; the brute
arm as `check_valid_cuts_brute`).

## Approaches

| file | mechanism |
|---|---|
| `check_if_grid_can_be_cut_into_sections.kara` ★ | sort the intervals each rectangle projects onto one axis and sweep them tracking the furthest end seen: a cut can sit where the next interval starts at or after that furthest end, and two such gaps on either axis give the two cuts |
| `check_if_grid_can_be_cut_into_sections_solution.kara` | the Solution template's arm as an event sweep: start (+1) and end (-1) events per axis, sorted by coordinate with ends before starts, walked with a coverage count that falls to zero exactly at the left edge of each place a cut can sit |
| `check_if_grid_can_be_cut_into_sections_brute.kara` | every pair of interior cut positions on each axis, checked literally: neither cut may pass through a rectangle's interior and all three sections must hold a rectangle -- O(n^2 * m) where the other arms do O(m log m) |
| `differential.kara` | the three arms against a merged-components oracle, eight more properties |

Idiomatic probing notes. The star arm's
`rectangles.iter().map(|r| (r[lo], r[hi])).collect()` into a
`Vec[(i64, i64)]`, with the axis indices captured by the
closure, and the tuple vector's plain `sort()` both work as
written, as do the solution arm's
`events.sort_by(|a, b| a.0.cmp(b.0).then(a.1.cmp(b.1)))`,
the harness's `(i64, Vec[Vec[i64]])` return with tuple
destructuring at the call site, the overlap test as
`rectangles.iter().all(|q| ...)` capturing the candidate
rectangle, the empty `[]` literal for the no-rectangles
case, and the bench generator's flat `Vec[bool]` occupancy
grid with indexed assignment. One surface needed the
compiler's own suggestion: reversing the rectangle list in
the differential, `rectangles.iter().rev().collect()` is
rejected with `borrow_projection_copy` -- the items are
`ref Vec[i64]` lent by the collection, and `collect` would
move each one out -- and the diagnostic's prescribed
`.cloned()` before `collect` is what the code uses. That is
the documented borrowing surface, not a workaround, so no
feature gap is filed. The unused `n` in the star and
solution arms (the cuts depend only on the rectangles)
draws no diagnostic. No other feature gap found; nothing
here needs a ledger row.

All three arms print the same 3 lines: the examples above
plus three vertical strips on a `3 x 3` grid, three
horizontal strips, a layout with one cut each way
(`[[0,0,2,2],[1,3,3,5],[3,0,5,2]]` on `5 x 5`), a staggered
layout blocking both axes
(`[[0,0,2,3],[2,0,4,2],[1,3,4,4]]` on `4 x 4`), three
separated unit squares, a spanning bar over two blocks,
and two, one and zero rectangles
(`true true false true true false false true false false false false`);
a big case, 10000 vertical strips side by side on a
`10000 x 10000` grid (`big case: true`); and 2000 random
cases from the LCG, each an `n x n` grid with `n` in
`6..9` where 30 attempts place a rectangle `1..3` wide and
`1..3` tall at a random position, kept only when it
overlaps no rectangle already placed, with unit squares
added in scan order if fewer than three landed
(`2000 random cases: checksum 739526865`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007` with `got` 1 for
`true` and 0 for `false`.
`check_if_grid_can_be_cut_into_sections.py` mirrors the ★
arm, generator and all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
merged-components oracle: merge the intervals projected
onto one axis into components -- a new component starts
where an interval begins at or after every earlier
interval has ended -- and ask whether either axis has at
least three components. 1500 random cases from the same
LCG generation as the harness.

| | property |
|---|---|
| P1 | the three arms equal the merged-components oracle |
| P2 | transposing the grid preserves the answer |
| P3 | reversing the rectangle list preserves the answer |
| P4 | reflecting left-to-right preserves the answer |
| P5 | scaling every coordinate by two preserves the answer |
| P6 | padding the grid with empty margin preserves the answer |
| P7 | three strips side by side, either way round, answer `true` |
| P8 | fewer than three rectangles answer `false` |
| P9 | the arms agree |

All 21,000 checks pass: `1500 cases: checksum 606390293,
21000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 6000 random domino tilings of a
`30 x 30` grid from the LCG: cells are scanned in order and
each empty cell takes a domino in a random direction when
it fits, the other direction when it does not, or a unit
square when neither does, giving about 450 non-overlapping
rectangles per case. Most tilings block every pair of
cuts, so both axes are sorted and swept in full. Every
implementation prints
`6000 random cases: checksum 914755694`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation: the tiling scan is 900 cell steps per case
against two sorts of about 450 intervals, so the numbers
price the generator and the sort together.

BENCHTAB

Measured by hand under the build lock (load average about
1.7 at the start, rising to about 3.0 by the end with
sibling katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 runs: Kara 598 ms,
Rust 320 ms (349 ms with overflow checks on), C 686 ms,
and Python 5.9 s (median of 3). The Go mirror is written
but untested -- no Go toolchain on this machine.
