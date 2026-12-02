# 1954. Minimum Garden Perimeter to Collect Enough Apples

In a garden represented as an infinite 2D grid, there is an apple tree
planted at every integer coordinate. The apple tree planted at an
integer coordinate `(i, j)` has `|i| + |j|` apples growing on it. You
will buy an axis-aligned square plot of land that is centered at `(0,
0)`. Given an integer `neededApples`, return the minimum perimeter of a
plot such that at least `neededApples` apples are inside or on the
perimeter of that plot. The value of `|x|` is defined as `x` if `x >=
0`, and `-x` if `x < 0`.

```
neededApples = 1           ->  8
neededApples = 13          ->  16
neededApples = 1000000000  ->  5040
```

**Constraints:** `1 <= neededApples <= 10^15`.

The arms are `fn minimum_perimeter(needed_apples: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `minimum_perimeter.kara` ★ | the square of half-side `n` holds `2 n (n + 1) (2 n + 1)` apples, ring `k` adding `12 k^2`, and the least `n` that holds enough found by binary search over `1..=10^5`, whose top holds more than 10^15; the perimeter is `8 n`. O(log n) |
| `minimum_perimeter_rings.kara` | the square grown ring by ring, ring `n` adding `12 n^2` apples, until it holds enough. O(n), at most 63000 rings |
| `minimum_perimeter_cbrt.kara` | the half-side estimated by a floating cube root of `needed / 4`, as the square holds a little over `4 n^3`, then stepped to the least that holds enough, the square's apples a closure. O(1) |
| `minimum_perimeter_find.kara` | the first half-side over the open range `1..` whose square holds enough, found by `find`. O(n) |
| `minimum_perimeter_solution.kara` | a Rust solution as LeetCode's Rust users write it (a binary search over `(1i64, 100000i64)`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`8 16
5040`); four edges, 12, the first square's apples, 60 and 61, the second
square's and one more, and 168, the third square's (`8 16 24 24`); the
constraints' most, 10^15, and every power of ten up to it folded to a
checksum (`the most: 503968, powers of ten checksum 207315699`); and
3000 random cases, half a random count of 1 to 15 random digits and half
the apples of a random square of half-side up to 32768, exactly or one
more (`3000 random cases: checksum 450601943`). `minimum_perimeter.py`
mirrors the ★ arm, and its output is byte-identical; Python's literal
reading, every tree on the plot counted, `|i| + |j|` apples each, square
by square up to half-side 700, agrees with it on every value from 1 to
20000 and on the 919 of the harness's random draws that small. Every arm
gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written, the cube-root arm's closure `apples` capturing nothing. The
Rust solution takes 7 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `let (mut l, mut r) = (1i64, 100000i64);` to
`let mut (l, r) = (1, 100000);`, as Kāra puts `mut` before the whole
pattern and an `i64` literal needs no suffix; and `Solution::` to
`Solution.`. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every tree on or inside the square counted, `|i| + |j|`
apples each, the square grown ring by ring with each ring's points
enumerated, until it holds enough. It runs 2000 random cases, half a
random count of 1 to 6 random digits and half the apples of a random
square of half-side up to 60, exactly or one more. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the answer is a square's perimeter, a positive multiple of 8 |
| P3 | one more apple never needs a smaller plot |
| P4 | the square found holds enough by the closed form, and the one inside it does not |
| P5 | exactly that square's apples need that square, and one more needs the next |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 484649597,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a square holding exactly enough taken as too small | P1 466, P4 466, P5 2000, P6 1864 |
| M2 | ★: the search started at half-side 2 | P1 185, P4 185, P6 740 |
| M3 | rings: each ring's apples counted as `12 n` | P1 1727, P4 1727, P5 1815, P6 1727 |
| M4 | rings: a square holding exactly enough grown again | P1 466, P4 466, P5 2000, P6 466 |
| M5 | cbrt: a square holding exactly enough stepped past | P1 466, P4 466, P5 2000, P6 466 |
| M6 | cbrt: the square's apples undercounted as `2 n (n + 1) (2 n - 1)` | P1 836, P4 836, P5 2000, P6 836 |
| M7 | find: the range started at 2 | P1 185, P4 185, P6 185 |
| M8 | find: a square holding exactly enough passed over | P1 466, P4 466, P5 2000, P6 466 |
| M9 | solution: the square's apples undercounted as `2 m m (2 m + 1)` | P1 780, P4 780, P5 2000, P6 780 |
| M10 | solution: the upper end set one below a square that holds enough | P1 645, P4 645, P5 1288, P6 645 |

## Benchmarks

The bench makes 10^6 calls of the ★ arm, each on the `neededApples` up
to 10^15 the checksum so far picks. Every implementation runs the same
binary search. Every implementation prints `1000000 calls: checksum
15845672`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.13 s against Rust's 0.14 s (0.14 s with
overflow checks on), C's 0.12 s and Go's 0.12 s; Python takes 3.9 s.
