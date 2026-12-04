# 3307. Find the K-th Character in String Game II

Alice starts with the word `"a"`. You are given a positive integer `k`
and an array `operations`, and Bob makes Alice perform every operation
in order: `operations[i] = 0` appends a copy of the word to itself, and
`operations[i] = 1` appends a copy with every character moved on to the
next letter, `'z'` going round to `'a'`. Return the `k`-th character of
the word after all the operations. The input guarantees the word has at
least `k` characters by then.

```
k = 5,  operations = [0,0,0]    ->  "a"
k = 10, operations = [0,1,0,1]  ->  "b"
```

**Constraints:** `1 <= k <= 10^14`, `1 <= operations.length <= 100`,
`operations[i]` is 0 or 1.

## Approaches

| file | mechanism |
|---|---|
| `character.kara` ★ | the bits of `k - 1` read from the bottom with `&` and `>>=`: bit `i` set means the character lies in the half operation `i` added, which moved it on if that operation was a 1. O(log k) |
| `character_halves.kara` | recursion by halves: past the half of the shortest word that reaches `k`, the letter at `k - 2^(m - 1)`, moved on if operation `m - 1` shifts. O(log k) |
| `character_down.kara` | the same halves from the top down in a loop, each half `k` lies past taken off and its operation counted, the letter taken from a `Str` of the alphabet. O(log k) |
| `character_fold.kara` | an iterator: the indices below 64 of the set bits of `k - 1`, each mapped to its operation, summed. O(64) |
| `character_solution.kara` | a Rust solution as LeetCode's Rust users write it: the highest set bit of `k - 1` from `leading_zeros`, its operation added and its power of two taken off `k`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and three
more (the first character, and `k = 10^14`, the constraints' most,
after 47 shifting operations and after 100 that alternate), on one
line; then 2000 random games of 1 to 12 operations with every `k` that
fits, and 2000 of 100 operations with `k` up to 10^14, folded into two
checksums. `character.py` mirrors the ★ arm, and its output is
byte-identical.

```
[a, b, a, e, p]
2000 small games: checksum 237999283; 2000 of 100 operations: checksum 655066300
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a `String` that starts as `"a"`, and for each operation
in turn a copy of it appended, moved on one letter when the operation
is 1; then its `k`-th letter. It draws 2000 random games of 1 to 12
operations with `k` from 1 to the word's length, and one more operation
for each, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | no more letters past `'a'` than there are shifting operations |
| P3 | every operation made a 0: `'a'` |
| P4 | one more operation appended: the same letter |
| P5 | every operation flipped: the two answers' shifts add up to the 1 bits of `k - 1` |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 games: checksum 305987542, 60000 checks over 5 arms: 0
failures` under every lane in Verification. A Python reading of the
same games, building the word, gives the same checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a bit counted when either it or its operation is set | P1 1687, P2 1301, P3 1842, P5 1842, P6 1687 |
| M2 | ★: every bit read against the first operation | P1 1377, P2 261, P6 1377 |
| M3 | halves: the half moved on when its operation is a copy | P1 1510, P2 324, P3 1842, P6 1510 |
| M4 | halves: the first letter 'b' | P1 2000, P2 459, P3 2000, P5 2000, P6 2000 |
| M5 | down: a half taken off when k is at its end, not past it | P1 827, P5 1165, P6 827 |
| M6 | down: every half taken off counted as a shift | P1 1524, P2 750, P3 1842, P5 1842, P6 1524 |
| M7 | fold: each operation read flipped | P1 1510, P2 324, P3 1842, P6 1510 |
| M8 | fold: the lowest bit skipped | P1 498, P5 970, P6 498 |
| M9 | solution: each operation read flipped | P1 1510, P2 324, P3 1842, P6 1510 |
| M10 | solution: half the bit taken off | P1 1471, P2 1132, P5 1664, P6 1471 |

## Benchmarks

The bench runs the ★ arm on 3600 games of 100 operations, the
constraints' most, each asked for 200 values of `k` up to 10^14, all
drawn before any is answered, in all five languages. Every
implementation prints `3600 games of 200 questions: checksum
705752091`.

BENCHTAB

## Verification

All five arms print the same output as `character.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `rest & 1 == 1` and
`rest >>= 1` on an `i64`, `1 << m` compared with `k`, a recursive
function that returns a `char` from an `if` expression, `(0..m).rev()`,
and `(0..64).filter(|i| (k - 1) >> i & 1 == 1).map(..).sum()` into an
annotated `i64`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 9 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `1i64 << p` lost its suffix;
and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`
and `Solution::` became `Solution.`. `let p = 63 - (k -
1).leading_zeros() as usize;` passed as written and drew no
`usize_outside_ffi` warning, though `p` is then a `usize` index and
shift count; that is noted for review rather than changed by hand.
