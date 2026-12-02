# 1941. Check if All Characters Have Equal Number of Occurrences

Given a string `s`, return `true` if `s` is a good string, or `false`
otherwise. A string `s` is good if all the characters that appear in `s`
have the same number of occurrences (i.e., the same frequency).

```
s = "abacbc"  ->  true
s = "aaabb"   ->  false
```

**Constraints:** `1 <= s.length <= 1000`; `s` consists of lowercase
English letters.

The arms are `fn are_occurrences_equal(s: String) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `are_occurrences_equal.kara` ★ | each letter counted in an array of 26, and every count that is not zero the same as the first such. O(n) |
| `are_occurrences_equal_map.kara` | each character counted in a `Map[char, i64]`, and the counts gathered in a `Set`, which holds one count when they are all equal. O(n) |
| `are_occurrences_equal_sort.kara` | the characters sorted, so each letter's occurrences are one run, and every run as long as the first. O(n log n) |
| `are_occurrences_equal_count.kara` | the first character's count, and every character counted again with `filter` and `count` against it. O(n^2) |
| `are_occurrences_equal_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `HashMap` filled through `entry(c).or_insert(0)`, and `values().all` against the first value), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`true
false`); five edges, one letter, two letters once each, one letter once
and one twice, three letters three times each interleaved, and one
letter four times (`true true false true true`); the constraints' most,
1000 letters all `a`, the alphabet 38 times over in a shuffled order,
988 letters, and the same with one letter changed (`the most: true true
false`); and 3000 random cases of 1 to 12 letters from the first 1 to 4
(`3000 random cases: 1391 equal, checksum 468748419`).
`are_occurrences_equal.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, every two characters of the
string compared by how many times each occurs, agrees with it on every
case. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the map, sort and count arms check clean as first
written. The ★ arm indexed its counts with `(b - b'a') as i64`; check
warns the cast unnecessary, as a `u8` widens to `i64` without one, and
`karac fix` drops it, 1 fix. The harness built its letters as `'a' as u8
+ ..`; check refuses the cast with E_CHAR_AS_NARROW_INT, as a `char`'s
range does not fit in 8 bits, and `karac fix` writes the byte literal
`b'a'`, 2 fixes. The Rust solution takes 5 fixes by `karac fix`'s count,
and its diff is: `use std::collections::HashMap;` replaced by `struct
Solution {}`; `HashMap::new()` to `Map.new()`; and `|&v|` to `|v|`. Its
`*map.entry(c).or_insert(0) += 1` and `*map.values().next().unwrap()`
stay as written. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every two characters of the string compared by how many times
each occurs in it. It runs 2000 random cases drawn as the harness's
random ones are, each with a shuffle of the alphabet. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the string reversed gives the same answer |
| P3 | every letter renamed by the shuffle gives the same answer |
| P4 | the string twice over gives the same answer |
| P5 | a good string with one more of its first letter is good exactly when that letter is its only one |
| P6 | the ★ arm's answer |

As first written, check refused its renaming, `s.bytes().map(..)`, with
E0236, as `bytes()` gives a slice and an iterator adaptor needs
`.iter()` first; `karac fix` adds it, 1 fix. All 60,000 checks pass on
every arm: `2000 cases: checksum 20509207, 60000 checks over 5 arms: 0
failures`, under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`. Python, over the same cases, gives the same
checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: only a count below the first refused | P1 340, P3 409, P5 413, P6 1360 |
| M2 | ★: every count compared with 1, not the first | P1 204, P3 114, P4 227, P5 134, P6 816 |
| M3 | map: up to two distinct counts allowed | P1 755, P5 827, P6 755 |
| M4 | map: every character counted once | P1 1081, P5 1286, P6 1081 |
| M5 | sort: only a run longer than the first refused | P1 501, P3 506, P5 566, P6 501 |
| M6 | sort: each run after the first counted from one | P1 345, P3 126, P4 140, P6 345 |
| M7 | count: `any` in place of `all` | P1 1081, P5 1286, P6 1081 |
| M8 | count: the first character's count taken as the count of the others | P1 774, P6 774 |
| M9 | solution: every character counted once | P1 1081, P5 1286, P6 1081 |
| M10 | solution: every count compared with 1 | P1 637, P4 282, P5 168, P6 637 |

## Benchmarks

The bench builds ten strings of up to 1000 letters once, the even ones
each of `k` letters `1000 / k` times over in a shuffled order and each
odd one the string before it with one letter changed, and makes 10^5
calls of the ★ arm, each on the string the checksum so far picks. Every
implementation counts into an array of 26; Python walks the string's
bytes. Every implementation prints `100000 calls: checksum 521882923`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.11 s against Rust's 0.11 s (0.10 s with overflow checks
on), C's 0.08 s and Go's 0.10 s; Python takes 3.8 s.
