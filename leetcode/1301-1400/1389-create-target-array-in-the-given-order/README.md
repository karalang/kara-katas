# 1389. Create Target Array in the Given Order

Given two arrays of integers `nums` and `index`. Your task is to create
target array under the following rules:

Initially target array is empty. From left to right read `nums[i]` and
`index[i]`, insert at index `index[i]` the value `nums[i]` in target
array. Repeat the previous step until there are no elements to read in
`nums` and `index`.

Return the target array.

It is guaranteed that the insertion operations will be valid.

```
nums = [0,1,2,3,4], index = [0,1,2,2,1]  ->  [0,4,1,3,2]
nums = [1,2,3,4,0], index = [0,1,2,3,0]  ->  [0,1,2,3,4]
nums = [1],         index = [0]          ->  [1]
```

**Constraints:** `1 <= nums.length, index.length <= 100`, `nums.length
== index.length`, `0 <= nums[i] <= 100`, and `0 <= index[i] <= i`.

Each arm is `fn create_target_array(nums: Vec[i32], index: Vec[i32]) ->
Vec[i32]`.

## Approaches

| file | mechanism |
|---|---|
| `create_target_array.kara` ★ | each value put in at its index with `Vec.insert`, which moves the values after it up one. O(n^2) |
| `create_target_array_backward.kara` | the values placed from the last one back: a value put in later never moves once all after it are placed, so each lands in the index[i] + 1-th place still empty, counted from the front, in a `Vec[Option[i32]]`. O(n^2) |
| `create_target_array_fenwick.kara` | the same order, the index[i] + 1-th empty place found in a Fenwick tree of empty counts by walking down its powers of two. O(n log n) |
| `create_target_array_places.kara` | no array built until the end: each value's place kept as a number, a value put in at p moving every place at p or past it up one through `iter_mut`; then each value written at its place. O(n^2) |
| `create_target_array_solution.kara` | a Rust solution as LeetCode's Rust users write it (`Vec::with_capacity`, `zip` with `(&n, &i)`, and `insert(i as usize, n)`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 5 lines: LeetCode's three examples, one to a
line (`[0, 4, 1, 3, 2]`, `[0, 1, 2, 3, 4]`, `[1]`); the constraints'
most, 100 values each put first, so they come out reversed, each put
last, so they come out as they went in, and each put in the middle, each
target folded into one number (`100 values: first 76949172, last
287668228, middle 563447116`); and 2000 random orders of 1 to 100 values
from 0 to 100 (`2000 random orders: checksum 800735297`).
`create_target_array.py` mirrors the ★ arm, and its output is
byte-identical. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms check clean as first written. The Rust
solution takes one round of 11 fixes by `karac fix`'s count, from 7
errors: `struct Solution;` to `struct Solution {}`, each `Vec<i32>` to
`Vec[i32]`, `Vec::with_capacity` to `Vec.with_capacity`, the patterns
`(&n, &i)` to `(n, i)`, and `i as usize` to `i as i64`. Its output
matches on the first run. In the differential, `cases.push(([0, 1, 2, 3,
4], [0, 1, 2, 2, 1], 7))` into a `Vec[(Vec[i32], Vec[i32], i32)]` was
refused when this kata was written, the `7` beside the list literals keeping its
default type: the gap kata 1385 found, which main has since closed.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a target of n places, and for each value the values from
`index[i]` to the end moved one place on, the last first, before it is
written at `index[i]`. LeetCode's three examples and 2000 orders of 1 to
12 values, half from 0 to 98, leaving room inside the constraints for
P5, and half from 0 to 3, so that values repeat, each index at most the
count put in before it, with one more value for P3 and P4. Every case is
drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the same values, rearranged |
| P3 | one more value put in last, at the end: it follows the rest |
| P4 | one more value put in last, at 0: it comes before the rest |
| P5 | every value one larger: every place one larger |
| P6 | the ★ arm's answer |

All 60,090 checks pass on every arm: `2003 orders: checksum 982541830,
60090 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, inserting into a
list, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each index halved | P1 1672, P3 1940, P6 6688 |
| M2 | ★: each index counted from the end | P1 1781, P3 1975, P4 1975, P6 7124 |
| M3 | backward: the target read out back to front | P1 1781, P3 1975, P4 1975, P6 1781 |
| M4 | backward: the values taken in the other order | P1 1780, P3 1975, P4 1975, P6 1780 |
| M5 | Fenwick: a place filled never counted as filled | P1 1719, P2 1674, P4 1990, P5 1729, P6 1719 |
| M6 | Fenwick: the tree built as a running count | P1 1465, P2 1449, P3 1166, P4 1628, P5 1492, P6 1465 |
| M7 | places: a place equal to the index left where it is | P1 1673, P2 1673, P4 1744, P5 1729, P6 1673 |
| M8 | places: each value written at the place of its mirror in the order | P1 1780, P3 1975, P4 1975, P6 1780 |
| M9 | solution: the values zipped with the indices from the last | P1 1780, P3 1975, P4 1975, P6 1780 |
| M10 | solution: each value pushed onto the end, its index ignored | P1 1698, P4 1975, P6 1698 |

P1 and P6 kill all ten, P4 nine, P3 eight, and P2 and P5 three each. A
value put in at 0 last (P4) must come out first, so every edit that
moves it or moves the others behind it fails; only M1 passes, since half
of 0 is 0. A value put in at the end (P3) must follow the rest
unchanged, which every edit that reorders fails; M5, M7 and M10 each
still place the last value last, and leave the rest as they were. Only
the edits that write two values to one place and leave another empty
lose values (P2), and the empty place keeps its 0 when every value grows
by one (P5): M5, M6 and M7.

## Benchmarks

The bench draws 100 values and indices, the constraints' most, once.
Then 400000 rounds, each giving one value a new value and index and
folding two places of the target into the checksum, all drawn from the
checksum so far. Every implementation prints `400000 rounds over 100
values: checksum 953159720`. The work is 100 inserts into a growing
array, a round. Rust uses `Vec::insert`; C moves the tail with
`memmove`; Go uses `slices.Insert`; Python `list.insert`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.35 s against Rust's 0.35 s (0.35 s with overflow checks on), C's 0.31 s and Go's 0.84 s; Python takes 2.5 s.
