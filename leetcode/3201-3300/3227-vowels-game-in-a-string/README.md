# 3227. Vowels Game in a String

Alice and Bob are playing a game on a string `s`. Alice and Bob take
turns, with **Alice** starting first. On Alice's turn, she has to
remove any **non-empty** substring from `s` that contains an **odd**
number of vowels. On Bob's turn, he has to remove any **non-empty**
substring from `s` that contains an **even** number of vowels. The
first player who cannot make a move on their turn loses the game. Both
play **optimally**. Return `true` if Alice wins the game, and `false`
otherwise. The English vowels are `a`, `e`, `i`, `o` and `u`.

```
s = "leetcoder"  ->  true
s = "bcbbbcb"    ->  false
```

**Constraints:** `1 <= s.length <= 10^5`, `s` consists only of
lowercase English letters.

## Approaches

Alice wins exactly when `s` has a vowel. With none she cannot move.
With an odd count she removes the whole string. With an even count she
removes everything but the last vowel, and whatever Bob then removes
leaves that vowel, which she takes with all that is left.

| file | mechanism |
|---|---|
| `vowels.kara` ★ | `s.chars().any(...)` asking `"aeiou".contains(c.to_string())`. O(n) |
| `vowels_count.kara` | the vowels counted with a `match` on `'a' \| 'e' \| 'i' \| 'o' \| 'u'`; Alice wins when the count is not zero. O(n) |
| `vowels_bytes.kara` | `s.bytes()` scanned for the first of the five byte values, returning as soon as one is found. O(n) |
| `vowels_set.kara` | the string's letters gathered into a `Set[char]` and asked whether any is in the set of vowels; only membership is asked, so the order of the sets does not matter. O(n) |
| `vowels_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s.chars().any(\|c\| "aeiou".contains(c))`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (one vowel, one consonant, a word with only `y`, and a vowel at the
very end); 100000 letters, the constraints' most (all consonants,
consonants with one vowel last, and letters a vowel one time in 1000);
then 3000 random strings of 1 to 30 letters, a vowel one time in 2 to
40, folded into a checksum. `vowels.py` mirrors the ★ arm, and its
output is byte-identical.

```
[true, false, true, false, false, true]
[false, true, true]
3000 random strings: Alice wins 1555, checksum 579153107
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the game is played out in full, Alice removing any
non-empty substring with an odd number of vowels and Bob any with an
even number, and the player to move wins when some removal leaves the
other without a winning move. Each position is remembered in a `Map`,
looked up and never walked. It draws 2000 random strings of 1 to 7
letters from `a`, `e`, `b` and `c`, all before any arm answers.

| | property |
|---|---|
| P1 | the winner is the literal reading's |
| P2 | the string reversed: the same winner |
| P3 | every vowel made `a` and every consonant `b`: the same winner |
| P4 | a `z` added at the end: the same winner |
| P5 | a `u` added at the end: Alice wins |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, Alice wins 1738: checksum
194576811, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings, playing the game
out with `functools.lru_cache`, gives the same count and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: u left out of the vowels | P5 262 |
| M2 | ★: every letter asked to be a vowel | P1 1436, P4 302, P5 1698, P6 1436 |
| M3 | count: u left out of the match | P5 262 |
| M4 | count: one vowel not enough | P1 554, P5 262, P6 554 |
| M5 | bytes: b taken for a | P1 343, P3 395, P6 343 |
| M6 | bytes: every second byte skipped | P1 228, P2 296, P5 263, P6 228 |
| M7 | set: e left out of the vowel set | P1 489, P3 489, P6 489 |
| M8 | set: every letter asked to be a vowel | P1 1436, P4 302, P5 1698, P6 1436 |
| M9 | solution: the first letter skipped | P1 291, P2 256, P6 291 |
| M10 | solution: b counted as a vowel | P1 170, P3 92, P6 170 |

## Benchmarks

The bench runs the ★ arm on 20 strings of 100000 letters, the
constraints' most, all consonants but for one vowel at a random place
in half of them, all drawn before any is answered, each answered 100
rounds over, in all five languages. Every implementation prints `20
strings of 100000 letters, 100 rounds: Alice wins 1100, checksum
782387124`.

BENCHTAB

## Verification

All five arms print the same output as `vowels.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm was first written `"aeiou".contains(c)`, as in Rust. `karac
check` refused it (E0200: `contains` takes a `Str` pattern, found
`char`) and named the rewrite, `c.to_string()`, which `karac fix`
applies; the arm takes it. That is the documented signature, `fn
contains(self, pat: Str) -> bool` in `docs/library/strings.md`. The
other three arms checked clean: a `match` on five `char` alternatives
with an empty `_ => {}` arm, `s.bytes()` indexed in a `while` loop, and
two `Set[char]` built with `collect`.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 5 fixes; a second run found nothing left. `struct Solution {}`
was added; `"aeiou".contains(c)` became
`"aeiou".contains(c.to_string())`; and in the glue `&String` became `ref
String`, `Solution::` became `Solution.` and the `s.clone()` passed to
the `String` parameter became `s`.
