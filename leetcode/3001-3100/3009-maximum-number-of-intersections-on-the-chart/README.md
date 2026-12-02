# 3009. Maximum Number of Intersections on the Chart

There is a line chart consisting of `n` points connected by line
segments. You are given a **1-indexed** integer array `y`. The `k`th
point has coordinates `(k, y[k])`. There are no horizontal lines; that
is, no two consecutive points have the same y-coordinate.

We can draw an infinitely long horizontal line. Return *the **maximum**
number of points of intersection of the line with the chart*.

```
y = [1, 2, 1, 2, 1, 3, 2]  ->  5
y = [2, 1, 3, 4, 5]        ->  2
```

**Constraints:** `2 <= y.length <= 10^5`; `1 <= y[i] <= 10^9`; `y[i] !=
y[i + 1]` for `i` in range `[1, n - 1]`.

## Approaches

| file | mechanism |
|---|---|
| `chart.kara` ★ | heights doubled, so a line between two neighbouring heights has a whole height too. Each segment covers its heights from its start up to, not including, its end, the last segment its end as well, so a point shared by two segments counts once. Each coverage is a +1 where it opens and a -1 where it closes; the events sorted, closings first at each height, and the running count's largest value is the answer. O(n log n) |
| `chart_sorted_map.kara` | the same doubled heights and half-open coverage, each opening and closing added into a `SortedMap` from height to net change; walked in height order, the running sum of the changes is the count at each height. O(n log n) |
| `chart_compressed.kara` | the coverage's ends picked by a `match` on (rising, last), every end sorted and deduplicated, each coverage a +1 and a -1 in a difference array over those ranks found by `binary_search`, and the prefix sums the count at each rank. O(n log n) |
| `chart_two_lists.kara` | the openings and the closings as two sorted lists; at each opening height h, the segments covering h are the openings at or below h less the closings at or below h, both counted by a pointer that only moves forward. O(n log n) |
| `chart_solution.kara` | a Rust solution as LeetCode's Rust users write it: doubled heights, each segment's end pulled one half-step back toward its start except on the last, the closed span's ends counted into a `BTreeMap<i64, i32>`, and the running sum's peak, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
points, LeetCode's most, zigzagging between 1 and 2, climbing 1 to
10^5, and climbing to 5 * 10^4 then falling back; then the counts' sum
and a checksum over 2000 random charts of 2 to 100 points with heights
up to 3, 10 or 10^9, neighbours never equal. `chart.py` mirrors the ★
arm and its output is byte-identical.

```
5 2
99999 1 2
2000 random charts: 60970 points, checksum 648257156
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every horizontal line at a whole or half height from
the lowest point to the highest, its meetings with the chart counted as
the points on it plus the segments crossing it strictly between their
ends, and the most. It draws 2000 random charts of 2 to 10 points with
heights up to 2, 3, 5 or 100, neighbours never equal, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the chart read right to left: the same count |
| P3 | the chart turned upside down, each height h made 101 - h: the same count |
| P4 | every height h made 3h + 1: the same count |
| P5 | 1 <= the count <= the points less one, since each meeting has a segment of its own |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 charts, 8219 points: checksum 202691058,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same charts gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last segment dropping its end | P1 39, P6 39 |
| M2 | ★: the events at one height left in drawing order | P1 415, P2 585, P3 584, P6 415 |
| M3 | sorted_map: a falling segment keeping its end, not its start | P1 165, P2 277, P3 333, P6 165 |
| M4 | sorted_map: each coverage closed a half-step late | P1 755, P2 160, P6 755 |
| M5 | compressed: a falling last segment dropping its end | P1 16, P2 32, P3 39, P6 16 |
| M6 | compressed: the lowest rank's change left out | P1 2000, P3 790, P5 306, P6 2000 |
| M7 | two_lists: a coverage closing at h still counted | P1 755, P2 160, P6 755 |
| M8 | two_lists: a falling last segment dropping its end | P1 16, P2 32, P3 39, P6 16 |
| M9 | solution: each end pulled away from its start | P1 822, P2 24, P4 16, P6 822 |
| M10 | solution: each closed span closed one half-step early | P1 871, P2 163, P4 834, P6 871 |

## Benchmarks

The bench draws 20 charts of 10^5 points, LeetCode's most, with heights
up to 10, 1000 or 10^9, neighbours never equal, all first, then answers
each 3 times by the ★ arm in all five languages, every count folded
into the checksum. The C twin sorts with `qsort` and Go with
`sort.Slice`, both by height, then change. Every implementation prints
`20 charts of 100000 points, 3 rounds: checksum 680541762`.

BENCHTAB

## Verification

All five arms print the same output as `chart.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: a `Vec[(i64, i64)]`
of events sorted by `sort()` and walked as `for (_, step) in
events.iter()`, `*change.entry(from).or_insert(0) -= 1` on a
`SortedMap[i64, i64]` walked in key order, a `match (up, last)` over
four tuple patterns producing a pair, `heights.dedup()` and
`binary_search(from).unwrap()`, and a pair chosen by an `if .. else if
.. else` of tuples.

LeetCode's Rust template took 19 `karac fix` edits in one run, the
wrapper included: `use std::collections::BTreeMap` went and
`BTreeMap<i64, i32>` with `BTreeMap::new()` became `SortedMap[i64,
i32]` with `SortedMap.new()`; `struct Solution {}` came for the
`impl`; `Vec<..>` became `Vec[..]`; `let mut ans = 0` and `let mut cur
= 0`, summed from the map's `i32` values and returned as the `i32`,
took `: i32`; the `&Vec<i64>` parameter became `ref Vec[i64]`, the
`|&x|` lost its `&`, `Solution::` took `.`, and the final `as i64`
went. `2 * y[i - 1] as i64`, the `if .. { 0 } else if .. { -1 } else {
1 }` added to it, and `let (lo, hi) = (start.min(end),
start.max(end))` passed as written.
