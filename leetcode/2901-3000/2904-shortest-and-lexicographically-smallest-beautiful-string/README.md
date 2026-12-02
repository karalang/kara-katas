# 2904. Shortest and Lexicographically Smallest Beautiful String

You are given a binary string `s` and a positive integer `k`.

A substring of `s` is **beautiful** if the number of `1`'s in it is
exactly `k`.

Let `len` be the length of the **shortest** beautiful substring.

Return *the lexicographically **smallest** beautiful substring of string
`s` with length equal to `len`. If `s` doesn't contain a beautiful
substring, return an **empty** string.*

A string `a` is lexicographically **larger** than a string `b` (of the
same length) if in the first position where `a` and `b` differ, `a` has
a character strictly larger than the corresponding character in `b`.

```
s = "100011001", k = 3  ->  "11001"
s = "1011",      k = 2  ->  "11"
s = "000",       k = 1  ->  ""
```

**Constraints:** `1 <= s.length <= 100`; `1 <= k <= s.length`.

## Approaches

| file | mechanism |
|---|---|
| `beautiful.kara` ★ | a shortest beautiful substring starts and ends on a one, so it is the span from some one to the one k - 1 ones later: the ones' positions by `char_indices`, every such span taken, the shortest kept and the smallest by `<` among equals. O(n²) at most |
| `beautiful_all.kara` | every substring by its two ends, the ones counted over `bytes()` as the end moves right; the best kept as a pair of ends and compared as `Str` views, copied once at the end. O(n³) with the comparisons |
| `beautiful_window.kara` | two pointers over a `Vec[char]`: the left end moves on while the window holds more than k ones or starts with a zero, so a window with exactly k ones is tight. O(n²) with the comparisons |
| `beautiful_lengths.kara` | the lengths tried from k upwards, each by every window of that length with its ones counted from a prefix sum, the windows kept as `Str` views; the first length with any is the shortest, and `min` over its windows the answer. O(n²) |
| `beautiful_solution.kara` | a Rust solution as LeetCode's Rust users write it: from each start, the ones counted over `as_bytes()` until there are k, that substring built by `String::from_utf8(..).unwrap()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The ★ arm was checked first in Python against every substring of 20000
random strings of up to 14 characters, before any arm was written.

Every arm prints the same 3 lines: LeetCode's three examples, in
brackets so the empty answer shows; 100 characters, LeetCode's most,
all ones with k = 100 and a one every seventh place with k = 14, as the
lengths and the second answer; then 20000 random cases of 1 to 100
characters, each a one with a chance drawn per case and k from 1 to the
length, as the number of empty answers, a total of the lengths and a
checksum over the answers. `beautiful.py` mirrors the ★ arm and its
output is byte-identical.

```
[11001] [11] []
100 92 10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001
20000 random cases: 9917 empty, lengths total 233278, checksum 530720659
```

**`beautiful_lengths.kara` checks clean and does not run.** Its windows
are `Str` views of `s` taken in a `map` closure after a `filter`, and
every lane stops in the MIR borrow check of the library's
`IterMap.next`: "the result borrows (*_1).1, which the receiver owns".
The closure only lends `s`; that is kara `B-2026-12-02-206`. The arm
keeps the views, the natural form. Its logic was checked by a copy made
only for that, with `.to_string()` on each window, which prints the
same output as the other arms; the differential below fails to build
for the same reason, and its results here are from the same kind of
copy.

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring listed, those with exactly k ones kept,
the shortest of them, and the smallest of those. It draws 2000 random
cases of 1 to 12 characters, then 50 of up to 100, each a one with a
chance drawn per case and k from 1 to the length, all before any arm
answers; the literal reading is asked only of the first 2000.

| | property |
|---|---|
| P1 | up to 12 characters, the answer is the literal reading's |
| P2 | the answer is a substring with exactly k ones, or empty when the string has fewer than k |
| P3 | the answer starts and ends with a one |
| P4 | zeros added at both ends: the same answer |
| P5 | the string reversed: an answer of the same length |
| P6 | each arm agrees with at least three of the other four |

With the lengths arm's windows copied, the differential prints `2050
cases, lengths total 3868: checksum 930404837, 61500 checks over 5 arms:
0 failures` under every lane in Verification, and a Python search over
the same cases gives the same checksum. On a failure it prints the
first ten and then the count by property. As committed, it stops in the
borrow check above.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. They ran on the differential's copy with the
lengths arm's windows copied, since the committed differential does not
build (B-2026-12-02-206).

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the span one short | P1 975, P2 1005, P3 88, P6 1005 |
| M2 | ★: the largest span of the shortest kept | P1 54, P6 66 |
| M3 | all: the count never reset per start | P1 921, P2 668, P3 658, P4 1427, P5 904, P6 964 |
| M4 | all: a longer substring may replace a shorter | P1 107, P5 176, P6 123 |
| M5 | window: leading zeros kept in the window | P1 199, P3 197, P4 451, P5 251, P6 208 |
| M6 | window: a window taken with k - 1 ones | P1 1353, P2 1383, P3 267, P4 264, P5 286, P6 1383 |
| M7 | lengths: the lengths tried from k + 1 | P1 765, P2 363, P3 377, P4 460, P6 774 |
| M8 | lengths: the largest window of the length taken | P1 54, P6 66 |
| M9 | solution: each start's own character never counted | P1 975, P2 571, P3 434, P4 587, P5 181, P6 1005 |
| M10 | solution: a longer substring may replace a shorter | P1 470, P3 441, P4 947, P5 308, P6 494 |

## Benchmarks

The bench draws 100000 strings of 100 characters, LeetCode's most, each
a one with a chance drawn per string and k from 1 to 20, all first, then
answers each 10 times by the ★ arm in all five languages, every span
copied as `to_string` copies it: a `malloc` in C and a copy through a
byte slice in Go. Every implementation prints `100000 strings of 100, 10
rounds: lengths total 16040280, checksum 639162775`.

BENCHTAB

## Verification

The four arms that build print the same output as `beautiful.py` under
`karac __mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output for
them and the bench, and the differential's copy with the windows
copied prints its line identically under all five. `karac check`
reports nothing on any of the five or the differential, and `karac fix` has nothing left to change. Checked
at kara `097fbffdf`.

## Writing it

The all-substrings arm first read each character with `s.byte_at(j)`.
Kāra has no `byte_at`; the check said the byte at an index is
`.bytes()[i]` and `char_at(i)` the character, and its fix wrote
`s.bytes()[j]`. The lengths arm checked clean and stops in the MIR
borrow check, as above. The other arms checked clean as written.

LeetCode's Rust template took 8 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `as_bytes()`
became `bytes()`; `||` and `&&` became `or` and `and`; and
`String::new`, `String::from_utf8` and `Solution::` took `.`.
