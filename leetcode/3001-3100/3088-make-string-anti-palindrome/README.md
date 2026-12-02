# 3088. Make String Anti-palindrome

We call a string `s` of **even** length `n` an **anti-palindrome** if for
each index `0 <= i < n`, `s[i] != s[n - i - 1]`.

Given a string `s`, your task is to make `s` an **anti-palindrome** by
doing **any** number of operations (including zero).

In one operation, you can select two characters from `s` and swap them.

Return *the resulting string. If multiple strings meet the conditions,
return the lexicographically smallest one. If it can't be made into an
anti-palindrome, return* `"-1"`*.*

```
s = "abca"  ->  "aabc"
s = "abba"  ->  "aabb"
s = "cccd"  ->  "-1"
```

**Constraints:** `2 <= s.length <= 10^5`; `s.length % 2 == 0`; `s`
consists only of lowercase English letters.

## Approaches

Swaps reach every arrangement, so the answer is the smallest
arrangement in which no place faces its own letter. Its first half is
the smallest half of the letters, sorted, and the second half the rest
sorted, except where the middle letter would face itself: the middle
letter's copies just before the middle face the second half's first
places, which take the next letters past the middle letter's run
instead, the run moving up behind them. When the half runs out of
places for that, one letter fills more than half and there is no
answer.

| file | mechanism |
|---|---|
| `anti.kara` ★ | the letters sorted; a pointer past the middle letter's run, and each place from the middle on that faces its own letter swapped with it. O(n log n) |
| `anti_rotate.kara` | the letters sorted; the middle letter's a copies from the middle on and b before it found by `take_while`, and the second half's first a + b letters rotated left by a with `rotate_left`. O(n log n) |
| `anti_greedy.kara` | greedy with Hall's condition: the letters counted, the first half the smallest in order, and each place of the second half the smallest letter that differs from the one it faces and leaves every letter no more copies than the open places it may take. O(26^2 n) |
| `anti_bytes.kara` | the letters counted into `[0; 26]`, no answer when one fills more than half, the sorted bytes written back from the counts, and the places facing the middle letter's copies, found from the counts, swapped past its run. O(n) |
| `anti_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s.into_bytes()` sorted with `sort_unstable`, two pointers from the middle, `cs.swap(i, j)` while a place faces its own letter, and `String::from_utf8`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 40000
c's, 30000 b's and 30000 a's by the answer's length and a digest of
it, and 50001 z's with 49999 y's; then 20000 random strings of 2 to 30
letters from a to b, c or z, how many have no answer and a checksum of
the answers' digests. `anti.py` mirrors the ★ arm, and its output is
byte-identical.

```
aabc aabb -1
100000 999962344 -1
20000 random strings: 6319 with no answer, checksum 648000603
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every arrangement of the letters walked in
lexicographic order by next permutation, the first whose every place
differs from its mirror taken, `"-1"` when none does. It draws 2000
random strings of 2 to 8 letters from a to b, c or z, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | an answer uses s's letters and differs from its mirror at every place; `"-1"` exactly when one letter fills more than half |
| P3 | s reversed: the same answer |
| P4 | an answer's first half is s's smallest half, sorted |
| P5 | the answer fed back in: the same answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, 666 with no answer: checksum
188598650, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same strings, the first of
the sorted `itertools.permutations` with no place facing its own
letter, gives the same count and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M6 replaces "the places facing a letter not
taken off its room" (Hall's check reduced to the open places), which is
equivalent: the second half's first places face the middle letter and
every letter left is that letter or larger, so the smallest other letter
always fits, and every later place faces a smaller letter than any left.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: j left at the middle, not moved past its run | P1 846, P2 846, P6 846 |
| M2 | ★: the swap left out | P1 394, P2 394, P6 394 |
| M3 | rotate: rotated by the copies before the middle | P1 81, P2 81, P6 81 |
| M4 | rotate: no answer when the half is exactly full | P1 88, P2 88, P6 88 |
| M5 | greedy: a letter allowed to face itself | P1 709, P2 709, P6 709 |
| M6 | greedy: the largest letter that fits taken | P1 628, P6 628 |
| M7 | bytes: no answer when a letter fills exactly half | P1 796, P2 796, P6 796 |
| M8 | bytes: every swap with the first place past the run | P1 46, P2 46, P6 46 |
| M9 | solution: each place compared one place off its mirror | P1 1334, P2 707, P6 1334 |
| M10 | solution: the bytes sorted largest first | P1 1334, P4 1334, P6 1334 |

## Benchmarks

The bench builds 50 random strings of 200000 letters from a to c, all
first (the b's before the middle face the second half, so every answer
swaps about a sixth of its letters), then answers each once by the ★
arm in all five languages, every answer's bytes folded into the
checksum. C sorts with `qsort`. Every implementation prints `50 strings
of 200000 letters: checksum 128315113`.

BENCHTAB

## Verification

All five arms print the same output as `anti.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of our own checked clean as written. The harness first
folded each byte as `b as i64`, and `karac check` warned that the cast
is unnecessary (lossless_cast: `u8` widens to `i64` implicitly), so it
adds `b` as it is.

LeetCode's Rust template took 12 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `s.into_bytes()` became
`s.bytes().to_vec()` and `sort_unstable` became `sort`; `let (mut i,
mut j) = (m, m)` became `let mut (i, j) = (m, m)`; `&&` became `and`;
`String::from_utf8` became `String.from_utf8`; `&String` became `ref
String`, `Solution::` became `Solution.`, and the glue's `s.clone()`
was dropped.
