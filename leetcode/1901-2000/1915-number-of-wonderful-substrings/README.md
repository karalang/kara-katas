# 1915. Number of Wonderful Substrings

A wonderful string is a string where at most one letter appears an odd
number of times: `"ccjjc"` and `"abab"` are wonderful, `"ab"` is not.
Given a string `word` of the first ten lowercase English letters (`a` to
`j`), return the number of wonderful non-empty substrings in `word`. A
substring that appears more than once is counted each time it appears.

```
word = "aba"    ->  4     a, b, a, aba
word = "aabb"   ->  9     a, a, b, b, aa, bb, aab, abb, aabb
word = "he"     ->  2     h, e
```

**Constraints:** `1 <= word.length <= 10^5`, `word` consists of
lowercase English letters from `a` to `j`.

The arms are `fn wonderful_substrings(word: String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `wonderful_substrings.kara` ★ | a bit for each letter's parity: a substring is wonderful when the parities of the prefixes at its ends agree or differ in one bit, so the prefixes seen so far are counted by parity in a table of 2^10, and each end pairs with the earlier ones that agree or differ in one bit. O(10 n) |
| `wonderful_substrings_map.kara` | the ★ count with the parities counted in a `Map`, which holds only the parities that occur |
| `wonderful_substrings_sorted.kara` | every prefix's parity listed and sorted: the pairs of equal parities counted in runs, and each parity's pairs one bit above it found by `partition_point`, so each pair of ends is met once. O(n log n) |
| `wonderful_substrings_passes.kara` | eleven passes over the prefixes' parities, one for each way a substring can be wonderful: every count even, or only letter `t`'s odd. O(11 n) |
| `wonderful_substrings_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ table over `bytes()`, a `usize` mask), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`4 9 2`);
seven edges, one letter, a letter twice, two letters, three, one letter
four times, every letter once, and every letter twice, mirrored (`1 3 2
3 10 10 48`); the constraints' most, 10^5 letters at random from `a` to
`j`, all `a`, `ab` over and over, and `a` to `j` over and over (`the
most: 53865319 5000050000 3750025000 749965000`); and 3000 random cases
of 1 to 12 letters from `a` to `c` (`3000 random cases: 358 where every
substring is wonderful, checksum 673072762`). `wonderful_substrings.py`
mirrors the ★ arm, and its output is byte-identical; Python's check of
every substring agrees with it on 20,000 more random cases. Every arm
gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: the ★, map and sorted arms check clean as first written.
The passes arm takes one fix, from an error: `word.as_bytes()` to
`word.bytes()`, which is already a `Slice[u8]` (`E0236`). The harness
first built its random letters as `('a' as i64 + r) as char`, which is
refused, as not every integer is a `char` (`E_INT_AS_CHAR`), with no
machine fix; it was written `(b'a' + r as u8) as char`, as a `u8` casts
to `char`. The Rust solution takes 6 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `vec![0i64; 1024]` to
`Vec.filled(1024, 0)`; `0i64` to `0`; and in the harness, `&str` to
`Str` and `Solution::` to `Solution.`. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every substring, its letters counted, and wonderful when at
most one count is odd. It runs 2000 random cases of 1 to 12 letters,
every second from `a` to `c` and the rest from `a` to `e`. Each arm
meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the word reversed has as many |
| P3 | the letters renamed the same way throughout, each moved 1 to 4 places on, have as many |
| P4 | at least the number of letters and at most the number of substrings |
| P5 | `j`, which no case uses, put in front adds itself and the prefixes whose counts are all even |
| P6 | the ★ arm's answer |

It takes one fix, from an error: P3's `word.bytes().map(..)` to
`word.bytes().iter().map(..)`, as a `Slice`'s adaptors take an explicit
`.iter()` (`E0236`). All 60,000 checks pass on every arm: `2000 cases:
checksum 934729343, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried. M2 shows why P5 is there: no case uses `j`, so only
P5's `j` in front sees its bit.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the empty prefix not counted, so no substring from the start | P1 2000, P2 1097, P4 572, P5 1332, P6 8000 |
| M2 | ★: the tenth letter's bit never flipped | P5 2000 |
| M3 | map: each parity counted once however often it comes | P1 1301, P2 1004, P6 1301 |
| M4 | map: the substrings with every count even left out | P1 1463, P6 1463 |
| M5 | sorted: each prefix paired with itself | P1 2000, P4 747, P5 2000, P6 2000 |
| M6 | sorted: each pair of parities a bit apart met from both ends | P1 2000, P4 1062, P5 2000, P6 2000 |
| M7 | passes: the pass for every count even left out | P1 1463, P6 1463 |
| M8 | passes: each prefix counted before it is paired, so it pairs with itself | P1 2000, P4 747, P5 2000, P6 2000 |
| M9 | solution: the empty prefix counted twice | P1 2000, P2 1097, P4 351, P5 1332, P6 2000 |
| M10 | solution: a parity paired only with the ones a bit above it | P1 1979, P2 1237, P4 824, P5 1620, P6 1979 |

## Benchmarks

The bench builds 20 words of 10^5 letters from `a` to `j`, the
constraints' most, once, and makes 300 calls of the ★ arm, each call's
word drawn from the checksum so far. Each call is handed the word
itself, not a copy. It checks clean as first written. Every
implementation prints `300 calls: checksum 259398408`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.14 s against Rust's 0.14 s (0.16 s with overflow checks
on), C's 0.13 s and Go's 0.26 s; Python takes 27.2 s.
