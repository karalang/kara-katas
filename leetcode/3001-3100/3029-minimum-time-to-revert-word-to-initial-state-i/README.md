# 3029. Minimum Time to Revert Word to Initial State I

You are given a **0-indexed** string `word` and an integer `k`.

At every second, you must perform the following operations:

- Remove the first `k` characters of `word`.
- Add any `k` characters to the end of `word`.

**Note** that you do not necessarily need to add the same characters
that you removed. However, you must perform **both** operations at
every second.

Return *the **minimum** time greater than zero required for* `word`
*to revert to its **initial** state*.

```
word = "abacaba",   k = 3  ->  2
word = "abacaba",   k = 4  ->  1
word = "abcbabcd",  k = 2  ->  4
```

**Constraints:** `1 <= word.length <= 50`; `1 <= k <= word.length`;
`word` consists only of lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `revert.kara` ★ | after t seconds the word's first t * k letters are gone and the rest has moved to the front, with any letters wanted after it; it can be the word again exactly when what is left is the word's own start, or nothing is left. The first such t, the two compared as `Vec[char]` slices. O(n^2 / k) |
| `revert_z.kara` | the Z-function: z[i] is the longest stretch from i that matches the word's start, so the rest after t * k letters is the start exactly when z[t * k] reaches the word's end. O(n) |
| `revert_borders.kara` | borders: the rest is the start exactly when its length is that of a border, a start that is also an end; the prefix function gives the longest, and following it down marks every other in a `Vec[bool]`. O(n) |
| `revert_hash.kara` | rolling hashes of every prefix modulo a large prime, so the rest and the start of its length compare in one step through a closure, and equal hashes are checked letter by letter, so a collision cannot answer. O(n) expected |
| `revert_solution.kara` | a Rust solution as LeetCode's Rust users write it: `k` and `t` as `usize`, and `word.starts_with(&word[t * k..])` asked of the string itself in a `while`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 50
letters, LeetCode's longest, all one letter, two letters taking turns,
and five repeating with k = 3; then the total time and a checksum over
20000 random words of 1 to 50 letters drawn from 1, 2 or 26, and k
from 1 to the word's length. `revert.py` mirrors the ★ arm and its
output is byte-identical.

```
2 1 4
1 2 5
20000 random words: total time 59137, checksum 287712701
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the word simulated second by second, its first k
letters removed and k letters added at the end that may be any letter,
written `'?'`, until every letter is either `'?'` or the word's own
letter at that place. It draws 2000 random words of 1 to 12 letters
drawn from 1, 2 or 3, and k from 1 to the word's length, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every letter renamed to the next, c to a: the same answer |
| P3 | k as long as the word: 1 |
| P4 | 1 <= the answer <= n / k rounded up |
| P5 | the answer works, the rest after t * k letters is the word's start, and no sooner second does |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 words, total time 3910: checksum
684122758, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same words gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last letter left out of the comparison | P1 416, P5 416, P6 416 |
| M2 | ★: the seconds counted two at a time | P1 632, P4 579, P5 632, P6 632 |
| M3 | z: a value inside the box copied without its bound | P1 137, P5 137, P6 137 |
| M4 | z: a match one letter short of the end enough | P1 416, P5 416, P6 416 |
| M5 | borders: only the longest border marked | P1 416, P5 416, P6 416 |
| M6 | borders: the prefix function falling straight to 0 | P1 5, P5 5, P6 5 |
| M7 | hash: the rest compared with the word from its second letter | P1 179, P5 179, P6 179 |
| M8 | hash: each prefix's hash a plain sum of its letters | P1 753, P5 753, P6 753 |
| M9 | solution: a single letter left over taken as a return | P1 313, P5 313, P6 313 |
| M10 | solution: the seconds counted from 0 | P1 2000, P3 2000, P4 2000, P5 2000, P6 2000 |

## Benchmarks

The bench draws 200000 words of 50 letters, LeetCode's longest, from a
and b, with k from 1 to 5, all first, then answers each 10 times by
the ★ arm in all five languages, every answer folded into the
checksum. Each twin copies the letters out of the string before
comparing, as the ★ collects them; C compares with `memcmp`, Go with
`slices.Equal` over runes. Every implementation prints `200000 words
of 50 letters, 10 rounds: checksum 510986984`.

BENCHTAB

## Verification

All five arms print the same output as `revert.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three arms of my own checked clean as written: `Vec[char]` slices
compared with `!=`, a closure over two prefix tables in the hash arm,
and `const` modulus and base. The Z arm opened with Rust's `let (mut
left, mut right) = (0, 0)`; the check refused each `mut` inside the
pattern (E0001) and `karac fix` rewrote it to `let mut (left, right)`.
The harness's `"a".repeat(50)` and a `String` collected from `char`s
passed as written.

LeetCode's Rust template took 8 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `k as
usize` became `k as i64`; `&&` and `!` became `and` and `not`;
`&word[t * k..]` lost its `&`, as `starts_with` takes the slice as it
is; the `&str` parameter became `Str`, `Solution::` took `.` and the
final `as i64` went. `word.len()`, `starts_with` and `t as i32` passed
as written.
