# 1473. Paint House III

There is a row of `m` houses in a small city, each house must be painted
with one of the `n` colors (labeled from `1` to `n`), some houses that
have been painted last summer should not be painted again.

A neighborhood is a maximal group of continuous houses that are painted
with the same color. For example, `houses = [1,2,2,3,3,2,1,1]` contains
5 neighborhoods `[{1}, {2,2}, {3,3}, {2}, {1,1}]`.

Given an array `houses`, an `m x n` matrix `cost` and an integer
`target` where `houses[i]` is the color of the house `i`, and `0` if the
house is not painted yet, and `cost[i][j]` is the cost of paint the
house `i` with the color `j + 1`, return the minimum cost of painting
all the remaining houses in such a way that there are exactly `target`
neighborhoods. If it is not possible, return `-1`.

```
houses = [0,0,0,0,0], cost = [[1,10],[10,1],[10,1],[1,10],[5,1]], m = 5, n = 2, target = 3   ->  9
houses = [0,2,1,2,0], cost = [[1,10],[10,1],[10,1],[1,10],[5,1]], m = 5, n = 2, target = 3   ->  11
houses = [3,1,2,3],   cost = [[1,1,1],[1,1,1],[1,1,1],[1,1,1]],   m = 4, n = 3, target = 3   ->  -1
```

**Constraints:** `m == houses.length == cost.length`, `n ==
cost[i].length`, `1 <= m <= 100`, `1 <= n <= 20`, `1 <= target <= m`,
`0 <= houses[i] <= n` and `1 <= cost[i][j] <= 10^4`.

The arms are `fn min_cost(houses: Vec[i32], cost: Vec[Vec[i32]], m: i32,
n: i32, target: i32) -> i32`.

## Approaches

| file | mechanism |
|---|---|
| `min_cost.kara` ★ | a table over the houses so far, for each count of neighborhoods and the color of the last house, the least cost, rolled forward one house at a time: each entry the cheaper of the same color as before in the same neighborhood, or any other color one neighborhood fewer. O(m * target * n^2) |
| `min_cost_memo.kara` | top-down: the least cost of the houses from `i` on, given the neighborhoods made so far and the color before, each state remembered in a `Map[(i64, i64, i64), i64]`. O(m * target * n^2) |
| `min_cost_best_two.kara` | the ★ arm's table, each new entry taken from the least and second least of the previous house's entries one neighborhood fewer, so the color that gave the least is passed over without a walk of the others. O(m * target * n) |
| `min_cost_table.kara` | the whole table kept, `Vec[Vec[Vec[i64]]]` made by nested `map`s, and each state pushing its cost forward to the next house's, where the ★ arm pulls. O(m * target * n^2) |
| `min_cost_solution.kara` | a Rust solution as LeetCode's Rust users write it (`const INF: i32 = i32::MAX / 2;` in the body, `vec![vec![vec![INF; t + 1]; n]; m]`, `(0..n).map(..).min().unwrap()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more, one house, every house painted already into exactly target
neighborhoods and into too many, and more neighborhoods than one color
can make; the constraints' most, 100 houses and 20 colors with a quarter
painted for 30 and 50 neighborhoods and none painted for 1 and 100
(`100 houses: 132181 66199 394923 42373`); and 2000 random streets of 1
to 12 houses and 1 to 5 colors, a house painted one time in 2 to 5,
each answer folded into a checksum (`2000 random streets: 516 with no
way, checksum 406119522`). `min_cost.py` mirrors the ★ arm, and its
output is byte-identical. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, best-two, memo and table arms check clean on kara 3616b9111c. The Rust solution takes one round of 18 fixes by `karac fix`'s count, and its diff is: `struct Solution;` to `struct Solution {}`; `Vec<i32>` and `Vec<Vec<i32>>` to `Vec[i32]` and `Vec[Vec[i32]]`; `(m as usize, n as usize, target as usize)` to `as i64`, as `usize` is kept for FFI signatures, and the `as usize` on each house's colour dropped, an `i32` widening to the `i64` it is compared with; `i32::MAX` to `i32.MAX`; `vec![vec![vec![INF; t + 1]; n]; m]` to `Vec.filled(m, Vec.filled(n, Vec.filled(t + 1, INF)))`; and `&&` to `and`. Its block constant, `const INF: i32 = i32::MAX / 2;` inside the method, was refused when the kata was first written, "the constant `INF` cannot use `i32`", as though `i32` were a local binding: B-2026-12-04-9 in the compiler's bug ledger, fixed at kara 2a673876b9. The differential's copy of the arm takes the same fixes. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every way to paint the houses not yet painted, each street's
neighborhoods counted and its cost summed, the least cost of those with
exactly `target` neighborhoods. LeetCode's examples, the edges, and 1993
random streets, half of 1 to 5 houses and 1 to 4 colors and half of 1 to
8 houses and 1 to 3 colors, a house painted one time in 1 to 5, costs
from 1 to top, top from 1 to 10^4. Each arm meets six properties on
each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | 7 more on every cost is 7 more for each house painted, or still no way |
| P3 | the colors named the other way round, `c` as `n + 1 - c` with each house's costs reversed, leave the answer |
| P4 | the street walked from its other end has the same answer |
| P5 | no way, or at least the cheapest color of each house to paint, summed |
| P6 | the ★ arm's answer |

All 60,000 checks pass on every arm: `2000 cases: checksum 728632497,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, trying every
coloring by `itertools.product`, gives the same checksum.

The fixed cases are a typed list of tuples, `[([0, 0, 0, 0, 0].to_vec(),
leet.clone(), 2, 3), ..].to_vec()` into a `Vec[(Vec[i32], Vec[Vec[i32]],
i32, i32)]`, which checks since B-2026-11-26-78, fixed at a648c7a471. Pushed one by
one, `cases.push(([0, 0, 0, 0, 0].to_vec(), ..))`, each is still refused
as a `(Vec[i64], ..)`: the push's slot does not reach a `.to_vec()`
inside its tuple (B-2026-11-26-6), so the list is written whole, as
check's advice to give the value its type where it is made allows.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: another color before stays in the same neighborhood | P1 928, P6 3712 |
| M2 | ★: the first house charged color 1's price, whatever its color | P1 461, P3 739, P4 578, P6 1844 |
| M3 | memo: every house starts a neighborhood | P1 1145, P6 1145 |
| M4 | memo: a house painted already costs 1 | P1 889, P6 889 |
| M5 | best two: the second least never takes the old least | P1 68, P3 104, P4 120, P6 68 |
| M6 | best two: the same color before starts a neighborhood | P1 750, P6 750 |
| M7 | table: a new neighborhood only after the same color | P1 1179, P6 1179 |
| M8 | table: the last neighborhood count never reached | P1 1018, P6 1018 |
| M9 | solution: the first house, painted already, costs 1 | P1 481, P4 374, P6 481 |
| M10 | solution: another color before stays in the same neighborhood | P1 928, P6 928 |

## Benchmarks

The bench makes one street of 100 houses and 20 colors once, one house
in 10 painted; then makes 400 passes, each punching one cost, chosen
from the checksum so far, and asking the ★ arm for 10 to 39
neighborhoods. The C mirror holds the table in one `malloc`ed block a
house, Kāra and Rust a `Vec` of `Vec`s made by `Vec.filled` and `vec!`,
and Go a slice of slices. Every implementation prints `400 passes over
100 houses and 20 colors: checksum 762679595`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.27 s against Rust's 0.45 s (0.47 s with overflow checks on), C's 0.14 s and Go's 0.58 s; Python takes 25.7 s.
