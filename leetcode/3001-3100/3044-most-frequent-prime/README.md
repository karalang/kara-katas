# 3044. Most Frequent Prime

You are given a `m x n` **0-indexed** 2D matrix `mat`. From every
cell, you can create numbers in the following way:

- There could be **at most** `8` paths from the cells namely: east,
  south-east, south, south-west, west, north-west, north, and
  north-east.
- Select a path from them and append digits in this path to the number
  being formed by traveling in this direction.
- Note that numbers are generated at every step, for example, if the
  digits along the path are `1, 9, 1`, then there will be three numbers
  generated along the way: `1, 19, 191`.

Return *the most frequent **prime number greater** than* `10` *out of
**all** the numbers created by iterating over the cells.* If none of
the numbers is prime, return `-1`. If there are multiple prime numbers
with the highest frequency, then return *the **largest** among them.*

**Note:** It is invalid to change the direction during the move.

```
mat = [[1, 1], [9, 9], [1, 1]]           ->  19
mat = [[7]]                              ->  -1
mat = [[9, 7, 8], [4, 6, 5], [2, 8, 6]]  ->  97
```

**Constraints:** `m == mat.length`; `n == mat[i].length`; `1 <= m, n <=
6`; `1 <= mat[i][j] <= 9`.

## Approaches

| file | mechanism |
|---|---|
| `primes.kara` ★ | from every cell, in each of the eight directions, the number grown one digit a step until the edge, every value over 10 tested by trial division and counted in a `Map[i64, i64]`; the most counted wins, the larger on a tie. O(m n max(m, n) 8 sqrt(10^6)) |
| `primes_sorted.kara` | every number over 10 gathered in one `Vec` and sorted, so the copies of a value sit together; each run tested once, by 2, 3 and then 6k ± 1, the longest prime run kept, the later on a tie. O(N log N) for the N numbers grown |
| `primes_iter.kara` | each ray's cells from `(1..).map(..).take_while(..)`, the numbers grown by `scan`, the primes kept by `filter` and counted in a `SortedMap`, the winner by `max_by_key` on (count, prime) |
| `primes_ray.kara` | a ray walked by a recursive function that steps once, grows the number, counts it when prime and calls itself for the next cell; the counts in a `Vec` of (prime, count) pairs found by `position` |
| `primes_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `const DIRS: [(i32, i32); 8]`, a nested `fn is_prime`, `as usize` indexing and a `HashMap<i32, i32>`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a 6 by 6
grid of ones, LeetCode's largest, and a 6 by 6 grid of 1 to 9 in turn;
then a sum and a checksum over 2000 random grids of 1 to 6 by 1 to 6
digits, from 1 to 9 or from the odd ones only. `primes.py` mirrors the
★ arm and its output is byte-identical.

```
19 -1 97
11 89
2000 random grids: prime sum 9743104, checksum 864102643
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every cell, every one of the eight directions and
every length from 2 to the edge, the digits written out as text and
read back with `i64.parse`, the ones over 10 with no divisor from 2 to
their square root kept in a list, and the prime listed most often
taken, the larger on a tie. It draws 2000 random grids of 1 to 4 by 1
to 4 digits, from 1 to 9 or from the odd ones, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the grid transposed: the same answer |
| P3 | the grid mirrored left to right: the same answer |
| P4 | the grid turned half a turn: the same answer |
| P5 | the answer is -1 or a prime over 10 of at most max(m, n) digits |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, prime sum 553850: checksum
297372381, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same grids, with a
`Counter` and `max` on (count, prime), gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M9 replaces two that did not run: starting each
number at a bare `0` was refused at compile time, since the literal is
an `i64` and the grid's digits are `i32`, and stepping a ray's column by
its row step left the rays along a row standing still until the number
overflowed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a tie won by the smaller prime | P1 968, P6 968 |
| M2 | ★: no ray pointing up | P1 579, P2 832, P4 986, P6 579 |
| M3 | sorted: a tie won by the earlier, smaller run | P1 968, P6 968 |
| M4 | sorted: 6k + 1 never tried as a divisor | P1 369, P5 369, P6 369 |
| M5 | iter: a square root never tried as a divisor | P1 71, P5 71, P6 71 |
| M6 | iter: the last row never reached | P1 785, P2 1052, P4 863, P6 785 |
| M7 | ray: a prime seen again not counted | P1 939, P6 939 |
| M8 | ray: the last column never reached | P1 793, P2 1052, P3 881, P4 881, P6 793 |
| M9 | solution: two-digit primes passed over | P1 1324, P6 1324 |
| M10 | solution: only the first prime along each ray counted | P1 107, P6 107 |

## Benchmarks

The bench draws 4000 grids of 6 by 6 digits from 1 to 9, LeetCode's
largest, all first, then answers each 5 times by the ★ arm in all five
languages, every answer folded into the checksum. The C twin counts in
an open addressing table cleared for every grid. Every implementation
prints `4000 grids of 6 by 6, 5 rounds: checksum 91493983`.

BENCHTAB

## Verification

All five arms print the same output as `primes.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★ arm checked clean as written, a `Map` walk read through `*p` and
`*count`. The harness first built the grid of ones with `vec![1; 6]`,
which is deprecated (`Vec.filled(6, 1)`). The sorted arm's `let (mut
r, mut c) = ..` was refused (E0001) and `karac fix` wrote `let mut (r,
c) = ..`. The iter arm's Rust habits took seven fixes: the `*r` and
`*c` in `take_while`'s tuple pattern (E0209, the pattern binds
copies), the `**count` and `**p` in `max_by_key`, and the `scan` that
wrote its state through `*value`, rewritten to take the state by value
and return `Some((value, value))`. The ray arm's walk over a `Vec[(i64,
i64)]` read `*count` and `*p` as on the ★ arm's `Map`; on a `Vec` of
tuples the pattern binds copies, so all five `*`s were refused (E0209)
and fixed away, while `position(|(p, _)| *p == grown)` on the same
`Vec` passed as written.

LeetCode's Rust template took 36 `karac fix` edits in one run, the
wrapper included: the nested `fn is_prime` was hoisted to the top
level; `struct Solution {}` came for the `impl` and the `use
std::collections::HashMap` went, `HashMap<i32, i32>` becoming
`Map[i32, i32]`; `[(i32, i32); 8]` became `Array[(i32, i32), 8]` and
`Vec<..>` became `Vec[..]`; `&(dx, dy)`, `(&p, &c)` and `|&d|` lost
their `&`; `let (mut x, mut y)` became `let mut (x, y)`; `&&` and `||`
became `and` and `or`; the `&Vec<Vec<i64>>` parameter became `ref
Vec[Vec[i64]]`, and `Solution::` took `.`, the final `as i64` gone. The
`as i32` and `as usize` casts passed as written.
