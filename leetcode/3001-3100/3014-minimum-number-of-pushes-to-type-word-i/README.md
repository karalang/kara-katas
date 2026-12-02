# 3014. Minimum Number of Pushes to Type Word I

You are given a string `word` containing **distinct** lowercase English
letters.

Telephone keypads have keys mapped with **distinct** collections of
lowercase English letters, which can be used to form words by pushing
them. For example, the key `2` is mapped with `["a","b","c"]`, we need
to push the key one time to type `"a"`, two times to type `"b"`, and
three times to type `"c"`.

It is allowed to remap the keys numbered `2` to `9` to **distinct**
collections of letters. The keys can be remapped to **any** amount of
letters, but each letter **must** be mapped to **exactly** one key. You
need to find the **minimum** number of times the keys will be pushed to
type the string `word`.

Return *the **minimum** number of pushes needed to type* `word` *after
remapping the keys*.

Note that `1`, `*`, `#`, and `0` do **not** map to any letters.

```
word = "abcde"       ->  5
word = "xycdefghij"  ->  12
```

**Constraints:** `1 <= word.length <= 26`; `word` consists of lowercase
English letters; all letters in `word` are distinct.

## Approaches

| file | mechanism |
|---|---|
| `pushes.kara` ★ | every letter is typed once, so only how many sit at each depth matters: the eight keys take eight letters at one push, eight more at two, and letter i, from 0, costs `i / 8 + 1`, summed over a range. O(n) |
| `pushes_closed.kara` | the same rows in closed form: `full = n / 8` full rows cost `8 * full * (full + 1) / 2`, and the `n % 8` left over `full + 1` each. O(1) |
| `pushes_keys.kara` | the letters dealt round the eight keys in turn, a `Vec` holding how many each key has, and each letter costing its key's new count. O(n) |
| `pushes_counts.kara` | the greedy the follow-up II needs: each letter's count in a `Vec` of 26, sorted largest first, and the i-th count costing `i / 8 + 1` pushes a time. O(n + 26 log 26) |
| `pushes_solution.kara` | a Rust solution as LeetCode's Rust users write it: `n / 8` and `n % 8` as `i32`, the full rows added in a `for row in 1..=full` loop and the rest on the next, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; the first
1, 8, 9 and all 26 letters of the alphabet, LeetCode's longest; then
the pushes' sum and a checksum over 20000 random words, the alphabet
shuffled and cut to 1 to 26 letters. `pushes.py` mirrors the ★ arm and
its output is byte-identical.

```
5 12
[1, 8, 10, 56]
20000 random words: 444566 pushes, checksum 61966720
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to deal the word's letters onto the eight
keys, each key typing its j-th letter with j pushes, and the cheapest
deal kept. The keys are alike, so a deal is named by how many letters
each key holds, largest first, and found by recursion. It draws 2000
random words of 1 to 26 distinct letters, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the word reversed: the same pushes |
| P3 | every letter moved 13 along the alphabet: the same pushes |
| P4 | a letter the word lacks added: n / 8 + 1 pushes more |
| P5 | n <= the pushes, equal when n <= 8 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 words, pushes 44642: checksum 607252651,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same words gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: nine letters to a row of keys | P1 1385, P4 384, P6 1385 |
| M2 | ★: the first letter costing nothing | P1 2000, P4 207, P5 700, P6 2000 |
| M3 | closed: the letters left over costing as a full row does | P1 1793, P4 1929, P5 537, P6 1793 |
| M4 | closed: the full rows counted one deeper | P1 1463, P4 250, P5 78, P6 1463 |
| M5 | keys: seven keys | P1 1463, P4 482, P5 78, P6 1463 |
| M6 | keys: each key counted after its letter is typed | P1 2000, P4 1929, P5 1780, P6 2000 |
| M7 | counts: the counts sorted smallest first | P1 1929, P4 1478, P5 615, P6 1929 |
| M8 | counts: the rows counted from 0 | P1 2000, P4 1929, P5 1780, P6 2000 |
| M9 | solution: each full row of eight costing its depth once | P1 1463, P4 250, P5 1297, P6 1463 |
| M10 | solution: the last full row left out | P1 1463, P4 250, P5 939, P6 1463 |

## Benchmarks

The bench draws 200000 words of 1 to 26 distinct letters, each a run
of the alphabet from a random letter, all first, then answers each 20
times by the ★ arm in all five languages, every answer folded into the
checksum. Every implementation prints `200000 words, 20 rounds:
checksum 699607786`. The words are as long as LeetCode allows, so the
work is mostly the fold: each answer is a sum of at most 26 terms,
which an optimizer may turn into a closed form.

BENCHTAB

## Verification

All five arms print the same output as `pushes.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three arms of my own checked clean as written: `(0..word.len()).map(|i|
i / 8 + 1).sum()`, `let (full, left) = (n / 8, n % 8)` and a
`Vec.filled(8, 0)` of keys under `word.chars().enumerate()`. The counts
arm indexed `counts[(b - b'a') as i64]` from `word.bytes()`; the check
warned that the cast was lossless (`lossless_cast`, a `u8` widening to
`i64` on its own), and `karac fix` dropped it.

The differential's check took two Rust habits, both refused and both
mended by `karac fix`: `ch as u8` on a `char` (E_CHAR_AS_NARROW_INT,
since a scalar does not fit in 8 bits) became `ch as u32 as u8`, and
`word.contains(ch)` with a `char` (E0200, `contains` takes a `Str`)
became `word.contains(ch.to_string())`.

LeetCode's Rust template took 6 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `let mut ans
= 0` took `: i32`, as it holds the `i32` rows; the `&String` parameter
became `ref String`, the `word.clone()` went, since a bare parameter
already borrows, `Solution::` took `.`, and the final `as i64` went.
`for row in 1..=full` and `word.len() as i32` passed as written.
