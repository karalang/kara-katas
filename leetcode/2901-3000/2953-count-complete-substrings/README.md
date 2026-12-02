# 2953. Count Complete Substrings

You are given a string `word` and an integer `k`.

A substring `s` of `word` is **complete** if:

- Each character in `s` occurs **exactly** `k` times.
- The difference between two adjacent characters is **at most** `2`.
  That is, for any two adjacent characters `c1` and `c2` in `s`, the
  absolute difference in their positions in the alphabet is **at
  most** `2`.

Return *the number of **complete** substrings of* `word`.

A **substring** is a **non-empty** contiguous sequence of characters
in a string.

```
word = "igigee", k = 2     ->  3
word = "aaabbbccc", k = 3  ->  6
```

**Constraints:** `1 <= word.length <= 10^5`; `word` consists only of
lowercase English letters; `1 <= k <= word.length`.

## Approaches

| file | mechanism |
|---|---|
| `complete.kara` ★ | the word cut into runs where every neighbour is within 2 letters; in each run, for each number m of distinct letters, a window of m * k letters slid along with a count per letter and a tally of the letters at exactly k, complete when the tally is m. O(26 n) |
| `complete_prefix.kara` | a table of each letter's count before every position, and where each position's run starts; every window of m * k letters ending at each position checked for every letter's count being 0 or k. O(26 * 26 n) |
| `complete_map.kara` | the runs collected as `Vec[char]`s, and for each m a window slid with a `Map[char, i64]` of counts, a letter removed at 0; complete when the map holds m letters, `values().all(\|c\| c == k)`. O(26 * 26 n) |
| `complete_grow.kara` | every start grown one letter at a time while the neighbour is near and no letter passes k, with tallies of the distinct letters and of those at exactly k; complete whenever they agree. O(26 k n) |
| `complete_solution.kara` | a Rust solution as LeetCode's Rust users write it: `word.as_bytes()`, the runs by `while`, a `[0usize; 26]` window for each `m in 1..=26`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^4
random letters from `abc` with k = 2, and 10^4 a's with k = 100; then a
total and a checksum over 20000 random cases of 1 to 60 letters from the
first 3, 6 or 26 of the alphabet with k from 1 to 1, 3 or 5.
`complete.py` mirrors the ★ arm and its output is byte-identical.

```
3 6
6649 9901
20000 random cases: 534353 complete, checksum 578682319
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring taken in turn, as a `ref` to a range of
the word's letters, each of its letters counted across it and each
neighbour pair compared. It draws 1500 random cases of 1 to 12 letters
from the first 3, 6 or 25 of the alphabet with k from 1 to 3, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the word reversed: the same count |
| P3 | every letter one along the alphabet: the same count |
| P4 | the alphabet mirrored (a for z, b for y, ...): the same count |
| P5 | no more than the substrings whose length is a multiple of k |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1500 cases, 5627 complete: checksum 442088275,
45000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same cases gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: neighbours two letters apart split a run | P1 332, P6 332 |
| M2 | ★: the window kept one letter too long | P1 665, P2 414, P6 665 |
| M3 | prefix: any count up to k accepted | P1 642, P6 642 |
| M4 | prefix: a run started one before the break | P1 262, P2 117, P6 262 |
| M5 | map: a letter at 0 kept in the map | P1 588, P2 326, P6 588 |
| M6 | map: neighbours three apart kept in a run | P1 139, P6 139 |
| M7 | grow: a letter allowed one past k | P1 440, P5 6, P6 440 |
| M8 | grow: a single-letter substring never complete | P1 806, P6 806 |
| M9 | solution: neighbours three apart kept in a run | P1 139, P6 139 |
| M10 | solution: each run's first window never counted | P1 694, P2 320, P6 694 |

## Benchmarks

The bench draws 400 words of 10^4 letters from `a` to `e` with k from
1 to 4, all first, then answers each 3 times by the ★ arm in all five
languages, each answer folded into the checksum. Every implementation
prints `400 words of 10000 letters, 3 rounds: checksum 582471891`.

BENCHTAB

## Verification

All five arms print the same output as `complete.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written. The differential's
literal reading took each substring as `let piece = ref
letters[i..j + 1];`. The check accepted it, typed as a `ref` to the
range's `Slice[char]`, and then every lane refused it (E0516, "this
unary operator is not lowered yet"): lowering could borrow a place,
`ref v[i]`, but a range index makes a view value rather than naming a
place, and no case took it. That was B-2026-12-02-236, fixed in kara
`3ea6d677fa`: the view is made into a temporary of the scope and that is
borrowed. Its letter-mapping helper first cast each byte `as i64`
before indexing; the check warned the cast was lossless and `karac fix`
dropped it.

LeetCode's Rust template took 11 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`word.as_bytes()` became `word.bytes()`; the `as usize` casts became
`as i64` and `[0usize; 26]` became `[0; 26]`; `&&` became `and`; the
`&str` parameter became `Str`, and `Solution::` took `.`. The `1..=26`
range and the `as i32` in the neighbour test passed as written, and the
wrapper's widening `as i64` went.
