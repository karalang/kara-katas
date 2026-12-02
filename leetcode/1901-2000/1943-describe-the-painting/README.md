# 1943. Describe the Painting

There is a long and thin painting that can be represented by a number
line. The painting was painted with multiple overlapping segments where
each segment was painted with a unique color. You are given a 2D integer
array `segments`, where `segments[i] = [start_i, end_i, color_i]`
represents the half-closed segment `[start_i, end_i)` with `color_i` as
the color. The colors in the overlapping segments of the painting were
mixed when it was painted. When two or more colors mix, they form a new
color that can be represented as a set of mixed colors; for the sake of
simplicity, you should only output the sum of the elements in the set
rather than the full set. You want to describe the painting with the
minimum number of non-overlapping half-closed segments of these mixed
colors, given as `painting[j] = [left_j, right_j, mix_j]`, the
half-closed segment `[left_j, right_j)` with the mixed color sum
`mix_j`. Two pieces with the same sum but different sets of colors stay
apart. Return the 2D array `painting` describing the finished painting,
excluding any parts that are not painted, in any order.

```
segments = [[1,4,5],[4,7,7],[1,7,9]]
  ->  [[1,4,14],[4,7,16]]
segments = [[1,7,9],[6,8,15],[8,10,7]]
  ->  [[1,6,9],[6,7,24],[7,8,15],[8,10,7]]
segments = [[1,4,5],[1,4,7],[4,7,1],[4,7,11]]
  ->  [[1,4,12],[4,7,12]]
```

**Constraints:** `1 <= segments.length <= 2 * 10^4`, `segments[i].length
== 3`, `1 <= start_i < end_i <= 10^5`, `1 <= color_i <= 10^9`; each
`color_i` is distinct.

The arms are `fn split_painting(segments: Vec[Vec[i64]]) ->
Vec[Vec[i64]]`, and every arm gives its pieces from left to right.

## Approaches

| file | mechanism |
|---|---|
| `split_painting.kara` ★ | the change in the mixed color at each point in one array, and every start and end marked as a cut in another: a sweep over the points cuts at each mark, where the set of colors changes even when the sum does not, and keeps each piece that has paint on it. O(n + V) |
| `split_painting_sorted.kara` | the change at each point kept in a `SortedMap`, every key a start or an end and so a cut, even where its changes sum to 0. O(n log n) |
| `split_painting_merge.kara` | the starts and the ends sorted apart, as (point, color), and walked together like a merge. O(n log n) |
| `split_painting_cover.kara` | every start and end gathered, sorted and deduplicated, and each piece between neighbours given the sum of every segment that covers it. O(n^2) |
| `split_painting_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `BTreeMap<i32, i64>` of changes filled through `entry`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 6 lines: LeetCode's three examples, one to a
line (`[[1, 4, 14], [4, 7, 16]]`, `[[1, 6, 9], [6, 7, 24], [7, 8, 15],
[8, 10, 7]]`, `[[1, 4, 12], [4, 7, 12]]`); four edges, one segment of
the largest color, two with a bare gap between, the same sum on both
sides of a point where the colors change, and one segment inside another
(`[[1, 2, 1000000000]] [[1, 3, 2], [5, 6, 3]] [[1, 4, 12], [4, 7, 12]]
[[1, 4, 1], [4, 6, 3], [6, 10, 1]]`); the constraints' most, 2 · 10^4
segments within 10^5 with colors up to near 10^9, short ones and long
ones, each painting folded to a checksum (`the most: 32877 pieces,
checksum 579155187; 31225 pieces, checksum 115345606`); and 3000 random
cases of 1 to 5 segments starting at 1 to 10, 1 to 5 long, colors 1 to
20 (`3000 random cases: checksum 373378303`). `split_painting.py`
mirrors the ★ arm, and its output is byte-identical; Python's literal
reading, each unit of the line given the set of colors over it and
neighbouring units with the same set joined, agrees with it on every
case. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`; under `karac __mir-run`
the cover arm, quadratic in its pieces on the most's 10^5 segments,
outruns the interpreter's default step limit, and gives the same output
with the limit raised by `KARAC_MIR_MAX_STEPS`.

The Mend loop: the ★, sorted and cover arms and the harness check clean
as first written. The merge arm wrote `let (mut i, mut j) = (0, 0);`;
check refuses each `mut` inside the pattern with E0001, as Kāra puts
`mut` before the whole pattern, and `karac fix` writes `let mut (i, j) =
(0, 0);`, 3 fixes by its count. The Rust solution takes 21 fixes by
`karac fix`'s count, and its diff is: `use std::collections::BTreeMap;`
replaced by `struct Solution {}`; `Vec<..>` to `Vec[..]`, and
`BTreeMap<i32, i64>` and `BTreeMap::new()` to `SortedMap[i32, i64]` and
`SortedMap.new()`; `for s in &segments` to `for s in ref segments`;
`s[2] as i64` to `s[2]`, as an `i32` widens to `i64` without a cast;
`vec![]` to `Vec.new()`, `0i64` to `0` and `vec![prev as i64, k as i64,
sum]` to `[prev as i64, k as i64, sum]`; and `(&k, &v)` to `(k, v)`.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each unit of the line given the set of colors over it,
neighbouring units with the same set joined into one half-closed piece,
and the unpainted ones dropped. It runs 2000 random cases drawn as the
harness's random ones are. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the segments in reverse order give the same painting |
| P3 | every point moved on by 5 moves every piece by 5 |
| P4 | every color doubled doubles every sum, with the same cuts |
| P5 | the pieces are in order, apart and each painted, and hold all the paint laid down, each color times its length |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 234075262,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: an end not marked as a cut | P1 2000, P2 686, P5 1983, P6 8000 |
| M2 | ★: unpainted pieces kept | P1 2000, P3 2000, P5 2000, P6 8000 |
| M3 | sorted: a segment's color added again at its end | P1 1572, P5 1572, P6 1572 |
| M4 | sorted: each change added as its size, so an end adds paint | P1 1528, P5 1528, P6 1528 |
| M5 | merge: only the ends taken as cuts | P1 2000, P5 2000, P6 2000 |
| M6 | merge: an end taking off the color of the start in its place | P1 585, P5 582, P6 585 |
| M7 | cover: a segment ending at a piece's end not counted over it | P1 2000, P5 2000, P6 2000 |
| M8 | cover: the cuts not deduplicated, so empty pieces kept | P1 1182, P5 1182, P6 1182 |
| M9 | solution: every segment ending one point late | P1 2000, P5 2000, P6 2000 |
| M10 | solution: each piece starting one point after its cut | P1 2000, P5 2000, P6 2000 |

## Benchmarks

The bench builds ten paintings of 2 · 10^4 segments within 10^5, up to
5000 long, each color distinct, once, and makes 200 calls of the ★ arm,
each on the painting the checksum so far picks. Every implementation
makes the same sweep over two arrays, and holds each segment and each
piece as a fixed triple: `Array[i64, 3]` in Kāra, `[i64; 3]` in Rust,
`int64_t[3]` in C, `[3]int64` in Go, and a list of three in Python.
Every implementation prints `200 calls: checksum 497311421`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.19 s against Rust's 0.22 s (0.24 s with
overflow checks on), C's 0.19 s and Go's 0.63 s; Python takes 7.8 s.
