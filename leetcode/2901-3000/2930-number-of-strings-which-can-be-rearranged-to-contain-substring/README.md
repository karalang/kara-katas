# 2930. Number of Strings Which Can Be Rearranged to Contain Substring

You are given an integer `n`.

A string `s` is called **good** if it contains only lowercase English
characters **and** it is possible to rearrange the characters of `s`
such that the new string contains `"leet"` as a **substring**.

Return *the **total** number of good strings of length* `n`. Since the
answer may be large, return it **modulo** `10^9 + 7`.

```
n = 4   ->  12          ("eelt", "eetl", "elet", ..., "teel")
n = 10  ->  83943898    (526083947580 mod 10^9 + 7)
```

**Constraints:** `1 <= n <= 10^5`.

A string can be rearranged to hold `"leet"` exactly when it has at least
one `l`, two `e`s and one `t`, so the order of the letters never
matters, only how many of each there are.

## Approaches

| file | mechanism |
|---|---|
| `count.kara` ★ | inclusion and exclusion over the three ways to fall short: no `l`, no `t`, fewer than two `e`s. Strings of `e` and `k` other letters with at most one `e` number `k^n + n k^(n-1)`; each term a modular power by squaring. O(log n) |
| `count_dp.kara` | the letters placed one at a time, the state the counts of `l`, `e` and `t` so far capped at 1, 2 and 1: twelve states in a `Vec`, each step a new letter that is one of the three or one of the 23 others. O(12 n) |
| `count_memo.kara` | recursive with a memo: the ways to finish a string with `i` letters to place while `l`, `e` and `t` more are wanted, a `Map` keyed by the four-tuple, the recursion `n` deep. O(12 n) |
| `count_matrix.kara` | the twelve-state step as a 12 x 12 matrix in a `struct` with methods, raised to the `n`th power by squaring. O(12^3 log n) |
| `count_solution.kara` | a Rust solution as LeetCode's Rust users write it: a fixed-size `[[[i64; 2]; 3]; 2]` table rolled forward a letter at a time with a `const MOD`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against two literal readings of the statement, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
letters, LeetCode's most; then a checksum of the answers for every
length from 1 to 300. The memo arm keeps 12 entries per letter in its
`Map`, so the harness stops at 10^5 once rather than sweeping long
lengths. `count.py` mirrors the ★ arm with Python's `pow` and its output
is byte-identical.

```
12 83943898
778066325
300 lengths: checksum 743946119
```

## Differential

The answer depends on `n` alone, so `differential.kara` asks every
length from 1 to 120 and holds two literal readings of the statement:
`brute` tries every string of the length over four kinds of letter,
`l`, `e`, `t` and one standing for the 23 others, keeps it when it holds
an `l`, two `e`s and a `t`, and weights it by 23 for each other letter
(lengths up to 8); `counts` sums over every count of `l`, `e` and `t`
that meets `"leet"`, the places for them chosen by binomials from
Pascal's triangle and the rest filled 23 ways each.

| | property |
|---|---|
| P1 | the answer is the brute reading's up to 8 letters, and the counts reading's past that |
| P2 | the answer is the counts reading's |
| P3 | fewer than 4 letters: 0 |
| P4 | the answer is a residue, from 0 to 10^9 + 6 |
| P5 | 4 letters: 12, the arrangements of `"leet"`; 5 letters: 1460 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `120 lengths: checksum 256055896, 3600 checks
over 5 arms: 0 failures` under every lane in Verification, and Python's
`math.comb` over the same lengths gives the same checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: no l and no t taken twice, few e once | P1 120, P2 120, P3 3, P5 2, P6 120 |
| M2 | ★: the single e in one place only | P1 118, P2 118, P3 1, P5 2, P6 118 |
| M3 | dp: 22 other letters | P1 116, P2 116, P5 1, P6 116 |
| M4 | dp: the e count capped at one | P1 117, P2 117, P5 2, P6 117 |
| M5 | memo: one letter too few allowed | P1 118, P2 118, P3 1, P5 2, P6 118 |
| M6 | memo: an e meets no need | P1 117, P2 117, P5 2, P6 117 |
| M7 | matrix: 24 other letters | P1 116, P2 116, P5 1, P6 116 |
| M8 | matrix: the t never asked for | P1 118, P2 118, P3 1, P5 2, P6 118 |
| M9 | solution: a t leaves the state as it was | P1 117, P2 117, P5 2, P6 117 |
| M10 | solution: an l counted twice | P1 117, P2 117, P5 2, P6 117 |

## Benchmarks

The bench asks the ★ arm for every length from 1 to 10^5, LeetCode's
most, 6 times round, in all five languages; every mirror, Python's
included, writes the power by squaring out as a loop. Every
implementation prints `100000 lengths, 6 rounds: checksum 68168015`.

BENCHTAB

## Verification

All five arms print the same output as `count.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The ★ arm's first draft was wrong, and the harness caught it on
LeetCode's first example (36 for 12): its helper for "at most one `e`"
took the alphabet with the `e` in it and powered `letters` and `letters
- 1`, where both terms want the letters other than `e`. The other three
arms checked clean as written and agreed from the start.

LeetCode's Rust template took 5 `karac fix` edits, the wrapper
included: `struct Solution {}` came for the `impl`; the two `[[[0i64;
2]; 3]; 2]` tables lost their `i64` suffix and stayed fixed-size arrays
(`[v; n]` is Kāra's `Array`), assigned whole with `dp = nd`; `Solution::`
took `.`; and the `as i64` on the `i32` result was dropped as a lossless
widening. `const MOD: i64 = 1_000_000_007` kept its underscores.
