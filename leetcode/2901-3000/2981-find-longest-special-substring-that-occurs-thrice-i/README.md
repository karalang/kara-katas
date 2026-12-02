# 2981. Find Longest Special Substring That Occurs Thrice I

You are given a string `s` that consists of lowercase English letters.

A string is called **special** if it is made up of only a single
character. For example, the string `"abc"` is not special, whereas the
strings `"ddd"`, `"zz"`, and `"f"` are special.

Return *the length of the **longest special substring** of* `s` *which
occurs **at least thrice***, *or* `-1` *if no special substring occurs
at least thrice*.

A **substring** is a contiguous **non-empty** sequence of characters
within a string.

```
s = "aaaa"    ->  2
s = "abcdef"  ->  -1
s = "abcaba"  ->  1
```

**Constraints:** `3 <= s.length <= 50`; `s` consists of only lowercase
English letters.

A special substring lies inside one run of a letter, and a run of r
letters holds `r - len + 1` of them at each length `len`.

## Approaches

| file | mechanism |
|---|---|
| `special.kara` ★ | each letter's three longest runs a >= b >= c, kept by insertion as the runs go by: a alone holds `a - 2` three times, a and b together `min(a - 1, b)`, and all three hold `c`. O(n) |
| `special_count.kara` | every special substring counted by its text in a `Map[String, i64]`, from each start extended while the letter holds, and the longest with a count of three or more taken. O(n^2) substrings |
| `special_search.kara` | the runs gathered as (letter, length) pairs, and a binary search on the length, each probe adding `r - len + 1` per run into the letter's count. O(n log n) |
| `special_table.kara` | a 26 by n + 1 table of counts by letter and length, each run adding `r - len + 1` at every length up to its own, read from the longest length down. O(n^2) at worst |
| `special_solution.kara` | a Rust solution as LeetCode's Rust users write it: every special substring counted in a `HashMap<(u8, usize), i32>` by `*cnt.entry(..).or_insert(0) += 1`, and the longest seen three times found by `filter`, `map` and `max`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 50
letters, LeetCode's most, all one letter, and runs of 10, 9 and 8 of
`a` beside seven `xyz`s; then the count with none, the lengths' sum and
a checksum over 20000 random strings of 3 to 50 letters from the first
1, 2, 3 or 26, each letter repeating the one before with a chance of 0
to 9 in 10. `special.py` mirrors the ★ arm and its output is
byte-identical.

```
2 -1 1
48 9
20000 random strings: 763 with none, lengths 211106, checksum 488074572
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: from the longest length down, every substring made of
one letter compared with the substring at every start, and the first
length with one seen three times or more. It draws 2000 random strings
of 3 to 12 letters from the first 1, 2 or 3, each letter repeating the
one before with a chance of 0 to 9 in 10, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the string reversed: the same length |
| P3 | every letter moved one on, a to b, b to c, c to d: the same length |
| P4 | the string three times, joined by a `z` it lacks: its longest run |
| P5 | -1 or from 1 to n - 2 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, lengths 6837: checksum
477329672, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same strings gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the two longest runs credited with the second's full length | P1 111, P6 111 |
| M2 | ★: the third longest run never taken alone | P1 9, P4 2000, P6 9 |
| M3 | ★: the longest run's slot never filled | P1 1566, P6 1566 |
| M4 | count: twice enough | P1 1791, P5 960, P6 1791 |
| M5 | count: each piece cut one letter short | P1 2000, P4 2000, P5 564, P6 2000 |
| M6 | search: each run holding one window too few | P1 1875, P4 2000, P6 1875 |
| M7 | search: twice enough | P1 1791, P5 960, P6 1791 |
| M8 | table: a run's own full length never counted | P1 202, P4 2000, P6 202 |
| M9 | table: each run counted once at every length | P1 1767, P6 1767 |
| M10 | solution: four times asked for | P1 1642, P4 1902, P6 1642 |

## Benchmarks

The bench draws 100000 strings of 50 letters, LeetCode's most, from two
letters, each repeating the one before with a chance of 7 in 10, all
first, then answers each 20 times by the ★ arm in all five languages,
every length folded into the checksum. Every implementation prints
`100000 strings of 50 letters, 20 rounds: checksum 347520342`.

BENCHTAB

## Verification

All five arms print the same output as `special.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three of the four arms of my own and the differential checked clean as
written. The search arm grew its runs with Rust's
`match runs.last_mut() { Some(last) if last.0 == c => last.1 += 1, _ =>
runs.push((c, 1)) }`; Kāra has no `last_mut`, the check said to write
through an index (E0236), and `karac fix` wrote `if runs.len() > 0 and
runs[runs.len() - 1].0 == c { runs[runs.len() - 1].1 += 1; } else {
runs.push((c, 1)); }`, the `else` on one line, which `karac fmt` then
breaks as usual.

LeetCode's Rust template took 15 `karac fix` edits in one run, the
wrapper included: `use std::collections::HashMap;` went and
`HashMap<(u8, usize), i32>` became `Map[(u8, i64), i32]`; `struct
Solution {}` came for the `impl`; `s.as_bytes()` became `s.bytes()`;
`&&` became `and`; `|&(_, c)|` lost its `&`; the `&String` parameter
became `ref String` and the `.clone()` on the call went; `Solution::`
took `.`, and the final `as i64` went. `*cnt.entry((b[i], j - i +
1)).or_insert(0) += 1` and the `cnt.into_iter().filter(..).map(|((_,
l), _)| l as i32).max().unwrap_or(-1)` chain passed as written; `max`
over the counts does not depend on the map's order.
