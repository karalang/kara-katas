# 2937. Make Three Strings Equal

You are given three strings: `s1`, `s2`, and `s3`. In one operation you
can choose one of these strings and delete its **rightmost** character.
Note that you **cannot** completely empty a string.

Return the *minimum number of operations* required to make the strings
equal. If it is impossible to make them equal, return `-1`.

```
s1 = "abc", s2 = "abb", s3 = "ab"   ->  2   (cut "abc" and "abb" to "ab")
s1 = "dac", s2 = "bac", s3 = "cbac" ->  -1  (the first letters differ)
```

**Constraints:** `1 <= s1.length, s2.length, s3.length <= 100`; the
strings consist only of lowercase English letters.

Cutting from the right leaves every string a prefix of itself, so the
three can only meet on a common prefix of at least one letter, and the
longest such prefix costs least: the answer is every letter outside it.

## Approaches

| file | mechanism |
|---|---|
| `ops.kara` ★ | the three strings' lent `bytes()` slices walked by one index while they agree; with `common` letters shared the answer is the total length less `3 * common`, and with none, -1. O(n) |
| `ops_zip.kara` | the longest common prefix as one iterator chain: the three `chars()` zipped, `take_while` the letters agree, and `count`. O(n) |
| `ops_shrink.kara` | the operation played out on three `Vec[char]`s: while they differ the longest is cut by `pop`, since a longer string can never equal a shorter one; a string of one letter that must be cut means no way. O(n^2) with the comparisons |
| `ops_prefix.kara` | the candidates tried from the longest down: the first `k` letters of `s1` by `substring`, for `k` from the shortest length to 1, kept when `s2` and `s3` both `starts_with` them. O(n^2) |
| `ops_solution.kara` | a Rust solution as LeetCode's Rust users write it: the three `as_bytes()` destructured from a tuple and walked by one index under `&&`, the answer cast to `i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; three
strings of 100 letters, LeetCode's most, equal and then differing in
the last letter only; then the triples with no way, the operations
summed, and a checksum over 30000 random triples of 1 to 100 letters,
sharing a random prefix and drawn from 1 to 3 letters. `ops.py` mirrors
the ★ arm and its output is byte-identical.

```
2 -1
0 3
30000 random triples: 1372 with no way, 2842135 operations, checksum 204800500
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a breadth-first search over every state the operation
can reach, each state the three lengths kept, an operation cutting a
string of at least two letters, and the answer the fewest operations to
a state whose three kept prefixes are equal, or -1 when the search runs
dry. It draws 1500 random triples of 1 to 8 letters, sharing a random
prefix and drawn from 1 to 3 letters, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the three strings taken in two other orders: the same answer |
| P3 | one letter put in front of all three: the same answer, or every letter of the old strings when there was no way |
| P4 | a different new letter put after each: 3 more, or still no way |
| P5 | the answer is -1 or from 0 to the letters less 3 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1500 triples, 257 with no way: checksum
525947701, 45000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same triples gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the third string not compared | P1 172, P2 329, P4 189, P6 172 |
| M2 | ★: no common letter read as a way | P1 257, P5 257, P6 257 |
| M3 | zip: a letter kept when two of the three agree | P1 329, P2 383, P4 433, P6 329 |
| M4 | zip: the common prefix counted twice, not three times | P1 1243, P3 1500, P5 512, P6 1243 |
| M5 | shrink: a string cut to nothing | P1 257, P5 257, P6 257 |
| M6 | shrink: the third string never the longest | P1 890, P2 580, P3 1147, P4 353, P6 890 |
| M7 | prefix: the shortest length itself not tried | P1 926, P4 926, P6 926 |
| M8 | prefix: the third string not checked | P1 172, P2 329, P4 189, P6 172 |
| M9 | solution: one common letter read as none | P1 769, P3 769, P5 257, P6 769 |
| M10 | solution: one common letter fewer kept | P1 1243, P3 257, P5 512, P6 1243 |

## Benchmarks

The bench draws 20000 triples of 1 to 100 letters of two kinds, each
triple sharing a prefix of all but up to 2 letters of its shortest
string, all first, then answers each 100 times by the ★ arm in all five
languages. Every implementation prints `20000 triples, 100 rounds:
checksum 995106123`.

BENCHTAB

## Verification

All five arms print the same output as `ops.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The ★ arm first collected each string as `let a: Vec[u8] =
s1.bytes().collect();`. The check refused it (E0236): `bytes()` lends a
`Slice[u8]`, and an adaptor on it needs an explicit `.iter()`, which
its fix inserted. A copy was never needed, so the arm keeps the lent
slice, `let a = s1.bytes();`, and indexes it. The other three arms
checked clean as written; the shrink arm compares whole `Vec[char]`s
with `==`, and the prefix arm passes a `substring` straight to
`starts_with`.

LeetCode's Rust template took 8 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; each
`as_bytes()` became `bytes()`, which already lends the bytes; `&&`
became `and`; `Solution::` took `.`, and the `as i64` on the `i32`
result was dropped as a lossless widening. The `as i32` on the
length arithmetic stayed.
