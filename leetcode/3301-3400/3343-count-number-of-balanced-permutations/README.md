# 3343. Count Number of Balanced Permutations

A string of digits is balanced when the digits at even indices add up
to the digits at odd indices. Given a string `num`, return the number of
distinct permutations of it that are balanced, modulo `10^9 + 7`.

```
num = "123"    ->  2   ("132" and "231")
num = "112"    ->  1   ("121")
num = "12345"  ->  0
```

**Constraints:** `2 <= num.length <= 80`, `num` is digits only.

## Approaches

| file | mechanism |
|---|---|
| `balanced.kara` ★ | the digits counted, then a table over them from 0 to 9: `ways[e][s]` counts the ways to fill `e` even positions with digits summing to `s`; a digit's `c` copies split `k` to the even positions still free and `c - k` to the odd ones, weighed by two binomials from Pascal's triangle, so nothing is divided. O(10 n^2 S), S the digits' sum |
| `balanced_inverse.kara` | by factorials: a split of `k_d` copies of each digit to the even positions is met by `E! / prod k_d!` times `O! / prod (c_d - k_d)!` orders, the table summing `prod 1 / (k_d! (c_d - k_d)!)`, the inverses by Fermat's little theorem with a square-and-multiply loop. O(10 n^2 S) |
| `balanced_memo.kara` | top down: a recursion over the digits, the even positions still free and the sum they still need, memoized in a flat `Vec` inside a `struct` passed as `mut ref`, with a Pascal table built row by row. O(10 n^2 S) |
| `balanced_copies.kara` | copy by copy: every digit its own item in a 0/1 knapsack over (size, sum) filled in place from the top down, times `E! O!`, and the orders of equal digits, `prod c_d!`, divided out by inverses from a recursive power. O(n^2 S) |
| `balanced_solution.kara` | a Rust solution as LeetCode's Rust users write it: `[0usize; 10]` counts from `to_digit`, a `const MOD` inside the method, and the table `f[sum][odd]` updated in place, the odd counts from `saturating_sub` to `min` over `..=` walked with `.rev()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (two equal digits, an odd sum beside it, and four digits of which
two pairs balance), on one line; then 80 digits, the constraints' most
(all nines, 0 to 9 eight times over, and three random strings of all
ten digits, each 79 drawn and a last that makes the sum even); then
2000 random strings of 2 to 30 digits from the first 1 to 10, folded
into a sum and a checksum. `balanced.py` mirrors the ★ arm, and its
output is byte-identical.

```
[2, 1, 0, 1, 2, 4]
[1, 284226843, 874175916, 455467334, 265044514]
2000 random strings: sum 200750969773, checksum 237380214
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every distinct permutation of the digits, listed once
each by stepping the next permutation in order from the sorted digits,
and those whose digits at even indices add up to the digits at odd
indices counted. It draws 2000 random strings of 2 to 8 digits from the
first 1 to 6, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | 0 when the digits' sum is odd, and never more than the distinct permutations, `n! / prod c_d!` |
| P3 | the digits sorted: the same answer |
| P4 | of an even length, every digit `d` made `9 - d`: the same answer |
| P5 | every digit made the first: 1 when the length is even or that digit is 0, else 0 |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 strings, sum 44001: checksum 8684664, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same strings, the balanced ones counted over a `set` of
`itertools.permutations`, gives the same sum and checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M6 was first memo keys that collide, `(d *
evens + e)` in place of `(d * (evens + 1) + e)`: it survived, since it
makes equal only the key of a state at digit `d` with every even
position free and that of one at digit `d + 1` with none free, at the
same sum, and on these strings that never changed an answer; it was
replaced by a base case blind to the sum still needed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the odd positions' places not chosen | P1 496, P6 496 |
| M2 | ★: a table entry passed over when every odd position is filled | P1 1003, P4 460, P5 1495, P6 1003 |
| M3 | inverse: the odd copies weighed by all of the digit's copies | P1 960, P2 613, P5 1495, P6 960 |
| M4 | inverse: Fermat's exponent one short | P1 711, P2 457, P5 1207, P6 711 |
| M5 | memo: one odd position fewer free | P1 1003, P5 1495, P6 1003 |
| M6 | memo: the base case blind to the sum still needed | P1 643, P6 643 |
| M7 | copies: the sizes walked upward, so a copy is taken twice | P1 776, P2 410, P3 318, P5 1207, P6 776 |
| M8 | copies: equal digits never divided out | P1 962, P2 847, P5 1495, P6 962 |
| M9 | solution: Pascal's table one high | P1 571, P2 334, P4 52, P6 571 |
| M10 | solution: the odd counts walked upward, reading rows already updated | P1 310, P2 210, P4 141, P6 310 |

## Benchmarks

The bench runs the ★ arm on 320 strings of 80 digits, the constraints'
most, all drawn before any is answered: 79 random digits and a last one
that makes the sum even, in all five languages. Every implementation
prints `320 strings of 80 digits: sum 160683650762, checksum
796081423`. C keeps its tables in fixed static arrays sized for 80
digits; the others allocate them per string, as the ★ arm does.

BENCHTAB

## Verification

All five arms print the same output as `balanced.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★ and copies arms checked clean as written: `(b - b'0') as i64`
bound by `let`, `let (ne, no, ns) = (e + k, o + c - k, s + d * k);`,
`ways = next;` moving a table in, a recursive `power` ending in an `if`
expression, `for (taken, d) in digits.iter().enumerate()`, `(d..half +
1).rev()` and `min(taken + 1, evens)`. The other two each took one
machine fix, the same one: a cast to `i64` on a digit used straight as
an index, `count[ch.to_digit(10).unwrap() as i64]` in the inverse arm
and `count[(b - b'0') as i64]` in the memo arm, drew the
`lossless_cast` warning, and `karac fix` dropped the cast. A `struct`
built with field shorthand, `Counter { count, left_from, choose, half,
evens, memo: .. }`, and `count.iter().enumerate().map(|(d, c)| d * c)`
summed into an annotated `i64` passed. In the harness,
`char.from_digit(next_random(mut seed) % kinds, 10)` drew E0200, since
the digit is a `u32`, and `karac fix` added `as u32`; `num.bytes().map(..)`
drew E0236, and `karac fix` added `.iter()`. In the differential, `let
(mut lo, mut hi) = (i + 1, n - 1);` drew E0001, and `karac fix` made it
`let mut (lo, hi) = ..`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 15 fixes; a second run found nothing left. `struct Solution
{}` was added; `[0usize; 10]` lost its suffix and `as usize` became `as
i64`; `vec![vec![0i64; ..]; ..]` became `Vec.filled(..)` twice; `let
mut res = 0i64;` lost its suffix; `ps_sum.saturating_sub(n - max_odd)`,
which is no floor at 0 once the operands are `i64`, became
`ps_sum.saturating_sub(n - max_odd).max(0)`; and in the glue `&String`
became `ref String`, `Solution::` became `Solution.`, and `num.clone()`
and the closing `as i64` were dropped. The `const MOD` inside the
method, `for i in 0..=9`, `(..=..).rev()`, `cnt[i].min(odd_cnt)`, and
`f[target][max_odd] as i32` passed as written.
