# 2655. Find Maximal Uncovered Ranges

Given `n`, the length of a 0-indexed array, and
`ranges`, a list of inclusive sub-ranges `[l, r]` of
it (they may overlap, and may be given in any order),
return every maximal uncovered range within
`[0, n - 1]`, sorted by starting point: each uncovered
cell belongs to exactly one returned range, and no two
returned ranges are adjacent, so each one is as long
as it can be.

Constraints: `1 <= n <= 10^9`, `0 <= ranges[i][0] <=
ranges[i][1] <= n - 1`. (Premium problem; statement,
examples and constraints verified against public
mirrors.) Note `n` can be far larger than the number
of ranges, which is what separates the arms below.

```
n=10, [[3,5],[7,8]]  ->  [[0,2],[6,6],[9,9]]
n=3,  [[0,2]]        ->  []
n=7,  [[2,4],[0,3]]  ->  [[5,6]]
```

In the first example cells 3-5 and 7-8 are covered,
leaving a block at each end and the single cell 6
between the ranges. The second is covered end to end.
In the third the two ranges overlap into 0-4 even
though they arrive out of order, leaving only 5-6.
Adjacent ranges leave no gap at all: `[0,1]` and
`[2,3]` in a 5-cell line leave just `[[4,4]]`, since
cell 2 is covered and maximality is about uncovered
cells, not about the given ranges' boundaries.

Each arm is a `find_maximal_uncovered_ranges(n,
ranges)` function taking `i64` and `Slice[Vec[i64]]`
and returning `Vec[Vec[i64]]`.

## Approaches

| file | mechanism |
|---|---|
| `uncovered_ranges.kara` ★ | copy the ranges, `sort()` them (lexicographic `Vec` order: by left end, ties by right end), then sweep once keeping `last`, the rightmost covered cell so far; a range starting past `last + 1` first emits the maximal block `[last + 1, l - 1]`, overlapping and adjacent ranges merge implicitly as `last` only moves right, and a tail block is emitted if coverage ends before `n - 1`. O(m log m) for m ranges, independent of n |
| `uncovered_ranges_solution.kara` | the Solution arm: a difference array of length `n + 1` -- each range adds +1 at `l` and -1 at `r + 1` -- then one prefix scan emitting maximal runs where the running coverage is zero. No sorting, but memory proportional to n, so it is the wrong arm at `n = 10^9`. O(n + m) |
| `uncovered_ranges_brute.kara` | for every cell of `[0, n - 1]` in order, scan the whole range list asking whether any range covers it, and emit the maximal runs of cells nobody covers; nothing is sorted, marked or remembered between cells. O(n m) |
| `differential.kara` | the three arms against a cell-painting oracle, seven more properties |

Probing notes: the idiomatic forms all work as
written -- `Vec[Vec[i64]]` sorting lexicographically
with plain `sort()`, so no key closure is needed to
order ranges by left then right end; pushing a
two-element array literal `[last + 1, r[0] - 1]` into
a `Vec[Vec[i64]]`; structural equality of
`Vec[Vec[i64]]` answers against literals and each
other in the differential; an explicitly typed empty
`Vec[Vec[i64]]` for the no-ranges case; `Vec.filled(n
+ 1, 0)` / `Vec.filled(n, false)` for the difference
and painted arrays, with `diff[r[1] + 1] -= 1` through
an index expression; and `i64` `max`/`min` for the
sweep frontier and the harness clamp. One design point
rather than a gap: the star copies the ranges before
sorting because the parameter is a `Slice`, and the
copy is also what the other arms' shared harness
relies on -- the input order is never disturbed. No
feature gap found; nothing here needs a ledger row.

The harness folds each case's `n`, range count,
answer length and then every answer endpoint into a
checksum by `(check * 131 + got) % 1000000007`. One
LCG stream (`seed = (seed * 1103515245 + 12345) %
2147483648`, `next = seed / 65536`) from seed 2655
feeds both sweeps.

The three arms print the same 10 lines: LeetCode's
three examples above; five more -- one uncovered cell
with no ranges (`n=1 [] -> [[0, 0]]`), one covered
cell (`n=1 [[0, 0]] -> []`), adjacent ranges leaving
only the tail (`n=5 [[0, 1], [2, 3]] -> [[4, 4]]`),
gaps in the middle and at the end (`n=10 [[0, 2], [6,
8]] -> [[3, 5], [9, 9]]`), and unsorted ranges with a
gap on each side of a middle block (`n=6 [[5, 5], [0,
0], [2, 3]] -> [[1, 1], [4, 4]]`); 12 big cases with
`n = 2000` and 400 ranges each, left end drawn over
the whole line and length 0..199 clamped at `n - 1`
(`big sweep: 12 cases of n=2000, 400 ranges: total
39, checksum 167506935`); and 2000 random cases with
`n` in 1..12 and 0..6 ranges inside it, continuing
the same LCG stream (`2000 random cases: total 5336,
checksum 310520512`). Totals count uncovered cells.
`uncovered_ranges.py` mirrors the ★ arm and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle sharing no mechanism with any of
them: it paints a boolean array cell by cell, walking
every cell of every range, then reads the maximal
unpainted runs off it -- no sorting, no difference
array, no per-cell membership scan. Cases are every
subset of the ten intervals of a 4-cell line (1024
cases), then 1500 random cases with `n` in 1..10 and
0..6 ranges from the harness LCG at seed 2655.

| | property |
|---|---|
| P1 | every arm's answer equals the oracle's |
| P2 | the answer is sorted, in bounds, and maximal: consecutive blocks are separated by at least one covered cell, never merely adjacent |
| P3 | uncovered cells plus painted cells make `n`, and the answer is empty exactly when every cell is covered |
| P4 | no ranges leaves `[[0, n - 1]]`; one full range leaves nothing |
| P5 | adding one more range never uncovers a cell: the uncovered total can only shrink |
| P6 | reflecting the line (`[l, r]` to `[n - 1 - r, n - 1 - l]`) reflects and reverses the answer |
| P7 | the arms agree with each other |
| P8 | duplicating every range changes nothing |

All 30,288 checks pass: `2524 cases: checksum
318851094, 30288 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 24 random cases from the
LCG at seed 2655, each with `n = 1000000` and 100000
ranges whose left end is drawn over the whole line and
whose length is 0..999, clamped at `n - 1`; each case
folds `n`, the range count, the answer's length and
every answer endpoint into the checksum. The mirrors
keep the same sort-and-sweep and differ only in the
range representation each language reaches for:
`Vec[Vec[i64]]` in Kara, `[i64; 2]` pairs in Rust and
Go, a flat `int` array with `qsort` in C (which folds
blocks as the sweep emits them after a counting pass,
so no answer array is materialised), and lists in
Python. Every implementation prints `24 random cases:
checksum 417982791`; that sink was verified identical
across the Kara, Rust (both overflow settings), C and
Python mirrors. Generation is inside the timed region
for every implementation. BENCHTAB

Measured by hand under the build lock (load average
about 5.4 at the start, falling to about 2.5, so these
medians are noisy; mins in parentheses),
whole-process medians of 9 runs after one warmup,
Python 5 runs: Kara 1484.9 ms (895.6), Rust 404.6 ms
(240.0), Rust with overflow checks 397.7 ms (339.0),
C 1005.0 ms (928.9), Python 10453.7 ms (7898.4) --
Kara's list-of-lists ranges sort far slower than
Rust's flat pairs on this workload, and C's `qsort`
comparator costs it against Rust's inlined sort
despite the flatter representation. The Go mirror is
written but untested -- no Go toolchain on this
machine.
