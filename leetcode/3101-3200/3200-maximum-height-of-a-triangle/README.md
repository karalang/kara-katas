# 3200. Maximum Height of a Triangle

You are given two integers `red` and `blue` representing the count of
red and blue colored balls. You have to arrange these balls to form a
triangle such that the 1st row will have 1 ball, the 2nd row will have
2 balls, the 3rd row will have 3 balls, and so on. All the balls in a
particular row should be the **same** color, and adjacent rows should
have **different** colors. Return the **maximum** height of the
triangle that can be achieved.

```
red = 2,  blue = 4  ->  3
red = 2,  blue = 1  ->  2
red = 1,  blue = 1  ->  1
red = 10, blue = 1  ->  2
```

**Constraints:** `1 <= red, blue <= 100`.

## Approaches

Adjacent rows differ, so the colours alternate and the top row's colour
decides every row: one colour takes the odd rows and the other the
even ones. The arms differ in how they find the tallest height for
each choice.

| file | mechanism |
|---|---|
| `height.kara` ★ | the triangle built row by row from a two-slot `have` array, row `i` taking `i` balls of the colour on turn until it runs short; red on top and blue on top, the taller kept. O(sqrt(red + blue)) |
| `height_formula.kara` | `k` odd rows take `k * k` balls and `k` even rows `k * (k + 1)`, so the height is the least of twice the odd colour's integer square root and twice the even colour's pronic root plus one; the root from `f64` `sqrt`, corrected by a step. O(1) beyond the roots |
| `height_search.kara` | heights that fit form a prefix, so the tallest is found by binary search over 1 to 20, a height fitting when either colour holds its `ceil(h / 2)` squared odd-row balls and the other its even rows. O(log 20) |
| `height_recursive.kara` | the rows grown by recursion, the colour on turn and the other passed down swapped at each row, so the call depth is the height. O(sqrt(red + blue)) |
| `height_solution.kara` | a Rust solution as LeetCode's Rust users write it: `for k in 0..2` over the top colour, a `[red, blue]` array indexed by `j`, and `j ^= 1` each row; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's four examples and two
more (100 and 100, the constraints' largest, and 1 against 100); every
pair of 1 to 100 balls, the constraints' whole range, with the heights
summed and how many pairs reach each height; then 3000 random pairs of
1 to 100, folded into a checksum. `height.py` mirrors the ★ arm, and
its output is byte-identical.

```
[3, 2, 1, 2, 19, 2]
10000 pairs: height sum 103720, by height [0, 1, 202, 392, 389, 561, 550, 696, 673, 785, 746, 816, 757, 777, 694, 656, 545, 441, 298, 21]
3000 random pairs: checksum 882372354
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every height whose rows fit in the balls at all,
every colouring of the rows, red or blue, is tried, and the height
counts when no two adjacent rows share a colour and neither colour's
rows take more balls than there are; the tallest that counts is the
answer. It draws 2000 random pairs of 1 to 20 balls each, all before
any arm answers.

| | property |
|---|---|
| P1 | the height is the literal reading's |
| P2 | red and blue swapped: the same height |
| P3 | one more red ball: a height no smaller |
| P4 | red and blue each raised by the height plus one: a height at least one more |
| P5 | at least 1, and the triangle's `h * (h + 1) / 2` balls within red plus blue |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, height sum 9358: checksum
833245326, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same pairs, every colouring tried
with `product`, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a row needing every ball left of its colour not built | P1 926, P5 4, P6 926 |
| M2 | ★: red always on top | P1 843, P2 1693, P6 843 |
| M3 | formula: the even rows allowed one row more | P1 1056, P5 552, P6 1056 |
| M4 | formula: the even rows' root taken as a plain square root | P1 705, P5 204, P6 705 |
| M5 | search: red always on the odd rows | P1 843, P2 1693, P6 843 |
| M6 | search: the odd rows counted one short | P1 944, P5 437, P6 944 |
| M7 | recursive: a row needing every ball left refused | P1 926, P5 4, P6 926 |
| M8 | recursive: the colours never swapped | P1 1556, P6 1556 |
| M9 | solution: one colour for every row | P1 1556, P6 1556 |
| M10 | solution: only red tried on top | P1 843, P2 1693, P6 843 |

## Benchmarks

The bench runs the ★ arm on every pair of 1 to 650 balls, six and a
half times the constraints' 100 a side so the rows run longer, each
answered 2 rounds over, in all five languages. Every implementation
prints `every pair of 1 to 650 balls, 2 rounds: height sum 22630630,
checksum 939509674`.

BENCHTAB

## Verification

All five arms print the same output as `height.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: the two-slot array
`[first, second]` indexed by `(row - 1) % 2` and written through
`-=`, the `(n as f64).sqrt() as i64` root, `let mut (low, high)`, and
the plain recursion.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 4 fixes; a second run found nothing left. `struct Solution {}`
was added, `Solution::` became `Solution.` and the `as i64` on the
result was dropped. Then the check refused returning `ans` (E0200): `let
mut ans = 0` keeps the literal's default `i64`, since a method such as
`ans.max(i)` does not fix a literal's type (design.md §8 Literals), and
the function returns `i32`; `karac fix` declared it `let mut ans: i32 =
0`. The `[red, blue]` array indexed by `j`, `j ^= 1` and the `as i32`
casts in the glue passed as written.
