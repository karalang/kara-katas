# 1963. Minimum Number of Swaps to Make the String Balanced

You are given a 0-indexed string `s` of even length `n`. The string
consists of exactly `n / 2` opening brackets `'['` and `n / 2` closing
brackets `']'`. A string is called balanced if and only if it is the
empty string, or it can be written as `AB`, where both `A` and `B` are
balanced strings, or it can be written as `[C]`, where `C` is a balanced
string. You may swap the brackets at any two indices any number of
times. Return the minimum number of swaps to make `s` balanced.

```
s = "][]["    ->  1
s = "]]][[["  ->  2
s = "[]"      ->  0
```

**Constraints:** `n == s.length`; `2 <= n <= 10^6`; `n` is even; `s[i]`
is either `'['` or `']'`; the number of opening brackets `'['` equals `n
/ 2`, and the number of closing brackets `']'` equals `n / 2`.

The arms are `fn min_swaps(s: String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_swaps.kara` ★ | brackets matched greedily as they come over `chars()`, the closing ones left unmatched counted; `m` of them face `m` unmatched opening ones after them, and one swap of the first such pair fixes two of each, so the answer is `(m + 1) / 2`. O(n) |
| `min_swaps_prefix.kara` | the deepest the closing brackets run ahead of the opening ones over any prefix, which is the count left unmatched, over `bytes()`. O(n) |
| `min_swaps_swap.kara` | the swaps made on a `Vec[char]`: whenever the closing brackets run ahead, the current one swapped with the rightmost opening bracket, found by a second index moving left. O(n) |
| `min_swaps_stack.kara` | a stack that drops each matched pair, tested with `stack.last() == Some('[')`, leaving `]]]...[[[`, `m` of each, and `(m + 1) / 2` swaps. O(n) |
| `min_swaps_solution.kara` | a Rust solution as LeetCode's Rust users write it (a balance and the most the closing brackets run ahead, in `i32`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 2 0`);
five edges, one pair backwards, two, four, a nested pair, and a closing
bracket first with the rest balanced (`1 1 2 0 1`); the constraints'
most, 10^6 brackets, every closing one first, `][` repeated, and a
random order (`the most: 250000 1 5026`); and 3000 random cases of 2 to
16 brackets, half of each in a random order (`3000 random cases:
checksum 729248802`). `min_swaps.py` mirrors the ★ arm, and its output
is byte-identical; Python's literal reading, a breadth-first search over
the swaps, agrees with it on every one of the 1274 strings of 2 to 12
brackets. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written, `stack.last() == Some('[')` and `c.swap(i, j)` on `i64` indices
among them. The Rust solution takes 5 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `: i32` on the balance and the
most, whose literals Rust types from the `i32` they meet and Kāra would
make `i64`; and in the adapter, `Solution::` to `Solution.` and an `as
i64` on the `i32` answer, which widens itself, dropped. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a breadth-first search, level by level, over every string
that swaps of any two brackets reach from `s`, the fewest swaps the
level of the first balanced one. It runs 2000 random cases of 2 to 10
brackets, half of each in a random order. Each arm meets six properties
on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the string read backwards with each bracket turned around gives the same answer |
| P3 | a matched pair `[]` added at the front or the back gives the same answer |
| P4 | no swaps exactly when the string is balanced, and never more than `(n / 2 + 1) / 2` |
| P5 | one swap of two brackets, drawn at random, moves the answer by at most one |
| P6 | the ★ arm's answer |

As first written, check gave it three findings, and `karac fix` makes 5
fixes for them: the search's `Set` takes `s` by value, so `literal` and
the `check_case` that calls it were given `own String` parameters and
that call a `.clone()`; `vec![start]` became the list literal `[start]`;
and a `.clone()` handed to a borrowing parameter was dropped. All 60,000
checks pass on every arm: `2000 cases: checksum 501751538, 60000 checks
over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`. Python, over the same cases, gives
the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the unmatched closing brackets halved, rounded down | P1 1013, P4 897, P6 4052 |
| M2 | ★: an opening bracket left open when it is the only one | P1 818, P2 197, P3 169, P4 556, P6 3272 |
| M3 | prefix: the deepest the closing brackets run ahead started at 1 | P1 556, P4 556, P6 556 |
| M4 | prefix: the deepest halved, rounded down | P1 1013, P4 897, P6 1013 |
| M5 | swap: the balance after a swap set to 0, not 1 | P1 1444, P4 936, P5 714, P6 1444 |
| M6 | swap: a swap made only when the closing brackets run two ahead | P1 1035, P4 897, P6 1035 |
| M7 | stack: a closing bracket dropped against a closing one | P1 1182, P2 230, P3 790, P4 556, P6 1182 |
| M8 | stack: the brackets left halved, rounded down | P1 1013, P4 897, P6 1013 |
| M9 | solution: the most the opening brackets run ahead taken | P1 1217, P3 572, P4 1128, P6 1217 |
| M10 | solution: the most the closing brackets run ahead halved, rounded down | P1 1013, P4 897, P6 1013 |

## Benchmarks

The bench draws four strings of 10^6 brackets, half of each in a random
order, once, and makes 300 calls of the ★ arm, each on the string the
checksum so far picks. Kāra, Rust and Go walk the characters, C the
bytes up to the terminating zero, and Python the string. Every
implementation prints `300 calls: checksum 628616165`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.46 s against Rust's 0.42 s (0.57 s with overflow checks
on), C's 0.34 s and Go's 0.56 s; Python takes 15.9 s.
