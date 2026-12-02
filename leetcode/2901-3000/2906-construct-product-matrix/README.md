# 2906. Construct Product Matrix

Given a **0-indexed** 2D integer matrix `grid` of size `n * m`, we
define a **0-indexed** 2D matrix `p` of size `n * m` as the **product**
matrix of `grid` if the following condition is met:

- Each element `p[i][j]` is calculated as the product of all elements
  in `grid` except for the element `grid[i][j]`. This product is then
  taken modulo `12345`.

Return *the product matrix of* `grid`.

```
grid = [[1, 2], [3, 4]]    ->  [[24, 12], [8, 6]]
grid = [[12345], [2], [1]] ->  [[2], [0], [0]]
```

**Constraints:** `1 <= n == grid.length <= 10^5`; `1 <= m ==
grid[i].length <= 10^5`; `2 <= n * m <= 10^5`; `1 <= grid[i][j] <=
10^9`.

12345 = 3 · 5 · 823 is not prime, so a cell's number cannot simply be
divided back out of the whole product.

## Approaches

| file | mechanism |
|---|---|
| `product.kara` ★ | the grid read as one row: each cell's answer is the product of everything before it times everything after it. The products after each cell are written into the answer walking from the end, then a running product from the start is multiplied in. O(nm), no table besides the answer |
| `product_flat.kara` | the grid flattened into one `Vec` of residues, a prefix table built with `scan` and a suffix table with a loop from the back, each cell the product of the two around it, `chunks` cutting the result back into rows. O(nm) |
| `product_halves.kara` | divide and conquer: a range of cells is handed the product of everything outside it, splits in half, and hands each half that product times the other half's. O(nm log nm) |
| `product_factors.kara` | division after all, by the Chinese remainder theorem: modulo each of 3, 5 and 823 a number is p^e · u with u invertible, so a cell's share is 0 when p divides the rest, else the whole unit part times u⁻¹ by Fermat; the three residues are joined modulo 12345. O(nm log p) |
| `product_solution.kara` | a Rust solution as LeetCode's Rust users write it: an `i32` grid, `i64` running products over `0..n * m` with `/` and `%` for the row and column, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples, then a
count of the zero cells and a checksum of every answer over 2005 random
grids: 2000 of 2 to 300 cells and 5 of 10^5, LeetCode's most, shaped
from one row to one column, half with numbers up to 30 so that 3, 5 and
823 divide many of them, half up to 10^9. `product.py` mirrors the ★
arm and its output is byte-identical.

```
[[24,12],[8,6]]
[[2],[0],[0]]
2005 random grids: 134778 cells zero, checksum 692123326
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every cell, the product of every other cell taken
modulo 12345 one factor at a time. It draws 1000 random grids of 2 to
60 cells in random shapes, half with numbers up to 30 and half up to
10^9, all before any arm answers.

| | property |
|---|---|
| P1 | every cell equals the literal reading |
| P2 | the grid transposed: the answer is the answer transposed |
| P3 | the grid laid out as one row: the answer is the answer laid out |
| P4 | 12345 added to every number: the same answer |
| P5 | every cell's answer times its own number is the same residue, the product of the whole grid |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 grids, 658 cells zero: checksum
953642477, 30000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python product over the same grids gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the products after each cell never written | P1 998, P2 93, P5 998, P6 998 |
| M2 | ★: the running product takes the cell before it is used | P1 1000, P5 984, P6 1000 |
| M3 | flat: the suffix taken from the cell itself | P1 1000, P5 984, P6 1000 |
| M4 | flat: the prefix scan seeded with 2 | P1 999, P5 984, P6 999 |
| M5 | halves: the left half handed its own product | P1 1000, P2 93, P5 993, P6 1000 |
| M6 | halves: a single cell keeps its own number | P1 1000, P5 984, P6 1000 |
| M7 | factors: a share zero when the powers merely match | P1 1000, P5 984, P6 1000 |
| M8 | factors: the residue lifted without the inverse | P1 1000, P5 984, P6 1000 |
| M9 | solution: the suffix pass walks forward | P1 1000, P2 93, P5 1000, P6 1000 |
| M10 | solution: the last product left unreduced | P1 968, P2 90, P6 968 |

## Benchmarks

The bench draws 60 grids of 10^5 cells, shaped from one row to one
column. Random numbers up to 10^9 would hold 3, 5 and 823 many times
over and make every answer 0 (a first draw did exactly that), so the
numbers are 1 more than a multiple of 15 and not multiples of 823, and
every other grid has its first number times 3. All are drawn first,
then each is answered 5 times by the ★ arm in all five languages, every
cell folded into the checksum. Every implementation prints `60 grids of
100000, 5 rounds: 0 cells zero, checksum 947786886`.

BENCHTAB

## Verification

All five arms print the same output as `product.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The flat arm cut its answer back into rows with
`cells.chunks(m).map(..)`, as Rust does. The check refused it (E0236):
`chunks` gives a `Vec`, not an iterator, and an adaptor on a `Vec`
needs an explicit `.into_iter()`. It said so, and its fix inserted one. The
factors arm declared its primes as `const PRIMES: [i64; 3]`; the check
named Rust's array type and its fix wrote `Array[i64, 3]`. The other
arms checked clean as written.

LeetCode's Rust template took 24 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![vec![0i32; m]; n]` became `Vec.filled(n,
Vec.filled(m, 0i32))`; the `as i64` widenings of an `i32` before it
meets an `i64` were dropped as lossless; `Solution::` took `.`, and the
`|&x|`s lost their `&`.
