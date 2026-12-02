# 2992. Number of Self-Divisible Permutations

Given an integer `n`, return *the number of **permutations** of the
**1-indexed** array* `nums = [1, 2, ..., n]`*, such that it's
**self-divisible***.

A **1-indexed** array `a` of length `n` is **self-divisible** if for
every `1 <= i <= n`, `gcd(a[i], i) == 1`.

A **permutation** of an array is a rearrangement of the elements of
that array, for example here are all of the permutations of the array
`[1, 2, 3]`: `[1, 2, 3]`, `[1, 3, 2]`, `[2, 1, 3]`, `[2, 3, 1]`,
`[3, 1, 2]`, `[3, 2, 1]`.

```
n = 1  ->  1
n = 2  ->  1
n = 3  ->  3
```

**Constraints:** `1 <= n <= 12`.

## Approaches

| file | mechanism |
|---|---|
| `perms.kara` ★ | places filled left to right, so the set of values already placed fixes the next place, one past its size; `ways[mask]` pushed on to every free value coprime to that place. O(n 2^n) |
| `perms_search.kara` | every place filled in turn by a depth-first search, each free value coprime to the place marked used in a `Vec[bool]` and freed on the way back. O(n * the search tree) |
| `perms_memo.kara` | from the last place back: the values still to place, as a mask, fill places 1 to their count; each coprime to that count taken off lowest bit first with `rest & -rest` and `trailing_zeros()`, memoized in a `Map[i64, i64]`. O(n 2^n) |
| `perms_ryser.kara` | the count is the permanent of the coprime matrix, each row a mask of its values built by `filter` and `fold`; Ryser's formula sums over every nonempty set S of values the product of each row's `count_ones()` in S, signed (-1)^(n - \|S\|). O(n 2^n) |
| `perms_solution.kara` | a Rust solution as LeetCode's Rust users write it: `f[mask]` pulled from every value in `mask` coprime to the place `mask.count_ones()`, over `vec![0; 1 << n]` with `usize` throughout, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; the count
for every n from 1 to 12, LeetCode's most, which is the whole of the
input; then their total and a checksum. `perms.py` mirrors the ★ arm
and its output is byte-identical.

```
1 1 3
[1, 1, 3, 4, 28, 16, 256, 324, 3600, 3600, 129744, 63504]
n from 1 to 12: total 201081, checksum 726166252
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every permutation of 1 to n generated in turn by a
next-permutation walk, and counted when `gcd(a[i], i) == 1` at every
place. That reading runs for n up to 8; for 9 to 12 the counts come
from a table. With twelve inputs the whole domain is asked of every
arm.

| | property |
|---|---|
| P1 | n up to 8: the count is the literal reading's |
| P2 | n from 9 to 12: the count is the table's, `[3600, 3600, 129744, 63504]`, from enumerating every permutation, by Python's `itertools.permutations` for 9 and 10 and a C next-permutation walk over all 12! for 11 and 12 |
| P3 | 1 <= count <= n!, and count >= 2 once n >= 3: `a[i] = i + 1` and `a[i] = i - 1`, each wrapping round, always qualify |
| P4 | n even: the count is a perfect square, since the even values must fill the odd places and the odd values the even places, and the two halves are counted by the same coprime matrix turned over |
| P5 | n prime: count(n) >= (n - 1) count(n - 1), since n can take any place i < n of a self-divisible permutation of n - 1, whose value moves to place n |
| P6 | each arm agrees with at least three of the other four |

The differential prints `n from 1 to 12, total 201081: checksum
726166252, 360 checks over 5 arms: 0 failures` under every lane in
Verification, the same total and checksum as `perms.py`. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the next place taken as the set's size | P1 6, P2 4, P3 1, P4 5, P5 4, P6 10 |
| M2 | ★: a shared factor of 2 allowed | P1 7, P2 4, P4 6, P6 11 |
| M3 | search: a value never freed again | P1 7, P2 4, P3 11, P5 1, P6 11 |
| M4 | search: the last place never filled | P1 7, P2 4, P4 6, P5 3, P6 11 |
| M5 | memo: the place taken one past the count | P1 4, P2 2, P4 1, P5 3, P6 6 |
| M6 | memo: each value read one low | P1 6, P2 4, P3 1, P4 5, P5 4, P6 10 |
| M7 | ryser: the signs flipped | P1 8, P2 4, P3 12, P4 6, P5 4, P6 12 |
| M8 | ryser: the full set left out | P1 8, P2 4, P3 12, P4 6, P5 5, P6 12 |
| M9 | solution: the place one past the count | P1 4, P2 2, P4 1, P5 3, P6 6 |
| M10 | solution: the value n never placed | P1 8, P2 4, P3 12, P6 12 |

## Benchmarks

The bench answers every n from 1 to 12, LeetCode's most, 3000 times by
the ★ arm in all five languages, every count folded into the checksum.
Every implementation prints `n from 1 to 12, 3000 rounds: checksum
746756344`.

BENCHTAB

## Verification

All five arms print the same output as `perms.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`if let Some(known) = memo.get(left) { return *known; }`, the lowest
bit by `rest & -rest`, `count_ones()` and `trailing_zeros()` on an
`i64`, a row mask from `(1..n + 1).filter(..).fold(0, |m, j| m | (1 <<
(j - 1)))`, `.product()` into an `i64`, and the literal reading's
`a[(i + 1)..].reverse()` on a slice of a `Vec`.

LeetCode's Rust template took 5 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `vec![0; 1
<< n]` became `Vec.filled(1 << n, 0)`; `&&` became `and`; `Solution::`
took `.`, and the final `as i64` went. The `usize` parameters and
locals, `n as usize`, `mask.count_ones() as usize`, `for j in 1..=n`
and `for mask in 1..1 << n` passed as written.
