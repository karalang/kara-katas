# 1896. Minimum Cost to Change the Final Value of Expression

You are given a valid boolean expression as a string `expression`
consisting of the characters `'1'`, `'0'`, `'&'` (bitwise AND operator),
`'|'` (bitwise OR operator), `'('`, and `')'`. For example, `"()1|1"`
and `"(1)&()"` are not valid while `"1"`, `"(((1))|(0))"`, and
`"1|(0&(1))"` are valid expressions.

Return the minimum cost to change the final value of the expression. For
example, if `expression = "1|1|(0&0)&1"`, its value is `1|1|(0&0)&1 =
1|1|0&1 = 1|0&1 = 1&1 = 1`. We want to apply operations so that the new
expression evaluates to `0`.

The cost of changing the final value of an expression is the number of
operations performed on the expression. The types of operations are
described as follows:

- Turn a `'1'` into a `'0'`.
- Turn a `'0'` into a `'1'`.
- Turn a `'&'` into a `'|'`.
- Turn a `'|'` into a `'&'`.

Note: `'&'` does not take precedence over `'|'` in the order of
calculation. Evaluate parentheses first, then in left-to-right order.

```
expression = "1&(0|1)"          ->  1
expression = "(0&0)&(0&0&0)"    ->  3
expression = "(0|(1|0&1))"      ->  1
```

**Constraints:** `1 <= expression.length <= 10^5`, `expression` only
contains `'1'`, `'0'`, `'&'`, `'|'`, `'('`, and `')'`, all parentheses
are properly matched, there will be no empty parentheses (i.e., `"()"`
is not a substring of `expression`).

The arms are `fn min_operations_to_flip(expression: String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_operations_to_flip.kara` ★ | one pass with a frame for each open parenthesis and one for the whole, holding its subexpression's value so far, the least flips that change it, and the operator waiting for the next operand; each operand or closed parenthesis folds into its frame. O(n) |
| `min_operations_to_flip_recursive.kara` | recursive descent, each parenthesis read by a call of its own, folding the same value and least flips, the combining rule as a `match` on the operator and both values. O(n) |
| `min_operations_to_flip_both.kara` | recursive descent by two mutually recursive functions, keeping for each subexpression the least flips that make it 0 and that make it 1; the answer is the one that is not none. O(n) |
| `min_operations_to_flip_postfix.kara` | the shunting yard into postfix, every operator of one precedence and left associative, then a stack of value and least flips. O(n) |
| `min_operations_to_flip_solution.kara` | a Rust solution as LeetCode's Rust users write it (an operand stack of the least flips to 0 and to 1, and an operator stack), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 3 1`);
eight edges, one operand of each, one in parentheses, `1|1` and `1&1`, a
mixed pair, one operand inside four parentheses, and `1|1&0`, read left
to right as `(1|1)&0` (`1 1 1 2 1 1 1 1`); the constraints' most,
`1&1&...&1` of 50000 ones, 33333 parentheses around one operand, and
12500 pairs `(1|0)` joined by `&` (`the most: 1 1 1`); and 3000 random
expressions of 1 to 8 operands, grouped at random (`3000 random cases:
2321 needing one flip, checksum 127120958`). The two recursive arms go
33333 calls deep on the second of the most and run under every backend.
`min_operations_to_flip.py` mirrors the ★ arm, and its output is
byte-identical; Python's search of every set of flips, fewest first,
agrees with it on 1500 more random expressions of 1 to 5 operands. Every
arm gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: every Kāra arm and the harness check clean as first
written. The both arm's `expr` and `operand` call each other, and check
notes it (`L0002`, a note, not an error): their effects are found by
fixed-point inference. The Rust solution takes 12 fixes by `karac fix`'s
count, and its diff is: `struct Solution {}` added; `Vec<(i32, i32)>`
and `Vec<u8>` to `Vec[..]`, and `vec![]` to `Vec.new()`, twice each;
`!ops.is_empty() && ..` to `not ops.is_empty() and ..`; and in the
harness, `&str` to `Str`, `Solution::` to `Solution.`, and the `as i64`
on the answer dropped. Its `*ops.last().unwrap()` and `match c { b'0' |
b'1' | b')' => .. }` are Kāra as written. Every arm's output matches on
the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every set of operands and operators flipped, fewest first,
until the expression's value, read left to right with parentheses first,
changes. It runs 2000 random expressions of 1 to 6 operands, drawn as
the harness draws them. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the whole in parentheses needs as many flips |
| P3 | every operand and operator flipped, which gives the other value by De Morgan, needs as many flips |
| P4 | `(e)&0` needs one flip when `e` is 1 and two when it is 0 |
| P5 | `(e)\|1` needs one flip when `e` is 0 and two when it is 1 |
| P6 | the ★ arm's answer |

It checks clean as first written, but for the same `L0002` note on the
both arm's copy. All 60,000 checks pass on every arm: `2000 cases:
checksum 405656879, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: 0 & 0 changed for the flips of one side alone | P1 235, P3 452, P4 984, P6 940 |
| M2 | ★: a subexpression whose value is 0 taken as one not yet started | P1 364, P3 701, P4 984, P5 368, P6 1456 |
| M3 | recursive: 1 & 1 changed only by flipping both sides | P1 197, P3 399, P6 197 |
| M4 | recursive: every parenthesis counted as one more flip | P1 51, P2 2000, P6 51 |
| M5 | both: & made 1 by the dearer side alone | P1 235, P3 452, P4 984, P6 235 |
| M6 | both: | never turned into & | P1 139, P3 274, P5 288, P6 139 |
| M7 | postfix: no operator ever popped before the next is held | P1 275, P4 150, P5 150, P6 275 |
| M8 | postfix: a mixed pair taken to need two flips | P1 941, P4 1016, P5 984, P6 941 |
| M9 | solution: & made 1 only by flipping both sides | P1 135, P3 274, P4 299, P6 135 |
| M10 | solution: the answer one more than the flips to the value it already has, so always 1 | P1 452, P4 984, P5 1016, P6 452 |

## Benchmarks

The bench builds 20 expressions of 25000 operands, about 10^5 characters
each, once: operands in turn, a parenthesis opened before one at random
and closed after one at random, every operator drawn at random. It makes
1000 calls of the ★ arm, each call's expression drawn from the checksum
so far. Each call is handed the string itself, not a copy. C keeps its
frames in three arrays sized to the expression where the others grow
their lists. It checks clean as first written. Every implementation
prints `1000 calls: checksum 165763548`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.73 s against Rust's 0.78 s (0.71 s with overflow checks
on), C's 0.62 s and Go's 0.88 s; Python takes 15.6 s.
