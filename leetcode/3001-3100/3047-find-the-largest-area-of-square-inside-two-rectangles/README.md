# 3047. Find the Largest Area of Square Inside Two Rectangles

There exist `n` rectangles in a 2D plane with edges parallel to the x
and y axis. You are given two 2D integer arrays `bottomLeft` and
`topRight` where `bottomLeft[i] = [a_i, b_i]` and `topRight[i] = [c_i,
d_i]` represent the **bottom-left** and **top-right** coordinates of
the `i`th rectangle, respectively.

You need to find the **maximum** area of a **square** that can fit
inside the intersecting region of at least two rectangles. Return `0`
if such a square does not exist.

```
bottomLeft = [[1, 1], [2, 2], [3, 1]], topRight = [[3, 3], [4, 4], [6, 6]]  ->  1
bottomLeft = [[1, 1], [2, 2], [1, 2]], topRight = [[3, 3], [4, 4], [3, 4]]  ->  1
bottomLeft = [[1, 1], [3, 3], [3, 1]], topRight = [[2, 2], [4, 4], [4, 2]]  ->  0
```

**Constraints:** `2 <= n <= 10^3`; `1 <= bottomLeft[i][0],
bottomLeft[i][1], topRight[i][0], topRight[i][1] <= 10^7`;
`bottomLeft[i][0] < topRight[i][0]`; `bottomLeft[i][1] <
topRight[i][1]`.

## Approaches

| file | mechanism |
|---|---|
| `square.kara` ★ | every pair overlapped, the overlap's width the least right edge less the greatest left edge and its height likewise, the square it holds as wide as the shorter; the widest side over all pairs, squared. O(n^2) |
| `square_iter.kara` | the pairs from `flat_map` over `i + 1..n`, each mapped to its square's side, the largest by `max`, floored at 0 and squared. O(n^2) |
| `square_sweep.kara` | the rectangles as tuples sorted by left edge; a later one can beat the best side only if it starts more than that side short of the first's right edge, and once one starts too far right every later one does, so the inner loop breaks there. O(n^2) at worst |
| `square_rect.kara` | a `Rect` struct whose `overlap` with another is an `Option[Rect]`, `None` when the two only touch or miss, and whose `square_side` is a method. O(n^2) |
| `square_solution.kara` | a Rust solution as LeetCode's Rust users write it: `for i in 0..n { for j in i + 1..n` over `Vec<Vec<i32>>` corners, the side widened with `as i64` before it is squared, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000
rectangles, LeetCode's most, with corners up to 10^7, and 1000 nested
squares; then a sum and a checksum over 5000 random sets of 2 to 30
rectangles with corners and sides up to 5, 50 or 10^6. `square.py`
mirrors the ★ arm and its output is byte-identical.

```
1 1 0
864889281 99800080020001
5000 random sets: area sum 464275160257, checksum 921377093
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every pair of rectangles, every square with
whole-number corners on the grid tried for lying inside both, and the
largest area found kept. It draws 2000 random sets of 2 to 6
rectangles with corners from 1 to 6 and sides of 1 to 4, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | x and y swapped: the same answer |
| P3 | every corner moved 7 right and 3 up: the same answer |
| P4 | every coordinate doubled: four times the answer |
| P5 | a square, no larger than the second largest of the rectangles' shorter sides squared |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 sets, area sum 3748: checksum 20664793,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same sets, by unit cells (the cells two
rectangles share, and the largest k by k block of them), gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the overlap's longer side taken | P1 1675, P5 907, P6 1675 |
| M2 | ★: each rectangle paired with itself too | P1 1904, P5 1247, P6 1904 |
| M3 | iter: a negative side not floored at 0 | P1 252, P5 107, P6 252 |
| M4 | iter: the width taken for the height | P1 1215, P2 1332, P5 544, P6 1215 |
| M5 | sweep: the inner loop stopped a step early | P1 421, P2 523, P4 421, P6 421 |
| M6 | sweep: the first bottom edge never compared | P1 362, P2 548, P5 40, P6 362 |
| M7 | rect: the overlap's left edge the further left | P1 923, P2 1022, P5 139, P6 923 |
| M8 | rect: the longer side taken | P1 1066, P5 500, P6 1066 |
| M9 | solution: squares of side 1 passed over | P1 894, P4 894, P6 894 |
| M10 | solution: the further right edge taken | P1 1043, P2 1095, P5 253, P6 1043 |

## Benchmarks

The bench draws 10 sets of 1000 rectangles, LeetCode's most, with
corners and sides up to 5000, all first, then answers each 3 times by
the ★ arm in all five languages, every answer folded into the checksum.
Every implementation prints `10 sets of 1000 rectangles, 3 rounds:
checksum 819492408`.

BENCHTAB

## Verification

All five arms print the same output as `square.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★, sweep and `Rect` arms checked clean as written: the sweep's
`let (a1, b1, c1, d1) = rects[i]` destructures a tuple out of a `Vec`
by copy, and the `Rect` arm builds its overlap with field shorthand,
`Rect { left, bottom, right, top }`. The iter arm's inner closure was
`move |j| (i, j)`, as Rust needs for `flat_map` to keep `i`; Kāra infers
captures, refused the `move` (E_MOVE_NOT_USED) and `karac fix` deleted
it.

LeetCode's Rust template took 26 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; the wrapper's closure `|v: &Vec<Vec<i64>>| ->
Vec<Vec<i32>> { .. }`, its return type written on the closure, became
a `let to32: Fn(ref Vec[Vec[i64]]) -> Vec[Vec[i32]] = |v: ref
Vec[Vec[i64]]| { .. }`; `|&x|` lost its `&`; the `&Vec<Vec<i64>>`
parameters became `ref Vec[Vec[i64]]`, and `Solution::` took `.`. The
`s as i64 * s as i64` and the `x as i32` passed as written.
