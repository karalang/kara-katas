# 3104. Find Longest Self-Contained Substring

Given a string `s`, your task is to find the length of the **longest
self-contained** substring of `s`.

A substring `t` of a string `s` is called **self-contained** if `t !=
s` and for every character in `t`, it doesn't exist in the *rest* of
`s`.

Return the length of the *longest self-contained* substring of `s` if
it exists, otherwise, return -1.

```
s = "abba"   ->  2
s = "abab"   ->  -1
s = "abacd"  ->  4
```

**Constraints:** `2 <= s.length <= 5 * 10^4`; `s` consists only of
lowercase English letters.

## Approaches

A self-contained substring holds every occurrence of each of its
letters, so it starts at some letter's first occurrence and ends at
some letter's last; there are at most 26 of each.

| file | mechanism |
|---|---|
| `contained.kara` ★ | from each letter's first occurrence the substring grows right over the bytes, its end pushed out to the last occurrence of every letter it takes in, and dies on a letter first seen before its start; each time it reaches its end it is an answer, unless it is the whole string. O(26 n) |
| `contained_brute.kara` | every proper substring tried against prefix counts of each letter: self-contained when each letter it holds appears in it as often as in the whole. O(26 n^2) |
| `contained_spans.kara` | only the at most 26 x 26 (first occurrence, last occurrence) pairs, from `position` and `rposition`, are tried, each checked letter by letter against prefix counts kept as `Array[i64, 26]`. O(26^3 + 26 n) |
| `contained_back.kara` | the ★ arm's walk mirrored, from each letter's last occurrence leftwards, its start pulled back to each letter's first and the walk dying on a letter seen again after the end; the spans kept in a `Map[char, (i64, i64)]`. O(26 n) |
| `contained_solution.kara` | a Rust solution as LeetCode's Rust users write it: `first` and `last` as `[usize; 26]` from `s.as_bytes()`, then the ★ arm's walk with `j` and `mx`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 600
letters in 12 blocks of 50, block b drawn from the letters 2b and 2b +
1, and the same with the first letter written again at the end; then
20000 random strings of 2 to 30 letters from the first 2 to 6, the
lengths summed and a checksum. `contained.py` mirrors the ★ arm, and
its output is byte-identical.

```
2 -1 4
550 550
20000 random strings: length sum 17665, checksum 280794390
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring t other than s itself taken, and kept
when none of its characters appears in what is left of s with t cut
out; the longest kept, -1 when none is. It draws 2000 random strings of
2 to 10 letters from the first 2 to 5, all before any arm answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | the string reversed: the same length |
| P3 | every letter moved one on in the alphabet: the same length |
| P4 | -1, or between 1 and n - 1 |
| P5 | a `z` written after s: n, s itself now being one |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, length sum 4023: checksum
314645767, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same strings, `in` over what
is left of s for every substring, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a letter first seen just before the start let in | P1 776, P2 485, P6 776 |
| M2 | ★: an answer taken before the end is reached | P1 671, P2 95, P6 671 |
| M3 | brute: one occurrence outside allowed | P1 1269, P6 1269 |
| M4 | brute: the longest proper substrings skipped, not the whole | P1 2000, P4 2000, P5 2000, P6 2000 |
| M5 | spans: the length one short | P1 1269, P6 1269 |
| M6 | spans: spans ending at first occurrences | P1 778, P2 186, P5 1269, P6 778 |
| M7 | back: a letter seen just after the end let in | P1 755, P2 485, P6 755 |
| M8 | back: the start set to the latest letter's first, not the least | P1 1051, P2 517, P6 1051 |
| M9 | solution: a letter from before the start skipped, not ending the walk | P1 734, P2 270, P6 734 |
| M10 | solution: the end set to the latest letter's last, not the furthest | P1 1058, P2 517, P6 1058 |

## Benchmarks

The bench runs the ★ arm on 24 strings of 240001 letters, each 12
blocks as in the harness and string r with a letter of block r % 12
written again at the end, all built first, in all five languages,
every answer folded into the checksum. Every walk from a block's start
runs to the end of the string, so the walks add up to about 6 n per
string. Every implementation prints `24 strings of 240001 letters:
checksum 819269363`.

BENCHTAB

## Verification

All five arms print the same output as `contained.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written.
The harness first built its letters with `('a' as i64 + k) as char`;
`karac check` refused the cast with E_INT_AS_CHAR (not every integer is
a valid `char`), naming `char.try_from`, with no machine fix, and the
harness was written `(b'a' + k as u8) as char` instead, a `u8` cast
being always valid.

LeetCode's Rust template took 12 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `s.as_bytes()` became
`s.bytes()`; `[0usize; 26]` became `[0; 26]` and each `as usize` became
`as i64`; the `&c` pattern became `c`; `&&` became `and`; `ans` was
annotated `i32`; and in the glue `&String` became `ref String`,
`Solution::` became `Solution.`, and the `.clone()` of the argument and
the `as i64` on the `i32` answer were dropped.
