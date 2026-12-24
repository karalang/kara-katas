# 2613. Beautiful Pairs

You are given two 0-indexed integer arrays `nums1` and
`nums2` of the same length. A pair of indices `(i, j)`
is called beautiful if
`|nums1[i] - nums1[j]| + |nums2[i] - nums2[j]|` is the
smallest amongst all possible index pairs where
`i < j`. Return the beautiful pair; if there are
multiple, return the lexicographically smallest.

Constraints: `2 <= nums1.length == nums2.length <=
10^5`, `0 <= nums1[i], nums2[i] <= nums1.length`.

```
nums1 = [1,2,3,2,4],   nums2 = [2,3,1,2,3]   ->  [0,3]
nums1 = [1,2,4,3,2,5], nums2 = [1,4,2,3,5,1] ->  [1,4]
```

Read index `i` as the point `(nums1[i], nums2[i])` and
the problem is the closest pair of points under
Manhattan distance, with the lexicographically smallest
index pair among those at the minimum distance. The
tie-break is the whole difficulty beyond the classic
problem: a search that prunes pairs at distance
`>= best` (the usual strict improvement test) can throw
away a tying pair with smaller indices that it has not
visited yet, and visit order in every fast mechanism
here is spatial, not index order. So every arm offers
pairs to a shared `consider` that compares the whole
key `(distance, i, j)`, and every pruning test in the
fast arms is `<=` against the current best distance,
never `<`: a pair that could tie is always examined.
Duplicated points are the degenerate case of that
rule -- distance 0 with possibly many tying pairs --
and both fast arms settle them first by scanning the
sorted order for equal-point groups (indices ascend
inside a group, so a group's first two are its smallest
pair, and the answer is the smallest of those), which
also keeps their candidate windows from degenerating
onto a pile of identical points.

Each arm is `beautiful_pair(nums1, nums2) -> Vec[i64]`
returning `[i, j]`.

## Approaches

| file | mechanism |
|---|---|
| `beautiful_pairs.kara` ★ | divide and conquer closest pair in rotated coordinates `u = x + y`, `v = x - y`, where Manhattan distance is `max(|du|, |dv|)` (the coordinates move together under one of `du`, `dv` and against each other under the other, so the larger is the sum). Points sorted by `u`, split in half; a cross pair matching or beating the best distance has both points within that distance of the dividing line in `u` and of each other in `v`, so the strip around the line needs each point checked only against the few following it in `v`. The recursion leaves each segment sorted by `v`, merged through an auxiliary array, so the strip is in `v` order without re-sorting. Duplicates settled by a scan first. O(n log n) |
| `beautiful_pairs_solution.kara` | the Solution template's arm: sort by `x` and sweep, keeping points that can still pair with the current one in a `SortedMap[(y, idx), Point]` window. A point more than the best distance behind in `x` leaves the window for good; of the rest, only those within the best distance in `y` can tie or beat it, read off with `range_inclusive`. Window points are pairwise at least the best distance apart, so the `y` range holds a constant number of them. Duplicates settled by a scan first. O(n log n) |
| `beautiful_pairs_brute.kara` | every pair `i < j` offered to `consider`; no sorting, no pruning, no duplicate shortcut. O(n^2) |
| `differential.kara` | the three arms against a literal oracle, seven more properties |

Probing notes: the idiomatic forms all work as
written -- `#[derive(Clone, Copy)]` on the `Point` and
`Best` structs, `sort_by` with a block closure chaining
`cmp` on `u` then `v` then `idx` (and `x` then `y`
then `idx` in the sweep), recursion over
`mut ref Vec[Point]` with an auxiliary `Vec` merged
through by index assignment (`Vec.filled(n, Point {
... })` for the auxiliary), a tuple-keyed
`SortedMap[(i64, i64), Point]` with
`range_inclusive((y - reach, -1), (y + reach, i64.MAX))`
collected through `.map(|(_, q)| q)`, `window[(y, idx)]
= p` insertion and `window.remove((y, idx))` eviction,
`Option[Best]` for the duplicate scan matched in the
caller, `Slice[i64]` parameters, and
`f"[{ans[0]},{ans[1]}]"` for the shown pairs. One
ownership friction, caught by the checker with the fix
named: matching on the duplicate scan's `Option[Best]`
moved `found` out on one path before it was returned;
deriving `Copy` on `Best` (all fields are `Copy`) is
the fix it suggested. No feature gap found; nothing
here needs a ledger row.

The harness folds outputs into a checksum by
`(check * 131 + value + 1) % 1000000007`. The three
arms print the same 4 lines: the two public examples
and nine fixed cases chosen for the tie-breaking --
duplicated points in two groups in both orders (the
smaller first index wins), a square whose four sides
tie, a tying pair with the smaller indices at the far
end of the sweep, a tie on the same first index, two
points, a collinear run with every neighbour tied, one
point repeated three times, and the closest pair at
the very end (`[0,3] [1,4] [0,2] [0,2] [0,1] [0,3]
[0,1] [0,1] [0,1] [0,1] [2,3]`); every sequence of 5
points over the 3x3 grid, dense with duplicates and
tied distances (`big sweep: 59049 cases, 191521 in
all, checksum 427309884`); 2000 random cases from the
LCG, 2..40 points with coordinates in `0..n` as the
constraints promise (`2000 random cases: 35942 in all,
checksum 151989826`); and 100 larger cases of 160
points (`100 larger cases: 14258 in all, checksum
606928308`). `beautiful_pairs.py` mirrors the ★ arm,
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle that scans pairs in `(i, j)` order
and replaces its answer only on a strictly smaller
distance, so the first pair to reach the minimum is
the lexicographically smallest -- a different tie
mechanism from the arms' whole-key comparison. 3000
cases from the LCG cycle through five regimes: a 4x4
grid (duplicates and ties everywhere), coordinates in
`0..n`, a collinear run, a doubled 6x6 lattice, and
`0..60` with up to 60 points.

| | property |
|---|---|
| P1 | every arm's answer equals the oracle's |
| P2 | the arms agree with each other |
| P3 | the answer is a valid pair `i < j` |
| P4 | no pair is closer than the answer |
| P5 | no tying pair is lexicographically smaller |
| P6 | a duplicated point forces a distance-0 answer on equal points |
| P7 | reversing both arrays keeps the minimum distance |
| P8 | translating every point by (+7, +3) keeps the exact answer |

All 30,000 checks pass: `3000 cases: checksum
739938804, 30000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 10 cases of 16384 points
each from the LCG: a 128x128 lattice with spacing 64,
each point jittered by 0..31 in both coordinates, then
shuffled so the indices are random. The jitter is
under half the spacing, so no two points coincide and
the minimum distance sits just above 32 with many
pairs tying there -- the lexicographic tie-break is
exercised, not just the distance. Answers fold into
the checksum over `(i, j, distance)` per case. Every
implementation prints `10 jittered-lattice cases:
checksum 944819629`; that sink was verified identical
across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation, so the numbers are as much about
building and shuffling the lattice from the LCG as
about the sort, the merges and the strip scans.
BENCHTAB

Measured by hand (load average about 0.8; mins in
parentheses), whole-process medians of 5 runs after
warmup, Python 3 runs: Kara 65.3 ms (61.8), Rust
81.1 ms (61.9), Rust with overflow checks on
118.7 ms (105.1), C 104.4 ms (102.9), Python
2229.9 ms -- Kara and Rust are level at the min on
this sort-and-merge workload, and C's `qsort` plus a
`malloc` per strip leave it behind both. The Go
mirror is written but untested -- no Go toolchain on
this machine.
