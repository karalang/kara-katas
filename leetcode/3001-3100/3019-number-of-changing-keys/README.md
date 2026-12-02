# 3019. Number of Changing Keys

You are given a **0-indexed** string `s` typed by a user. Changing a
key is defined as using a key different from the last used key. For
example, `s = "ab"` has a change of a key while `s = "bBBb"` does not
have any.

Return *the number of times the user had to change the key.*

**Note:** Modifiers like `shift` or `caps lock` won't be counted in
changing the key that is if a user typed the letter `'a'` and then the
letter `'A'` then it will not be considered as a changing of key.

```
s = "aAbBcC"    ->  2
s = "AaAaAaaA"  ->  0
```

**Constraints:** `1 <= s.length <= 100`; `s` consists of only upper
case and lower case English letters.

## Approaches

| file | mechanism |
|---|---|
| `keys.kara` ★ | case does not change the key, so the string lowered once with `to_lowercase`, and the neighbours that differ counted with `windows(2)` over its bytes. O(n) |
| `keys_zip.kara` | each letter lowered with `to_ascii_lowercase` into a `Vec[char]`, zipped with itself one along by `skip(1)`, and the pairs that differ counted. O(n) |
| `keys_last.kara` | typing it out: the last key pressed kept as an `Option[char]`, `None` before the first letter, and a change counted whenever a letter needs another key. O(n) |
| `keys_bit.kara` | in ASCII a letter's two cases differ only in the bit 32, so a byte or'd with 32 names its key; neighbours compared on that by index. O(n) |
| `keys_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s.as_bytes().windows(2)`, both bytes lowered by `to_ascii_lowercase` in the `filter`, and `count() as i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100
letters, LeetCode's most, `"aB"` over and over, and `z` in both cases
throughout; then the changes' sum and a checksum over 20000 random
strings of 1 to 100 letters from the first 2, 3 or 26, each either
case. `keys.py` mirrors the ★ arm and its output is byte-identical.

```
2 0
99 0
20000 random strings: 697326 changes, checksum 187227449
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a keyboard of 26 keys, each letter's key found by
looking it up in the lower-case and the upper-case alphabet, and a
change counted at every letter typed on another key than the one
before. It draws 2000 random strings of 1 to 12 letters from the first
2, 3 or 26, each either case, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the string reversed: the same changes |
| P3 | every letter's case flipped: the same changes |
| P4 | the string typed twice: twice the changes, and one more when its last letter and its first need different keys |
| P5 | 0 <= the changes <= n - 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, changes 7882: checksum
112525139, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same strings gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the string not lowered | P1 897, P4 278, P6 897 |
| M2 | ★: neighbours that match counted instead | P1 1695, P4 2000, P6 1695 |
| M3 | zip: the string zipped with itself | P1 1736, P4 1281, P6 1736 |
| M4 | zip: only the first letter lowered | P1 908, P2 423, P3 531, P4 528, P6 908 |
| M5 | last: the last key never moved on | P1 983, P2 647, P4 1281, P6 983 |
| M6 | last: a change counted before the first letter too | P1 2000, P4 2000, P5 817, P6 2000 |
| M7 | bit: the case bit taken as 16 | P1 934, P4 286, P6 934 |
| M8 | bit: the first pair never compared | P1 1311, P2 532, P4 1311, P6 1311 |
| M9 | solution: only the left byte lowered | P1 883, P2 687, P3 968, P4 357, P6 883 |
| M10 | solution: pairs two apart compared | P1 1370, P4 1329, P6 1370 |

## Benchmarks

The bench draws 100000 strings of 100 letters, LeetCode's most, from
`a`, `b`, `c` in either case, all first, then answers each 10 times by
the ★ arm in all five languages, every answer folded into the
checksum. Every implementation prints `100000 strings of 100 letters,
10 rounds: checksum 212389940`. Each answer lowers a copy of its
string, as the ★ arm does, in every language.

BENCHTAB

## Verification

All five arms print the same output as `keys.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written:
`s.to_lowercase().bytes().windows(2).into_iter()`, which took the
`.into_iter()` an adaptor on a `Vec` needs from the start;
`keys.iter().zip(keys.iter().skip(1)).filter(|(a, b)| a != b)`; `if let
Some(prev) = last` on an `Option[char]`; and `b[i] | 32 != b[i - 1] |
32`, where `|` binds tighter than `!=` as in Rust. The differential's
case flip, `if ch.is_ascii_lowercase() { ch.to_ascii_uppercase() } else
{ .. }` inside a `map`, also passed as written.

LeetCode's Rust template took 7 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`s.as_bytes()` became `s.bytes()`, and the `windows(2)` on it took
`.into_iter()`; the `&String` parameter became `ref String`, the
`s.clone()` went, `Solution::` took `.`, and the final `as i64` went.
`w[0].to_ascii_lowercase()` on a `u8` and `count() as i32` passed as
written.
