# 3035. Maximum Palindromes After Operations

You are given a **0-indexed** string array `words` having length `n`
and containing **0-indexed** strings.

You are allowed to perform the following operation **any** number of
times (**including zero**):

- Choose integers `i`, `j`, `x`, and `y` such that
  `0 <= i, j < n`, `0 <= x < words[i].length`,
  `0 <= y < words[j].length`, and **swap** the characters
  `words[i][x]` and `words[j][y]`.

Return *an integer denoting the **maximum** number of palindromes*
`words` *can contain, after performing some operations.*

**Note:** `i` and `j` may be equal during an operation.

```
words = ["abbb", "ba", "aa"]  ->  3
words = ["abc", "ab"]         ->  2
words = ["cd", "ef", "a"]     ->  1
```

**Constraints:** `1 <= words.length <= 1000`;
`1 <= words[i].length <= 100`; `words[i]` consists only of lowercase
English letters.

## Approaches

| file | mechanism |
|---|---|
| `palindromes.kara` ★ | swaps put any letter anywhere, so only the counts matter: the pairs among the letters counted once in a `[0; 26]`, then the words taken shortest first, each needing half its length in pairs, while the pairs last. O(L + n log n) |
| `palindromes_odd.kara` | the pairs as all the letters less one for each letter seen an odd number of times, found by flipping a bit per letter and `count_ones`; then the sorted half-lengths as a running sum with `scan`, counted with `take_while` while the sum fits. O(L + n log n) |
| `palindromes_bucket.kara` | the letters counted in a `Map[char, i64]` and the words by length in 100 buckets instead of sorted, the lengths walked from 1 up, taking as many words of each length as the pairs left can fill. O(L + 100) |
| `palindromes_search.kara` | by binary search on the answer: the k shortest words fit exactly when their half-lengths' prefix sum fits in the pairs, so the answer is the last such k, found with `partition_point`. O(L + n log n) |
| `palindromes_solution.kara` | a Rust solution as LeetCode's Rust users write it: `for w in &words` over `w.bytes()` into `[0; 26]`, the pairs summed as a `usize`, the lengths sorted with `sort_unstable`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000
words of 100 letters, LeetCode's most, all one letter, and 1000 words
of 2, 4, .. 100 letters, word i's letter j being letter
(i + j * j) % 26; then the palindromes and a checksum over 20000
random lists of 1 to 30 words of 1 to 3, 10 or 30 letters from the
first 2, 5 or 26. `palindromes.py` mirrors the ★ arm and its output is
byte-identical.

```
3 2 1
1000 999
20000 random lists: 303964 palindromes, checksum 471812189
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the swaps reach every arrangement of the letters, so
every distinct arrangement of all the letters into the words' places
is tried in lexicographic order, each word checked against itself
reversed, and the most palindromes kept. It draws 2000 random lists of
1 to 4 words of 1 to 3 letters from the first 2, 3 or 4, at most 7
letters in all, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the words in reverse order: the same answer |
| P3 | every word reversed and every letter moved one along the alphabet: the same answer |
| P4 | the word `"zz"` added: one more |
| P5 | 0 <= the answer <= the words, and every one-letter word counted |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 lists, 4435 palindromes: checksum
554535238, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same lists, trying every
`itertools.permutations` of the letters, gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every letter counted as a pair | P1 338, P6 338 |
| M2 | ★: the lengths never sorted | P1 19, P2 48, P4 19, P5 10, P6 19 |
| M3 | odd: the odd letters never taken off | P1 338, P6 338 |
| M4 | odd: the pairs never used up exactly | P1 1368, P4 185, P5 244, P6 1368 |
| M5 | bucket: an odd word needing a pair for its middle | P1 1638, P5 383, P6 1638 |
| M6 | bucket: the one-letter words never taken | P1 1246, P5 443, P6 1246 |
| M7 | search: the empty prefix counted as a word | P1 2000, P5 1662, P6 2000 |
| M8 | search: each prefix only its own word | P1 164, P4 174, P6 164 |
| M9 | solution: a word stopped when it uses the last pairs | P1 1368, P4 185, P5 244, P6 1368 |
| M10 | solution: a word using its whole length in pairs | P1 1321, P4 1099, P5 70, P6 1321 |

## Benchmarks

The bench draws 1000 lists of 100 words of 1 to 100 letters from the
first 2 or all 26, all first, then answers each 50 times by the ★ arm
in all five languages, every answer folded into the checksum. Every
implementation prints `1000 lists of 100 words, 50 rounds: checksum
144730915`.

BENCHTAB

## Verification

All five arms print the same output as `palindromes.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The bucket arm checked clean as written: `Vec.filled(101, 0)` indexed
by `w.len()`, and `*counts.entry(c).or_insert(0) += 1`. The ★ and
search arms indexed their counts with `(b - b'a') as i64`; the check
warned the cast is lossless (`u8` widens to `i64` by itself), and
`karac fix` took it off. The odd arm wrote its running sum as Rust's
`scan` does, `|used, h| { *used += h; Some(*used) }`; the check refused
it (E0200: Kāra's `scan` takes the state by value and returns
`Some((next_state, item))`), and `karac fix` rewrote the closure to
`|used, h| { let used = used + h; Some((used, used)) }`, also dropping a
redundant `as i64` on `count_ones()`. Building the harness's words
with `.collect::[Vec[String]]().join("")` was refused as a turbofish
(E0001), pointing at `Vec[String].from_iter(it)`; the harness builds
them with `push_str` instead.

LeetCode's Rust template took 16 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `for w in &words` became `for w in ref words`; the
`(b - b'a') as usize` index lost its cast; the `usize` annotations on
the pairs and the lengths became `i64`; `sort_unstable` became `sort`;
the `&Vec<String>` parameter became `ref Vec[String]`; `Solution::`
took `.`, and the wrapper's `words.clone()` and final `as i64` went.
`[0; 26]` summed through `cnt.iter().map(|c| c / 2).sum()` into the
`i64` passed as written.
