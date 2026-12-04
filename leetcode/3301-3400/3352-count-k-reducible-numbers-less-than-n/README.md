# 3352. Count K-Reducible Numbers Less Than N

You are given a binary string `s`, the binary form of a number `n`, and
an integer `k`. A positive integer `x` is k-reducible if replacing `x`
with the count of 1 bits in its binary form, at most `k` times, brings
it to 1. Return how many positive integers below `n` are k-reducible,
modulo `10^9 + 7`.

```
s = "111",  k = 1  ->  3   (1, 2 and 4)
s = "1000", k = 2  ->  6   (1 to 6)
s = "1",    k = 3  ->  0
```

**Constraints:** `1 <= s.length <= 800`, `s` has no leading zeros, `s`
is `0`s and `1`s, `1 <= k <= 5`.

## Approaches

| file | mechanism |
|---|---|
| `reducible.kara` ★ | the operations each count of 1 bits needs to reach 1, a table of binomials by Pascal's rule, and a walk along the bits of `s`: at each 1, a 0 put there instead leaves the bits after it free, and `C(rest, c - ones)` numbers below `n` have `c` ones that way; a count is good when it reaches 1 in fewer than `k` operations. O(n^2) |
| `reducible_table.kara` | digit by digit from the left, a table of how many numbers already below `n`'s prefix have each count of 1 bits: each next digit keeps them below, and where `n` has a 1, its own prefix with a 0 there joins them; the good counts by applying the operation until 1. O(n^2) |
| `reducible_memo.kara` | a recursion over (digit, 1 bits still needed, held to `n`'s digits or not), the answers kept in a `struct` with the digits, passed down as `mut ref`, and shared by every count; a recursive `reduces(c, k)`. O(n^2) |
| `reducible_factorial.kara` | the ★ arm's walk with each binomial from factorials and their inverses, the inverses by Fermat's little theorem with a power by squaring, through a closure; the bits read with `s.chars().enumerate()`. O(n log MOD) |
| `reducible_solution.kara` | a Rust solution as LeetCode's Rust users write it: a nested `fn dfs` over (digit, ones left, tight) with a `Vec<Vec<i64>>` memo for the untight states, the digits tried by `for d in 0..=up` on `u8`s, and the operations per count from `(i as u32).count_ones() as usize`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (2 with `k` 1, 5 with `k` 1, and 127 with `k` 2), on one line;
then strings of 800 digits, the constraints' most (all 1s with `k` from
1 to 5, a 1 and 799 zeros with `k` from 1 to 3, and four at random with
`k` from 1 to 4), on one line; then 2000 random strings of 1 to 60
digits with `k` from 1 to 5, folded into a sum and a checksum.
`reducible.py` mirrors the ★ arm, and its output is byte-identical.

```
[3, 6, 0, 1, 3, 63]
[800, 110457690, 839804262, 901514731, 900664882, 799, 280102054, 285929540, 800, 719873481, 35868560, 516008852]
2000 random strings: sum 431737046712, checksum 410071224
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every `x` from 1 to `n - 1`, its 1 bits counted again
and again, at most `k` times, and `x` counted when it comes to 1. It
draws 2000 random strings of 1 to 12 digits with `k` from 1 to 5, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to `n - 1`, and `n - 1` itself with `k` at 5 |
| P3 | `k` one higher: no fewer |
| P4 | `n + 1`: one more when `n` itself reduces, else the same |
| P5 | `n` replaced by the power of two with as many digits, a 1 and then `m` zeros: the sum of `C(m, c)` over the counts `c` that reach 1 in fewer than `k` operations |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 strings, sum 641698: checksum 497510815, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same strings, the same repeated counts, gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M9 was first "a tight state's count kept for
the untight" (the solution's `if not tight { memo[i][left] = res; }`
made `if true`). It survived: no property failed on the 2000 strings,
and a Python copy of the solution gave the same answer with and without
the change on 5000 random strings of 1 to 30 digits with k from 1 to 5.
It was replaced by "a digit no longer held to n's still kept to 0".

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a count let reach 1 in k operations, one too many with the first | P1 814, P4 349, P5 814, P6 814 |
| M2 | ★: the powers of two, one 1 bit, never counted | P1 1827, P2 1827, P4 330, P5 1827, P6 1827 |
| M3 | table: a 0 put where n has a 1 counted as a 1 | P1 1939, P2 2000, P4 384, P5 1888, P6 1939 |
| M4 | table: a count of 2 taken as already at 1 | P1 814, P4 278, P5 814, P6 814 |
| M5 | memo: a 0 put where n has a 1 still held to n | P1 1827, P2 1827, P4 1453, P5 1827, P6 1827 |
| M6 | memo: n itself counted | P1 1453, P2 2000, P4 268, P5 2000, P6 1453 |
| M7 | factorial: the inverse taken as x^(MOD - 1), which is 1 | P1 1633, P2 1664, P4 441, P5 1633, P6 1633 |
| M8 | factorial: 0 counted as reducible | P1 2000, P2 2000, P5 2000, P6 2000 |
| M9 | solution: a digit no longer held to n's still kept to 0 | P1 1827, P2 1827, P4 868, P5 1827, P6 1827 |
| M10 | solution: n's 0 digit leaving the walk untight | P1 1332, P2 1656, P4 1445, P5 1827, P6 1332 |

## Benchmarks

The bench runs the ★ arm on 80 strings of 800 digits, the constraints'
most, all drawn before any is answered: a 1 and then random digits,
with `k` from 1 to 5 by turns, in all five languages. Every
implementation prints `80 strings of 800 digits: sum 28835124088,
checksum 770560034`. C keeps the binomials in one `calloc`ed block
indexed by hand and counts bits with `__builtin_popcountll`; Go uses
`bits.OnesCount64`.

BENCHTAB

## Verification

All five arms print the same output as `reducible.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `c.count_ones()` on an
`i64` used as an index, a `while` loop applying it, a `struct` holding
the digits and a flat memo passed as `mut ref` through a recursion that
reads `count.digits[at]` between two calls, `return if .. { 1 } else {
0 };`, a closure over two `Vec`s for the binomial, `e >>= 1`, and `for
(i, digit) in s.chars().enumerate()` with `continue`. The ★ arm, written
with `let bits: Vec[u8] = s.bytes().collect();`, drew E0236, since
`bytes()` gives a `Slice` and its adaptors need `.iter()`; `karac fix`
inserted it.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 35 fixes; a second run found nothing left. The nested `fn dfs`
was lifted to the top level, its `usize` parameters `i64`, `&[u8]`
`Slice[u8]` and `&mut Vec<Vec<i64>>` `mut ref Vec[Vec[i64]]`; `struct
Solution {}` was added; `s.bytes().collect()` gained `.iter()`;
`vec![0; n + 1]` and `vec![vec![-1i64; n + 1]; n]` became
`Vec.filled(..)`, the suffixes dropped; `as usize` after
`count_ones()` was dropped and `k as usize` became `k as i64`; `!`,
`&&` became `not`, `and`; `&s` and `&mut memo` became `s` and `mut
memo`; and in the glue `&String` became `ref String`, `Solution::`
became `Solution.`, `s.clone()` lost its `.clone()` and the closing `as
i64` was dropped. `(i as u32).count_ones()` as an index, `for d in
0..=up` on a `u8`, and `1_000_000_007` passed as written.
