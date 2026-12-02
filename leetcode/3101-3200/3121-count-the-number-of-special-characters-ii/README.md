# 3121. Count the Number of Special Characters II

You are given a string `word`. A letter `c` is called **special** if
it appears both in lowercase and uppercase in `word`, and every
lowercase occurrence of `c` appears before the first uppercase
occurrence of `c`. Return the number of special letters in `word`.

```
word = "aaAbcBC"  ->  3
word = "abc"      ->  0
word = "AbBCab"   ->  0
```

**Constraints:** `1 <= word.length <= 2 * 10^5`; `word` consists of
only lowercase and uppercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `special.kara` ★ | two `[none; 26]` tables: the last place each letter is seen in lower case and the first in upper case; special when both are seen and the lower-case place comes first. O(n) |
| `special_state.kara` | one pass with an `enum` state per letter (unseen, lower, special, spoiled), moved on by a `match` over the state and the case. O(n) |
| `special_mask.kara` | three bit masks over the word's bytes: lower case seen, upper case seen, and spoiled (lower case after its upper case); the count of ones in `lower & upper & ~spoiled`. O(n) |
| `special_find.kara` | no tables: for each of the 26 letters, `rfind` of the lower case and `find` of the upper case compared. O(26 n) |
| `special_solution.kara` | a Rust solution as LeetCode's Rust users write it: `[-1i32; 26]` arrays of the last lower-case and first upper-case place over `word.bytes()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a word of
100000 letters, 50000 lower case over the whole alphabet then 50000
upper case over its first half; then 20000 random words of 1 to 50
letters over the first 1 to 26 letters, upper case with a chance of 0
to 10 in 10, the special letters summed and a checksum. `special.py`
mirrors the ★ arm, and its output is byte-identical.

```
3 0 0
13
20000 random words: special sum 14880, checksum 314270989
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a letter is special when it is in the word in both
cases and every pair of a lower-case place and an upper-case place of
it has the lower-case place first; every pair of places is looked at.
It draws 2000 random words of 1 to 20 letters over the first 1 to 8
letters of the alphabet, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the word followed by its lower-case copy: none is special |
| P3 | no fewer than none, nor more than half the letters, nor more than 26 |
| P4 | the lower-case letters moved in front of the upper-case ones: every letter in both cases is special |
| P5 | the word read backwards with every case swapped: the same count |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 words, special sum 581: checksum
154737461, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same words, every pair of
places for each letter, gives the same sum and checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last upper-case place kept, not the first | P1 476, P5 574, P6 476 |
| M2 | ★: a letter seen only in upper case counted | P1 1035, P3 185, P4 1035, P5 1527, P6 1035 |
| M3 | state: lower case after a special letter does not spoil it | P1 409, P2 778, P5 574, P6 409 |
| M4 | state: upper case first leaves a letter unseen | P1 303, P5 489, P6 303 |
| M5 | mask: a letter never spoiled | P1 1007, P2 1646, P6 1007 |
| M6 | mask: the upper-case mask taken for the lower | P1 1035, P3 185, P4 1035, P5 1527, P6 1035 |
| M7 | find: the first lower-case place looked at, not the last | P1 409, P2 778, P5 574, P6 409 |
| M8 | find: a lower-case place right after the upper-case one allowed | P1 146, P2 52, P6 146 |
| M9 | solution: the first upper-case place overwritten by later ones | P1 476, P5 574, P6 476 |
| M10 | solution: the order of places never compared | P1 1007, P2 1646, P6 1007 |

## Benchmarks

The bench runs the ★ arm on 20 words of 200000 letters, built first,
over the first 26 down to 7 letters, the first half lower case but for
0 to 3 in 1000 letters and the second half upper case but for as few,
counted 10 rounds over, in all five languages, every answer folded
into the checksum. Every implementation prints `20 words of 200000
letters, 10 rounds: checksum 339962260`.

BENCHTAB

## Verification

All five arms print the same output as `special.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The state arm first matched on `(state[at], lower)` with a plain
`enum Seen`; `karac check` refuses moving the element out of the
`Vec` with E0515 and says the fields are all `Copy`, and `karac fix`
added `#[derive(Copy, Clone)]` to the enum. The mask arm first wrote
the complement as `!spoiled`; `karac check` says `!` is not Kāra's and
names `~` for an integer, with E0001, and `karac fix` made it
`~spoiled`. The harness was carried over from kata 3120 with its
`char.try_from(..).ok().unwrap()`. The ★ and find arms and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 8 fixes; a second run found nothing left. `struct
Solution {}` was added; `word.bytes().enumerate()` became
`word.bytes().iter().enumerate()`; the two `&&` became `and`; and in
the glue `&String` became `ref String`, `Solution::` became
`Solution.`, and the `.clone()` of the word and the `as i64` on the
result were dropped. The `[-1i32; 26]` arrays, the `as usize` indexes
and the `i as i32` places were kept as written.
