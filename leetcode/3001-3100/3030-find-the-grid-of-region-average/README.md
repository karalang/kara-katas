# 3030. Find the Grid of Region Average

You are given `m x n` grid `image` which represents a grayscale image,
where `image[i][j]` represents a pixel with intensity in the range
`[0..255]`. You are also given a **non-negative** integer `threshold`.

Two pixels are **adjacent** if they share an edge.

A **region** is a `3 x 3` subgrid where the **absolute difference** in
intensity between any two **adjacent** pixels is **less than or equal
to** `threshold`.

All pixels in a region belong to that region; note that a pixel can
belong to **multiple** regions.

You need to calculate an `m x n` grid `result`, where `result[i][j]` is
the **average** intensity of the regions to which `image[i][j]`
belongs, **rounded down** to the nearest integer. If `image[i][j]`
belongs to multiple regions, `result[i][j]` is the **average** of the
**rounded-down average** intensities of these regions, **rounded
down** to the nearest integer. If `image[i][j]` does **not** belong to
any region, `result[i][j]` is **equal to** `image[i][j]`.

Return the grid `result`.

```
image = [[5, 6, 7, 10], [8, 9, 10, 10], [11, 12, 13, 10]],      threshold = 3
    ->  [[9, 9, 9, 9], [9, 9, 9, 9], [9, 9, 9, 9]]
image = [[10, 20, 30], [15, 25, 35], [20, 30, 40], [25, 35, 45]], threshold = 12
    ->  [[25, 25, 25], [27, 27, 27], [27, 27, 27], [30, 30, 30]]
image = [[5, 6, 7], [8, 9, 10], [11, 12, 13]],                  threshold = 1
    ->  [[5, 6, 7], [8, 9, 10], [11, 12, 13]]
```

**Constraints:** `3 <= m, n <= 500`; `0 <= image[i][j] <= 255`; `0 <=
threshold <= 255`.

## Approaches

| file | mechanism |
|---|---|
| `region.kara` ★ | every 3 by 3 window tried, a region when each of its twelve neighbouring pairs differs by at most the threshold; a region's average, rounded down, is added to each of its nine cells' sums and counts, and a cell with any region takes its sum over its count. O(m n) |
| `region_prefix.kara` | tables instead of loops over each window: one grid marks each pair across that breaks the threshold, one each pair down, and two-dimensional prefix sums over them and over the image, built by one closure that takes the cell's rule as an `Fn(i64, i64) -> i64`, give a window's breaks and total in four lookups. O(m n) |
| `region_pull.kara` | each cell pulls rather than each region pushing: a cell looks at the up to nine windows that cover it and asks a closure returning `Option[i64]` for each one's average, `None` at the first pair that breaks. O(81 m n) |
| `region_list.kara` | the regions found first, as a `Map` from a window's corner to its average, the corners from a `flat_map` over the rows kept with `filter`; then each cell looks up the up to nine corners whose window covers it with `filter_map`. O(m n) |
| `region_solution.kara` | a Rust solution as LeetCode's Rust users write it: `Vec<Vec<i32>>` grids, `vec![vec![0; n]; m]` for the sums and counts, and a window that breaks the threshold left at once with `continue 'win` on the labelled loop over its corner, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 5 lines: LeetCode's three examples; the sum
of a 500 by 500 image's answer, LeetCode's largest, a slope that wraps
past 255 in stripes, with a checksum; then the cells' sum and a
checksum over 2000 random images of 3 to 12 by 3 to 12 with values
below 5, 21 or 256 and a threshold up to half the largest. `region.py`
mirrors the ★ arm and its output is byte-identical.

```
[[9, 9, 9, 9], [9, 9, 9, 9], [9, 9, 9, 9]]
[[25, 25, 25], [27, 27, 27], [27, 27, 27], [30, 30, 30]]
[[5, 6, 7], [8, 9, 10], [11, 12, 13]]
31875405 727635768
2000 random images: cells sum 5293542, checksum 709113348
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each cell, every 3 by 3 subgrid that holds it, a
region when every two of its nine pixels that share an edge differ by
at most the threshold, each pair found by asking all 81 pairs whether
they are one step apart; the cell's value is the average of those
regions' averages, rounded down, or its own pixel when there are none.
It draws 2000 random images of 3 to 6 by 3 to 6 with values below 3, 8
or 50 and a threshold up to half the largest, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the image turned on its diagonal: the answer turned the same way |
| P3 | the image mirrored left to right: the answer mirrored |
| P4 | every pixel plus 9: every value plus 9 |
| P5 | every value between the image's least and greatest pixel |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 images, cells sum 374177: checksum
52310300, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same images gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a pair across exactly the threshold apart breaking the region | P1 183, P2 67, P6 183 |
| M2 | ★: a region's total added, not its average | P1 226, P4 227, P5 223, P6 226 |
| M3 | prefix: the pairs across counted one column too far | P1 88, P2 127, P3 125, P6 88 |
| M4 | prefix: the tables summed without their corner taken off | P1 224, P3 130, P4 89, P5 62, P6 224 |
| M5 | pull: windows reaching back one row only | P1 220, P2 222, P6 220 |
| M6 | pull: the last pair across in each row not checked | P1 167, P2 306, P3 270, P6 167 |
| M7 | list: pairs down checked from the top row only | P1 173, P2 306, P6 173 |
| M8 | list: the corners looked up below and right of the cell | P1 227, P3 224, P6 227 |
| M9 | solution: a breaking pair across leaving only its row | P1 1662, P2 1869, P3 1556, P4 1663, P5 35, P6 1662 |
| M10 | solution: the sum of averages over 9, not over their count | P1 187, P4 227, P5 20, P6 187 |

## Benchmarks

The bench draws 10 images of 500 by 500, LeetCode's largest, each a
slope with noise below 8 that wraps at 256, all first, then answers
each 3 times with threshold 10 by the ★ arm in all five languages,
every value of every answer folded into the checksum. C holds a grid
as one flat array, row after row; the others hold a list of rows.
Every implementation prints `10 images of 500 by 500, 3 rounds:
checksum 142874959`.

BENCHTAB

## Verification

All five arms print the same output as `region.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`. The interpreter takes about 26 seconds on
`region_pull.kara` and 19 on `region_list.kara`, against 5 for the ★.

## Writing it

The ★ checked clean as written. The prefix arm took its cell rule as
Rust's `fn(i64, i64) -> i64`; the check refused the function-pointer
type (E0001) and `karac fix` made it `Fn(i64, i64) -> i64`, which the
closures passed to it fill. The pull arm declared its closure's return,
`|i: i64, j: i64| -> Option[i64] { .. }`; the check refused it (E0001)
and `karac fix` took the `-> Option[i64]` off, the type then inferred
from the `return None` and `Some(..)` inside. The list arm wrote Rust's
`map(move |j| (i, j))` and `sum::<i64>()` twice; the check refused the
`move` (`E_MOVE_NOT_USED`) and the turbofish (E0001), and `karac fix`
took off all three.

The list arm was first a `Vec` of regions that every cell filtered in
full, O(m n R); on the 500 by 500 image that is about 6 * 10^10
steps, so it became the `Map` keyed by corner that each cell asks nine
times.

LeetCode's Rust template took 29 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![vec![0; n]; m]` became `Vec.filled(m,
Vec.filled(n, 0i32))` and `let mut tot = 0` became `let mut tot: i32
= 0`, the type the template's `i32` grid needs; `&&` became `and`; the
`&Vec<Vec<i64>>` parameter became `ref Vec[Vec[i64]]`, the `|&x|`s lost
their `&` and `Solution::` took `.`. The labelled `'win: for` with
`continue 'win`, `image.clone()` and the wrapper's `as` casts
passed as written.
