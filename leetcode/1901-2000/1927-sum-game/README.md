# 1927. Sum Game

Alice and Bob take turns playing a game, with Alice starting first. You
are given a string `num` of even length consisting of digits and `'?'`
characters. On each turn, a player will do the following if there is
still at least one `'?'` in `num`: choose an index `i` where `num[i] ==
'?'`, and replace `num[i]` with any digit between `'0'` and `'9'`. The
game ends when there are no more `'?'` characters in `num`. For Bob to
win, the sum of the digits in the first half of `num` must be equal to
the sum of the digits in the second half. For Alice to win, the sums
must not be equal. For example, if the game ended with `num = "243801"`,
then Bob wins because `2+4+3 = 8+0+1`. If the game ended with `num =
"243803"`, then Alice wins because `2+4+3 != 8+0+3`. Assuming Alice and
Bob play optimally, return `true` if Alice will win and `false` if Bob
will win.

```
num = "5023"      ->  false
num = "25??"      ->  true
num = "?3295???"  ->  false
```

**Constraints:** `2 <= num.length <= 10^5`, `num.length` is even, `num`
consists of only digits and `'?'`.

The arms are `fn sum_game(num: String) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `sum_game.kara` ★ | each half's digit sum and `?`s counted into two-place arrays. Alice moves last, and wins, when the `?`s are odd in number; otherwise Bob answers each digit `x` with `9 - x`, and Alice wins exactly when the halves do not balance with each `?` worth 4.5, doubled as `2 * (left - right) != 9 * (right ?s - left ?s)`. O(n) |
| `sum_game_cancel.kara` | a `?` in each half cancels, as Bob copies into one whatever Alice writes in the other; of the `k` `?`s left in one half, Bob wins only when `k` is even and the other half leads by exactly `9 * k / 2`. O(n) |
| `sum_game_signed.kara` | one signed total over the bytes, a digit on the left adding twice itself and on the right taking it away twice, a `?` counting 9 on its side; Bob wins only when the total is 0 and the `?`s are even in number. O(n) |
| `sum_game_fold.kara` | the halves taken as string slices, each tallied by a `fold` over its characters into its sum and its `?`s. O(n) |
| `sum_game_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ test over `as_bytes()`, the sums in `i32`s), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`false
true false`); five edges, no `?` over equal halves and over unequal
ones, one `?` in each half over equal halves, two `?`s on the left
against a 9 on the right, and the same against an 8 (`false true false
false true`); the constraints' most, 10^5 characters, every one a `?`,
the left half `?`s against 9s and 0s balancing them, and digits at
random with a `?` in about one place in three (`the most: false false
true`); and 3000 random cases of 2 to 8 characters, about 2 in 7 of them
a `?` (`3000 random cases: 2819 won by Alice, checksum 964804733`).
`sum_game.py` mirrors the ★ arm, and its output is byte-identical;
Python's literal reading, below, agrees with it on 3000 more random
cases of up to 10 characters. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the cancel and fold arms and the harness check clean as
first written; the ★ and signed arms take one fix each, the `as i64` on
a digit's byte, `(bytes[i] - b'0') as i64`, dropped as unnecessary. The
Rust solution takes 11 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `num.as_bytes()` to `num.bytes()`; `let (mut
s1, mut s2, mut q1, mut q2)` to `let mut (s1, s2, q1, q2)`; the `as i32`
on a digit's byte dropped twice; and in the harness, `Solution::` to
`Solution.` and `num.clone()` to `num`, as a parameter borrows. Every
arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the whole game played out, every digit from 0 to 9 tried in a
`?` of either half by both players, Alice winning a position when one of
her moves wins and Bob when all of hers lose, the positions remembered
by the halves' difference and each half's `?`s left. It runs 2000 random
cases drawn as the harness draws them. Each arm meets six properties on
each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the halves swapped |
| P3 | each half read backwards |
| P4 | one more `?` in each half, which Bob can always answer in the other |
| P5 | every `?` written 0, Alice wins exactly when the halves' sums differ |
| P6 | the ★ arm's answer |

It checks clean as first written but for Rust's `collect::<String>()` in
an f-string hole: `karac fix` deleted the turbofish and left a
`collect()` that nothing gives a type, refused with no further fix
(B-2026-12-02-218). The two strings it built became annotated bindings.
All 60,000 checks pass on every arm: `2000 cases: checksum 563484453,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried. Alice wins about 15 cases in 16, so an edit that makes
her win more often fails few: M7, a `?` adding 9 as well as counting, is
caught by only 7 cases. M6 and M9 are the same edit to two arms, the
halves split one place late, and fail alike.

| | edit | failures by property |
|---|---|---|
| M1 | ★: Alice winning on even `?`s, not odd | P1 87, P5 153, P6 348 |
| M2 | ★: the `?`s' difference taken the other way round | P1 8, P6 32 |
| M3 | cancel: no `?`s cancelled across the halves | P1 58, P2 18, P4 81, P6 58 |
| M4 | cancel: the parity of the `?`s left not tested | P1 21, P2 53, P6 21 |
| M5 | signed: a `?` adding 9 on either side | P1 54, P2 21, P4 51, P6 54 |
| M6 | signed: the halves split one place late | P1 100, P2 40, P3 33, P5 94, P6 100 |
| M7 | fold: a `?` adding 9 to its half's sum as well | P1 7, P6 7 |
| M8 | fold: the right half read from one place late | P1 157, P2 153, P3 82, P5 254, P6 157 |
| M9 | solution: the halves split one place late | P1 100, P2 40, P3 33, P5 94, P6 100 |
| M10 | solution: the `?`s' sum, not their difference | P1 63, P2 21, P4 50, P6 63 |

## Benchmarks

The bench builds 20 strings of 10^5 characters once, about 1 in 3 a `?`
and the rest digits at random, and makes 1000 calls of the ★ arm, each
call's string drawn from the checksum so far. Each call is handed the
string itself, not a copy. It checks clean as first written. Every
implementation prints `1000 calls: checksum 745269870`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.43 s against Rust's 0.41 s (0.47 s with overflow checks
on), C's 0.44 s and Go's 0.52 s; Python takes 13.1 s.
