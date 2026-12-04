# 1840. Maximum Building Height

You want to build `n` new buildings in a city. The new buildings will be built in a line and are labeled from `1` to `n`. However, there are city restrictions on the heights of the new buildings: the height of each building must be a non-negative integer; the height of the first building must be `0`; the height difference between any two adjacent buildings cannot exceed `1`. Additionally, there are city restrictions on the maximum height of specific buildings. These restrictions are given as a 2D integer array `restrictions` where `restrictions[i] = [id_i, maxHeight_i]` indicates that building `id_i` must have a height less than or equal to `maxHeight_i`. It is guaranteed that each building will appear at most once in `restrictions`, and building `1` will not be in `restrictions`. Return the maximum possible height of the tallest building.

```
n = 5, restrictions = [[2,1],[4,1]]                  ->  2
n = 6, restrictions = []                             ->  5
n = 10, restrictions = [[5,3],[2,5],[7,4],[10,3]]    ->  5
```

**Constraints:** `2 <= n <= 10^9`, `0 <= restrictions.length <= min(n - 1, 10^5)`, `2 <= id_i <= n`, `id_i` is unique, `0 <= maxHeight_i <= 10^9`.

The arms are `fn max_building(n: i64, restrictions: Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `max_building.kara` ★ | the restrictions, with building 1's height of 0, sorted by building, and each limit tightened by the one before it and then by the one after it, a building `d` on from a limit being at most `d` taller. Between two limits the tallest building stands where the two climbs meet, and past the last the buildings climb on to `n`. O(m log m) |
| `max_building_heap.kara` | the limits tightened from the lowest up, as a shortest path along the street: a `PriorityQueue` pops the lowest limit not yet final, which caps the limits beside it at it plus the gap. A limit is final when it pops, as nothing lower is left to cap it. The peaks are found as the ★ arm finds them. O(m log m) |
| `max_building_search.kara` | the ★ arm's two passes, and each gap's tallest building found by a binary search on its height: a peak `p` between limits `a` and `b` a gap `g` apart stands when it is at least both and the climbs to it, `p - a` and `p - b`, fit in `g`. O(m log m + m log H) |
| `max_building_map.kara` | the restrictions in a `SortedMap` from building to limit, building 1's 0 among them, so its walk runs in order of building; the ★ arm's two passes over its keys and the peaks between them. O(m log m) |
| `max_building_solution.kara` | a Rust solution as LeetCode's Rust users write it (the restrictions widened to `(i64, i64)`, the ★ arm's passes, and each peak as `(h1 + h2 + x2 - x1) / 2`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples; six edges, two buildings, a 0 at building 2 and then a free climb, a limit too loose to matter, a 0 at the end, which caps the middle, a tight limit late that caps an early loose one, and 10^9 buildings (`1 8 4 4 4 999999999`); the constraints' most, 10^9 buildings and 10^5 restrictions given out of order, with limits up to 10^9 and with limits up to 10 (`the most: 6523757 102288`); and 3000 random cases of 2 to 20 buildings, a third of them restricted to 0 to 11, given from the last building back (`3000 random cases: checksum 892739138`). `max_building.py` mirrors the ★ arm, and its output is byte-identical. Every arm gives the same output under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm checks clean as first written. The harness passes LeetCode's empty restrictions as `rows([][..])`, an empty list literal ranged into the `Slice[(i64, i64)]` that `rows` takes, and check refused it, with E0516, "a type that failed to check is not lowered yet", when the kata was written, and on a later `main` with E_EMPTY_PREFIX_LITERAL_NEEDS_ANNOTATION, which says nothing gives the element type though the slot names it; neither gives a fix. The list literal `[]` names no element type of its own, and against a `Vec[T]` slot a bare `[]` takes the slot's; a range of it now takes the `Slice[T]` slot's the same way, B-2026-11-27-2, and the harness stands as first written. The Rust solution takes 21 fixes by `karac fix`'s count, and its diff is: `struct Solution {}` added above the `impl`; `Vec<Vec<i32>>` to `Vec[Vec[i32]]` and `Vec<(i64, i64)>` to `Vec[(i64, i64)]`; `let mut ans = 0i64` to `let mut ans = 0`, and `n as i64` to `n`, an `i32` widening to the `i64` height without a cast; `Solution::` to `Solution.` at the harness's 12 calls; and the harness's `as i64` on the result taken off. `v[0] as i64`, `r.sort()` on a list of tuples and `ans as i32` are Kāra as they stand. The solution takes a `Vec[Vec[i32]]`, so its harness builds its restrictions as `i32`. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: the heights each building can take on some sequence the rules allow, found forward from building 1's 0, each building within 1 of a height its left neighbour can take and within its limit, and back from building `n`, any height there, each within 1 of one its right neighbour can take; a height found both ways is on some sequence, and the tallest of them is the answer. It runs 2000 random cases of 2 to 20 buildings, a third of them restricted to 0 to 11, given from the last building back. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | from 0 to `n - 1`, the climb from building 1 |
| P3 | the restrictions in reverse order give the same answer |
| P4 | one more building, with no restriction, gives at least as tall a one, and at most one taller |
| P5 | every limit raised by 3 never gives less |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm: `2000 cases: checksum 837972699, 60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: building 1 given a limit of 1, not 0 | P1 771, P2 567, P6 3084 |
| M2 | ★: the pass from the right left out | P1 325, P6 1300 |
| M3 | heap: a limit's left neighbour never capped by it | P1 77, P6 77 |
| M4 | heap: the climb past the last restriction left out | P1 957, P6 957 |
| M5 | search: a peak that fits its gap exactly turned down | P1 277, P6 277 |
| M6 | search: no peak looked for above the higher limit | P1 437, P6 437 |
| M7 | map: each peak measured from the lower limit | P1 471, P5 12, P6 471 |
| M8 | map: each limit capped one higher than its neighbour allows | P1 1012, P2 393, P6 1012 |
| M9 | solution: building 1's 0 put at building 0 | P1 771, P2 567, P6 771 |
| M10 | solution: each peak rounded up | P1 385, P6 385 |

## Benchmarks

The bench builds one list of 10^5 restrictions on 10^9 buildings once, out of order, with limits up to 10^9, and makes 100 calls of the ★ arm on its first 50000 to 99999 restrictions, each run's length drawn from the checksum so far. Each call copies its run, a list of two-number lists, as the arm takes a `Vec`, and C copies each restriction as its own two-number array, as LeetCode's C signature takes them. It checks clean as first written. Every implementation prints `100 calls: checksum 964331823`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.48 s against Rust's 0.59 s (0.54 s with overflow checks on), C's 0.87 s and Go's 1.50 s; Python takes 11.6 s.
