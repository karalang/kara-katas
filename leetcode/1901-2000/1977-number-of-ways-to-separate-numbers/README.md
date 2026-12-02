# 1977. Number of Ways to Separate Numbers

You wrote down many positive integers in a string called `num`. However,
you realized that you forgot to add commas to separate the different
numbers. You remember that the list of integers was non-decreasing and
that no integer had leading zeros. Return the number of possible lists
of integers that you could have written down to get the string `num`.
Since the answer may be large, return it modulo `10^9 + 7`.

```
num = "327"  ->  2
num = "094"  ->  0
num = "0"    ->  0
```

**Constraints:** `1 <= num.length <= 3500`; `num` consists of digits
`'0'` through `'9'`.

The arms are `fn number_of_combinations(num: String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `number_of_combinations.kara` ★ | `lcp[i][j]`, the longest common prefix of the suffixes at `i` and `j`, compares two pieces of one length in one step, and `upto[j][len]` counts the splits of the first `j` digits whose last piece has `len` digits or fewer: a piece of `len` digits follows any shorter piece, and one of the same length that is no larger. O(n^2) |
| `number_of_combinations_hash.kara` | the ★ arm's count, each pair of pieces of one length compared by a binary search for their longest common prefix over prefix hashes under two moduli, with no table of common prefixes. O(n^2 log n) |
| `number_of_combinations_diag.kara` | each comparison of a piece with the piece of the same length before it worked out once into a table of `bool`s, by walking each diagonal of pairs `len` apart from the right with the run of equal digits; the count over one flat list. O(n^2) |
| `number_of_combinations_forward.kara` | the count pushed forwards: the splits whose last piece starts at `i` pass on to every longer piece that starts where it ends, and to the one of the same length when that is no smaller, through a row of differences for each start. O(n^2) |
| `number_of_combinations_solution.kara` | a Rust solution as LeetCode's Rust users write it (`num.as_bytes()`, `vec![vec![0i32; n + 1]; n + 1]` tables of common prefixes, splits and their suffix sums, `as usize` and `as i64` casts), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 0 0`);
six edges, one digit, two equal digits, a falling pair, a one and two
zeros, ten ones, whose splits are the partitions of 10, and the digits 1
to 9 (`1 2 1 1 42 30`); the constraints' most, 3500 digits, every one a
one, a one and 3499 zeros, and random digits (`the most: 755568658 1
736799103`); and 3000 random cases of 1 to 12 digits from 0 to 2, the
first possibly 0 (`3000 random cases: 991 with no split, checksum
278543044`). `number_of_combinations.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, every one of the
`2^(n - 1)` ways to cut the digits tried, agrees with it on 3000 random
cases of up to 12 digits, and the partitions of 3500 and of 10, counted
apart, are 755568658 and 42. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the harness checks clean as first written. The ★ arm's
first version read `num.bytes().collect()`, and check refused it with
E0236, as `bytes()` is a `Slice[u8]` and an adaptor needs `.iter()`;
`karac fix` wrote `num.bytes().iter().collect()`, 1 fix. The other three
arms each wrote Rust's `num.as_bytes()`, which `karac fix` makes
`num.bytes()`, and the hash arm's four `vec![0; n + 1]` became
`Vec.filled(n + 1, 0)`: 5 fixes there and 1 in each of the others. The
Rust solution takes 13 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `num.as_bytes()` to `num.bytes()`; the three
`vec![vec![0i32; ...]; n + 1]` to `Vec.filled(n + 1, Vec.filled(...,
0i32))`; `as usize` to `as i64`; `||` to `or`; `cur += dp[k][i] as i64`
to `cur += dp[k][i]`, as the `i32` widens itself; and in the adapter,
`Solution::` to `Solution.` and an `as i64` dropped for the same reason.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every way to cut the digits, a bit for each gap, kept when no
piece starts with a zero and no piece is larger than the one after it,
the shorter piece the smaller and the first digit that differs deciding
between two of one length. It runs 2000 random cases of 1 to 10 digits
from 0 to 4, the first possibly 0. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | a zero put in front leaves no split |
| P3 | every digit doubled, which keeps their order, gives the same count |
| P4 | a 9 put after loses no split, as it joins the last piece |
| P5 | a 1 put in front loses no split, as it is a piece of its own no larger than any first piece |
| P6 | the ★ arm's answer |

As first written, check refused its digit-doubling `c as u8` with
E_CHAR_AS_NARROW_INT, as a `char` does not fit in 8 bits, and `karac
fix` wrote `c as u32 as u8`, 1 fix. All 60,000 checks pass on every arm:
`2000 cases: checksum 280944642, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. The ★
arm's first edit, two equal pieces refused with `same > len`, read one
digit past the end when the second piece ends the string, and stopped
there on the index, so the table holds the second edit tried in its
place. Four edits that would have survived were set aside before
running: `<=` for `<` on the first digit that differs, where the two
cannot be equal; the hash arm's two moduli joined by `or`, which only a
collision would show; the forward arm's skip of an empty count dropped,
which only makes it slower; and the hash arm's midpoint rounded down,
which never ends.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a piece let follow one of its length when all but the last digit match | P1 726, P6 2904 |
| M2 | ★: every piece of the same length before counted, larger or not | P1 1240, P4 134, P6 4960 |
| M3 | hash: the first digit that differs read the wrong way round | P1 1027, P5 264, P6 1027 |
| M4 | hash: the search never finding two pieces equal | P1 344, P5 12, P6 344 |
| M5 | diag: the run of equal digits not reset where they differ | P1 550, P6 550 |
| M6 | diag: the longest length of a pair never compared | P1 521, P6 521 |
| M7 | forward: each count reaching the end taken as one split | P1 698, P6 698 |
| M8 | forward: the longest next piece left out | P1 1292, P6 1292 |
| M9 | solution: a piece of the same length counted whether it is larger or not | P1 1240, P4 134, P6 1240 |
| M10 | solution: a piece starting with a zero counted | P1 631, P6 631 |

## Benchmarks

The bench draws ten strings of 1500 digits from 1 to 3 once, and makes
20 calls of the ★ arm, each on the string the checksum so far picks.
Each call builds two tables of `(n + 1)^2` entries, the common prefixes
in `i32` and the counts in `i64`: nested lists in Kāra, Rust, Go and
Python, and flat arrays in C. Every implementation prints `20 calls:
checksum 688111076`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.50 s against Rust's 0.68 s (0.66 s with
overflow checks on), C's 0.39 s and Go's 0.63 s; Python takes 13.7 s.
