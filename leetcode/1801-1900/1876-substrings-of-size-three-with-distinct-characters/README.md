# 1876. Substrings of Size Three with Distinct Characters

A string is good if there are no repeated characters. Given a string
`s`, return the number of good substrings of length three in `s`. Note
that if there are multiple occurrences of the same substring, every
occurrence should be counted. A substring is a contiguous sequence of
characters in a string.

```
s = "xyzzaz"       ->  1
s = "aababcabc"    ->  4
```

**Constraints:** `1 <= s.length <= 100`, `s` consists of lowercase
English letters.

The arms are `fn count_good_substrings(s: String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `count_good_substrings.kara` ★ | every window of three letters from `windows(3)`, good when its three letters differ pairwise. O(n) |
| `count_good_substrings_set.kara` | each window's letters put into a `Set`, good when the set holds three. O(n) |
| `count_good_substrings_counts.kara` | one window slid along the bytes, with a count for each letter in it and a count of the letters in it more than once. O(n) |
| `count_good_substrings_slices.kara` | each substring of three as a `Str` view, good when no letter of it shows up again later in it. O(n) |
| `count_good_substrings_solution.kara` | a Rust solution as LeetCode's Rust users write it (`windows(3)` over `s.as_bytes()`, filtered and counted), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`1 4`); six
edges, one and two letters, three letters good and not, a letter
repeated two apart, and the alphabet (`0 0 1 0 0 24`); the constraints'
most, 100 letters all one letter, the alphabet around and around, and
`xyz` in turn (`the most: 0 98 98`); and 3000 random strings of 1 to 30
letters from the first 2 to 26 (`3000 random strings: 28307 good
substrings, checksum 210140466`). `count_good_substrings.py` mirrors the
★ arm, and its output is byte-identical; Python's `len(set(..)) == 3`
over every substring of three agrees with it on 3000 more random
strings. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm checks clean as first written. The harness was
first written drawing each letter as `('a' as i64 + k) as char`, and
check refused it (`E_INT_AS_CHAR`): Kāra casts only a `u8` to a `char`,
as not every integer is a letter, and names `char.try_from` as the
remedy, with no machine fix. The harness takes `(b'a' + k as u8) as
char`, as other katas do. The Rust solution takes 7 fixes by `karac
fix`'s count, and its diff is: `struct Solution {}` added;
`s.as_bytes()` to `s.bytes()`; `.into_iter()` after `.windows(3)`, as
`windows` gives a `Vec` of views, not an iterator; `&&` to `and` twice;
and in the harness, `Solution::` to `Solution.` and an `as i64` dropped.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every substring tried, and those of length three counted when
no two of their places hold the same letter. It runs 2000 random strings
drawn as the harness draws them. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the string reversed has the same good substrings, reversed |
| P3 | every letter moved one on in the alphabet, `z` to `a`, keeps which letters are equal |
| P4 | at most one good substring for each start, and none once every letter is written twice |
| P5 | the last letter written again adds only a window holding it twice |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 773620819, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the window's two ends never compared | P1 1112, P6 4448 |
| M2 | ★: the first window skipped | P1 1275, P2 572, P6 5100 |
| M3 | set: a window of two letters taken as good | P1 1495, P4 1919, P5 1704, P6 1495 |
| M4 | set: each window's third letter left out of the set | P1 1740, P6 1740 |
| M5 | counts: a letter leaving with two copies still in the window taken as no longer repeated | P1 478, P2 468, P4 1221, P5 330, P6 478 |
| M6 | counts: the first letter left in the window one place too long | P1 1099, P2 1128, P6 1099 |
| M7 | slices: the second letter never looked for in the third place | P1 1156, P2 347, P4 1919, P5 1704, P6 1156 |
| M8 | slices: each substring cut to two letters | P1 1462, P2 347, P4 1919, P5 1704, P6 1462 |
| M9 | solution: the first two letters compared twice, the ends never | P1 1112, P6 1112 |
| M10 | solution: the windows whose first two letters match counted instead | P1 1801, P2 347, P4 1919, P6 1801 |

## Benchmarks

The bench builds 1000 strings of 100 letters once, each from the first 2
to 26 letters as drawn per string, and makes 10^6 calls of the ★ arm,
each call's string drawn from the checksum so far. Each call is handed
the string itself, not a copy. Rust and Go collect the letters into a
vector first, as Kāra does; C reads the bytes in place. It checks clean
as first written. Every implementation prints `1000000 calls: checksum
869426650`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.41 s against Rust's 0.32 s (0.47 s with overflow checks
on), C's 0.17 s and Go's 0.75 s; Python takes 10.1 s.
