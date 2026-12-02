# 3031. Minimum Time to Revert Word to Initial State II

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

**Constraints:** `1 <= word.length <= 10^6`; `1 <= k <= word.length`;
`word` consists only of lowercase English letters.

The same question as 3029 with words up to 10^6 letters, so 3029's ★,
which compares the rest with the start afresh for each t, is gone: on
10^6 a's ending in b with k = 1 it would take about 5 * 10^11 steps.

## Approaches

| file | mechanism |
|---|---|
| `time.kara` ★ | borders: after t seconds the rest of the word after t * k letters has moved to the front, and it can be the word again exactly when that rest is a border, a start that is also an end, or nothing is left. The prefix function gives the longest border, and following it down marks every other in a `Vec[bool]`. O(n) |
| `time_z.kara` | the Z-function: z[i] is the longest stretch from i that matches the word's start, so the rest after t * k letters is the start exactly when z[t * k] reaches the word's end. O(n) |
| `time_hash.kara` | rolling hashes of every prefix modulo a large prime, so the rest and the start of its length compare in one step through a closure, and equal hashes are checked letter by letter, so a collision cannot answer. O(n) expected |
| `time_wrap.kara` | the same hashes in `u64` arithmetic that wraps, the modulus 2^64, kept with `wrapping_mul`, `wrapping_add` and `wrapping_sub`, and equal hashes checked by comparing the two `Vec[u64]` slices. O(n) expected |
| `time_solution.kara` | a Rust solution as LeetCode's Rust users write it: the Z-function over `word.as_bytes()` with `usize` bounds and an inclusive right edge, then the first t whose z reaches the end, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^6
letters, LeetCode's longest, all one letter, all one letter but the
last, two letters taking turns with k = 3, and random a and b with k =
7; then the total time and a checksum over 20000 random words of 1 to
50 letters drawn from 1, 2 or 26, and k from 1 to the word's length.
`time.py` mirrors the ★ arm and its output is byte-identical.

```
2 1 4
1 1000000 2 131072
20000 random words: total time 58901, checksum 668186721
```

The random word gives 131072 rather than the 142858 seconds that
clear it: the harness's generator takes its letter from bit 16 of a
state that repeats that bit every 2^17 draws, so the word repeats
every 131072 letters, and 131072 * 7 letters in, the rest is the start.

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

The differential prints `2000 words, total time 3720: checksum
803702213, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same words gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a first letter that fails still starting a border | P1 362, P5 362, P6 362 |
| M2 | ★: the borders read from the word less its last letter | P1 503, P5 503, P6 503 |
| M3 | z: a value inside the box let reach one past it | P1 115, P5 115, P6 115 |
| M4 | z: the walk never stopped by a z that reaches the end | P1 810, P5 810, P6 810 |
| M5 | hash: the rest compared with a start one letter shorter | P1 810, P5 810, P6 810 |
| M6 | hash: each power of the base one too large | P1 810, P5 810, P6 810 |
| M7 | wrap: each prefix's hash a plain sum of its letters | P1 810, P5 810, P6 810 |
| M8 | wrap: the start's hash taken off one power too low | P1 810, P5 810, P6 810 |
| M9 | solution: a value inside the box let reach one past it | P1 115, P5 115, P6 115 |
| M10 | solution: a z one letter short of the end enough | P1 365, P5 365, P6 365 |

## Benchmarks

The bench draws 10 words of 10^6 letters, LeetCode's longest, mostly
a with a b one time in 8, with k from 1 to 10, all first, then answers
each 3 times by the ★ arm in all five languages, every answer folded
into the checksum. C runs the prefix function over the string's bytes;
the others over its letters collected first. Every implementation
prints `10 words of 1000000 letters, 3 rounds: checksum 555535748`.

BENCHTAB

## Verification

All five arms print the same output as `time.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The borders, Z and prime-hash arms come from 3029 as they were, the Z
arm already through `karac fix`'s `let mut (left, right)`. The
wrapping arm checked clean as written: `Vec[u64]` collected from `c as
u64`, `wrapping_mul`, `wrapping_add` and `wrapping_sub` on `u64`, and
two `Vec[u64]` slices compared with `==`. The harness's
`"a".repeat(999999)` with `push('b')` passed too.

LeetCode's Rust template took 11 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`word.as_bytes()` became `word.bytes()`; `k as usize` became `k as
i64`; `vec![0; n]` became `Vec.filled(n, 0)`; `let (mut l, mut r)`
became `let mut (l, r)`; `&&` became `and`; the `&str` parameter
became `Str`, `Solution::` took `.` and the final `as i64` went. The
inclusive right edge, `r - i + 1` and `i + z[i] - 1 > r`, with `break`
out of the last `while`, passed as written.
