# 3084. Count Substrings Starting and Ending with Given Character

You are given a string `s` and a character `c`. Return *the total
number of substrings of* `s` *that start and end with* `c`*.*

```
s = "abada", c = "a"  ->  6
s = "zzz",   c = "z"  ->  6
```

**Constraints:** `1 <= s.length <= 10^5`; `s` and `c` consist only of
lowercase English letters.

## Approaches

A substring that starts and ends with `c` is fixed by its first and
last places among the m places that hold `c`: m substrings use one
place for both ends, and m (m - 1) / 2 use two different ones, so the
answer is m (m + 1) / 2.

| file | mechanism |
|---|---|
| `substrings.kara` ★ | m by `chars().filter(..).count()`, then m (m + 1) / 2. O(n) |
| `substrings_running.kara` | a running count: each `c` met ends one substring for every `c` met so far, itself included. O(n) |
| `substrings_split.kara` | s split at `c` falls into one piece more than there are c's, so m is `split(..).count() - 1`. O(n) |
| `substrings_fold.kara` | the letters folded into a pair (c's so far, substrings so far), each `c` adding the new count to the total. O(n) |
| `substrings_solution.kara` | a Rust solution as LeetCode's Rust users write it: `chars().filter(\|&ch\| ch == c).count() as i64`, then `cnt * (cnt + 1) / 2`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100000 a's
counted for a and for b; then 20000 random strings of 1 to 40 letters
from a to b, e or z, each asked about a random letter of that range,
the counts summed and a checksum. `substrings.py` mirrors the ★ arm,
and its output is byte-identical.

```
6 6
5000050000 0
20000 random strings: count sum 616238, checksum 70446756
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring `s[i..=j]` written out and counted when
it starts and ends with `c`. It draws 2000 random strings of 1 to 12
letters from a to b, d or z, each asked about a random letter of that
range, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | s reversed: the same count |
| P3 | a `c` appended: the count plus the c's in s plus 1 |
| P4 | a `#` appended: the same count |
| P5 | s written twice: with m c's in s, 2m (2m + 1) / 2 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, count sum 8818: checksum
387119177, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same strings, over every
slice `s[i:j + 1]`, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a place never counted as both ends | P1 1264, P3 2000, P5 1264, P6 1264 |
| M2 | ★: the letters other than c counted | P1 1833, P3 2000, P4 2000, P5 1833, P6 1833 |
| M3 | running: each c adding the count before itself | P1 1264, P3 2000, P5 1264, P6 1264 |
| M4 | running: every letter up to c counted | P1 1282, P3 1282, P4 2000, P5 1282, P6 1282 |
| M5 | split: the pieces counted, not the cuts | P1 2000, P3 2000, P5 2000, P6 2000 |
| M6 | split: m squared | P1 865, P3 1264, P5 1264, P6 865 |
| M7 | fold: each c adding the count before itself | P1 1264, P3 2000, P5 1264, P6 1264 |
| M8 | fold: the count of c's reset by any other letter | P1 697, P3 1069, P5 1187, P6 697 |
| M9 | solution: the first letter never counted | P1 548, P2 598, P3 548, P5 548, P6 548 |
| M10 | solution: the pairs counted in both orders | P1 1264, P3 2000, P5 1264, P6 1264 |

## Benchmarks

The bench builds 20 random strings of 1000000 letters from a to e, all
first, then answers each three times by the ★ arm in all five
languages, each round asking about a different letter, every answer
folded into the checksum. Every implementation prints `20 strings of
1000000 letters, 3 rounds: checksum 712316598`.

BENCHTAB

## Verification

All five arms print the same output as `substrings.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of our own checked clean as written: `count()` gives an
`i64` in Kāra, so m (m + 1) / 2 needs no cast.

LeetCode's Rust template took 6 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; the closure's `|&ch|` became
`|ch|`, since `filter` lends the item; the `as i64` on `count()` was
dropped as redundant; `&String` became `ref String`, `Solution::`
became `Solution.` and the glue's `s.clone()` was dropped.
