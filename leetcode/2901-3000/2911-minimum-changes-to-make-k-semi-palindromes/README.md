# 2911. Minimum Changes to Make K Semi-palindromes

Given a string `s` and an integer `k`, partition `s` into `k`
**substrings** such that the letter changes needed to make each
substring a **semi-palindrome** are minimized.

Return the *minimum* number of letter changes required.

A **semi-palindrome** is a special type of string that can be divided
into **palindromes** based on a repeating pattern. To check if a string
is a semi-palindrome:

1. Choose a positive divisor `d` of the string's length. `d` can range
   from `1` up to, but not including, the string's length. For a string
   of length `1`, it does not have a valid divisor as per this
   definition, since the only divisor is its length, which is not
   allowed.
2. For a given divisor `d`, divide the string into groups where each
   group contains characters from the string that follow a repeating
   pattern of length `d`. Specifically, the first group consists of
   characters at positions `1`, `1 + d`, `1 + 2d`, and so on; the
   second group includes characters at positions `2`, `2 + d`,
   `2 + 2d`, etc.
3. The string is considered a semi-palindrome if each of these groups
   forms a palindrome.

```
s = "abcac",  k = 2  ->  1
s = "abcdef", k = 2  ->  2
s = "aabbaa", k = 3  ->  0
```

**Constraints:** `2 <= s.length <= 200`; `1 <= k <= s.length / 2`; `s`
contains only lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `semi.kara` ★ | the cost of every substring first: for each proper divisor `d` of its length, the residue classes' mismatched pairs counted from both ends, the fewest over the divisors kept. Then `best[j][p]`, the fewest changes to cut the first `j` letters into `p` parts of at least 2 letters. O(n³) for the costs, O(n² k) for the cutting |
| `semi_memo.kara` | top down: `split(i, p)` tries every end of the first part and is memoized in a `Map` keyed by `(i, p)`; a part's cost is worked out, from each class collected into a `Vec`, the first time a split asks for it, and memoized too |
| `semi_sieve.kara` | the proper divisors of every length listed once by a sieve; a substring is read as rows of `d` letters, each position paired with the same column in the mirrored row. The cutting table is one row redone once per part |
| `semi_iter.kara` | each residue class as an iterator, `skip(r).step_by(d)`, zipped with its own reverse, the mismatches counted by `filter` and `count` (each pair twice); the cost table and the cutting both built by `map` and `min` chains |
| `semi_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes()`, `vec![vec![i32::MAX / 2; n + 1]; n + 1]`, `1..=n` loops and an `i32` table, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples, then the
total and a checksum of the answers to 303 random strings, 300 of 2 to
60 letters and 3 of 200, LeetCode's most, over a random alphabet of 1
to 26 letters with k from 1 to half the length. `semi.py` mirrors the ★
arm and its output is byte-identical.

```
1 2 0
303 random cases: changes total 2396, checksum 429096417
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to cut the string into k parts, each part
tried against every allowed divisor, its classes built as strings and
compared with their reverses, half the mismatched positions being the
changes. It draws 1500 random strings of 2 to 12 letters and 50 of up
to 40 that the literal reading is not asked, over 1 to 4 letters so
that partial palindromes are common, with k from 1 to half the length,
all before any arm answers.

| | property |
|---|---|
| P1 | up to 12 letters, the answer is the literal reading's |
| P2 | the string reversed: the same answer |
| P3 | every letter moved one along the alphabet: the same answer |
| P4 | the string written twice and cut into 2k parts: at most twice the answer |
| P5 | the answer is between 0 and half the length, each part's plain palindrome (d = 1) costing at most half its letters |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1550 cases, changes total 1533 over the first
1500: checksum 122732948, 46500 checks over 5 arms: 0 failures` under
every lane in Verification, and a Python search over the same cases
gives the same total and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the whole length taken as a divisor | P1 908, P6 944 |
| M2 | ★: each class mirrored from the substring's last letter | P1 123, P6 134 |
| M3 | memo: a split remembered under one part fewer | P1 2, P2 11, P4 77, P6 12 |
| M4 | memo: parts of 3 letters at least | P1 721, P4 633, P5 633, P6 748 |
| M5 | sieve: every number listed as its own divisor | P1 908, P6 944 |
| M6 | sieve: the mirror taken across the whole substring | P1 123, P6 134 |
| M7 | iter: every mismatch counted, not every pair | P1 908, P5 388, P6 944 |
| M8 | iter: the split keeps the dearest way | P1 444, P4 401, P6 478 |
| M9 | solution: the high end steps by 1 | P1 82, P2 25, P6 89 |
| M10 | solution: the last part never filled | P1 1500, P5 1550, P6 1550 |

## Benchmarks

The bench draws 30 strings of 200 letters, LeetCode's most, over a
random alphabet of 1 to 26 letters with k from 1 to 100, all first,
then answers each twice by the ★ arm in all five languages. Every
implementation prints `30 strings of 200, 2 rounds: changes total 2398,
checksum 713145656`.

BENCHTAB

## Verification

All five arms print the same output as `semi.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The harness first built each random string with
`char.from_u32(97 + ...).unwrap()`, as Rust does. The check refused it
(E0236): `char` has no `from_u32`; `char.try_from` takes a `u32` code
point and returns a `Result`, and `.ok()` makes it the `Option` Rust's
`from_u32` gives. Its fix wrote exactly that. The four arms of my own
checked clean as written.

LeetCode's Rust template took 15 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`s.as_bytes()` became `s.bytes()`; `k as usize` became `k as i64`;
`i32::MAX` became `i32.MAX`; both `vec![vec![..; ..]; ..]` tables became
`Vec.filled`; `let mut c = 0` took `: i32`; `let (mut l, mut h)` became
`let mut (l, h)`; `&&` became `and`; `Solution::` took `.`, and the
`as i64` widening the answer was dropped as lossless. The `1..=n`
ranges were kept.
