# 3309. Maximum Possible Number by Binary Concatenation

You are given an array of three integers `nums`. Return the largest
number whose binary representation can be formed by joining the binary
representations of all three, in some order. No representation has
leading zeros.

```
nums = [1,2,3]   ->  30     ("1" + "11" + "10" = "11110")
nums = [2,8,16]  ->  1296   ("10" + "1000" + "10000" = "10100010000")
```

**Constraints:** `nums.length == 3`, `1 <= nums[i] <= 127`.

## Approaches

| file | mechanism |
|---|---|
| `number.kara` ★ | all six orders by three nested index loops; joining `b` after `a` is `(a << bit_length(b)) \| b`, the bit length from `64 - x.leading_zeros()`. O(1) |
| `number_sort.kara` | one `sort_by`: `a` before `b` when `a` then `b` makes the larger number, then a `fold` that shifts each in; the bit length counted by hand. O(1) for three |
| `number_text.kara` | as text: each number's binary digits built as a `String`, the six orders joined and compared as text, which works since all have the same length, and the largest read back digit by digit. O(1) |
| `number_pick.kara` | by recursion: the best from what is left is, over each choice of the next number, that number followed by the best of the rest, carried as a value and a bit length. O(n!) |
| `number_solution.kara` | a Rust solution as LeetCode's Rust users write it: `sort_by` on `format!("{:b}{:b}", ..)`, the texts collected into one `String` and read back with `i32::from_str_radix(&s, 2)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (all three at 127, the constraints' most, all 1, and powers of two
whose order matters), on one line; then every triple of values from 1
to 24, folded into a sum and a checksum; then 2000 random triples from
1 to 127, folded the same way. `number.py` mirrors the ★ arm, and its
output is byte-identical.

```
[30, 1296, 2097151, 7, 1600]
every triple up to 24: sum 76700636, checksum 169298074
2000 random triples: sum 1060857882, checksum 338157768
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each number's binary text, `f"{x:b}"`, the three joined
in each of the six orders, each read back as a number, and the largest.
It draws 2000 random triples from 1 to 127, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | as many binary digits as the three have together, the top one 1 |
| P3 | the numbers in reverse order: the same answer |
| P4 | as many 1 bits as the three have together |
| P5 | no smaller than the three joined in the order given |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 triples, sum 1060857882: checksum 338157768, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same triples, `int(.., 2)` over every
`itertools.permutations` of the `bin` texts, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M7 first put the chosen number after the rest
instead of before it, which changes nothing: the arm tries every number
in every place, so the largest over all the orders is the same either
way. It was replaced by the chosen number's own bits left out of the
length passed up.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each bit length one short, so the numbers overlap | P1 2000, P2 2000, P4 1532, P5 2000, P6 2000 |
| M2 | ★: the second number used twice | P1 1991, P2 1731, P4 1568, P6 1991 |
| M3 | sort: the order reversed | P1 1997, P5 1657, P6 1997 |
| M4 | sort: each number shifted in by one bit | P1 2000, P2 2000, P3 11, P4 1973, P5 2000, P6 2000 |
| M5 | text: the smallest text kept | P1 1997, P5 1657, P6 1997 |
| M6 | text: each number's digits written backwards | P1 1985, P2 213, P5 921, P6 1985 |
| M7 | pick: the chosen number's own bits left out of the length passed up | P1 2000, P2 2000, P4 1992, P5 2000, P6 2000 |
| M8 | pick: the smallest choice kept | P1 1997, P5 1657, P6 1997 |
| M9 | solution: a's digits twice in the comparison | P1 18, P3 41, P6 18 |
| M10 | solution: the sorted texts joined in reverse | P1 1997, P5 1657, P6 1997 |

## Benchmarks

The bench runs the ★ arm on every triple of values from 1 to 115, in
all five languages. Every implementation prints `every triple up to
115: sum 686949365326, checksum 957169855`. The Kāra and Rust benches
build a three-element vector per triple, as the arms take one; C and Go
pass an array and a slice literal.

BENCHTAB

## Verification

All five arms print the same output as `number.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `64 -
x.leading_zeros()`, `(a << n) | b` on `i64`s, a `sort_by` closure whose
body is a block ending in `ba.cmp(ab)`, `String` comparison with `>`, a
fixed array of six index triples walked with `.iter()`, `if` used as an
operand of `+`, and a recursive function returning a tuple read with
`.0`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 18 fixes; a second run found nothing left. `struct Solution {}`
was added; `mut nums: Vec<i32>` became `nums: own Vec[i32]` with `let
mut nums = nums;`; each `format!("{:b}{:b}", a, b)` became the f-string
`f"{a:b}{b:b}"`; `ba.cmp(&ab)` lost its `&`; the `.collect()` of the
mapped texts into a `String` became `Vec[String].from_iter(..).join("")`;
`i32::from_str_radix(&s, 2)` became `i32.from_str_radix(s, 2)`; and in
the glue `&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`,
`Solution::` became `Solution.` and the closing `as i64` was dropped.
