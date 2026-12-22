# 1794. Count Pairs of Equal Substrings With Minimum Difference

You are given two strings `firstString` and `secondString`
consisting of lowercase English letters. A quadruple
`(i, j, a, b)` is valid when `firstString[i..j]` equals
`secondString[a..b]` (inclusive ranges, both non-empty). Count the
valid quadruples minimizing `j - a`; return 0 when the strings
share no character.

```
firstString = "abcd", secondString = "bccda"  ->  1
firstString = "ab",   secondString = "cd"     ->  0
```

**Constraints:** `1 <= firstString.length, secondString.length <=
10^5`, lowercase English letters. The harness big line uses
200000 characters each, past the stated length constraint; the
algorithm is linear and indifferent to it.

## Why single characters suffice

Take any valid quadruple of substring length `L > 1`. Its first
characters agree, so `(i, i, a, a)` is also valid, and its
difference `i - a` is strictly smaller than `j - a = i + L - 1 -
a`. So no optimum has length above 1: every optimal quadruple is
a single shared character `c` at positions `(i, i, a, a)` with
difference `i - a`. For a fixed letter that is minimized by the
first occurrence of `c` in `firstString` and the last occurrence
of `c` in `secondString` — uniquely, so each letter contributes
at most one optimal quadruple. The answer is therefore the number
of letters attaining the minimum of
`first_at[c] - last_at[c]` over letters present in both strings,
or 0 when there are none. The differential test checks this
reduction against literal quadruple enumeration, including the
minimum difference itself, not just the count.

Each arm is `fn count_quadruples(first: String, second: String)
-> i64` (the solution arm as `Solution.count_quadruples`, taking
`own String`s; the brute arm is named `count_quadruples_brute`).

## Approaches

| file | mechanism |
|---|---|
| `count_quadruples.kara` ★ | first/last occurrence tables as `Array[i64, 26]` filled from `bytes()`, count letters attaining the minimum difference. O(n + m + 26) |
| `count_quadruples_solution.kara` | the Solution template's arm: positions in `Map[char, i64]` tables, fold over the first map (minimum + attainment count, so walk order is irrelevant). O(n + m) |
| `count_quadruples_brute.kara` | literal enumeration of every `(i, j, a, b)`, substrings compared character by character, no reduction assumed. O(n^2 m^2 L) |
| `differential.kara` | the three arms against literal slice-comparing enumeration, the reduction restated, four invariance properties |

The ★ and solution arms print the same 3 lines: LeetCode's two
examples plus `"a"/"a"`, `"aa"/"aa"` (minimum `0 - 1 = -1`,
attained only by `(0, 0, 1, 1)`), `"ab"/"ab"` (both letters tie
at 0), `"ba"/"ab"` and `"abc"/"cba"` (`1 | 0 | 1 | 1 | 2 | 1 |
1`); 200000 characters each (`200000 chars each: answer 1`); and
2000 random cases of 1 to 10 characters over `a`–`d` (`2000
random cases: checksum 532036609`). The brute arm prints the same
first and third lines, but its big line runs the first 50
characters of each big string (`first 50 of 200000 chars each:
answer 1`). `count_quadruples.py` mirrors the ★ arm, and its
output is byte-identical.

A note on the ★ arm's table type: the fixed-size array is spelled
`Array[i64, 26]` with a `[-1; 26]` repeat initializer; the Rust
spelling `[i64; 26]` is rejected with a diagnostic naming the
Kāra form. Indexing the array with a `u8` byte difference widens
implicitly (`last_at[second_bytes[i] - b'a']`), and an explicit
`as i64` there draws a `lossless_cast` warning.

## Differential

`differential.kara` holds copies of the three arms. 1500 random
cases of 1 to 9 characters over `a`–`c` (ties and disjoint
alphabets both occur). The literal oracle enumerates every
quadruple and compares substring slices directly, returning both
the count and the minimum `j - a`.

| | property |
|---|---|
| P1 | every arm's count equals the literal enumeration |
| P2 | count is 0 iff no common letter, count <= number of common letters, and the literal minimum equals the letter-difference minimum |
| P3 | relabelling every letter (rotation by 7) preserves the count |
| P4 | appending a copy of `first[0]` to `first` preserves the count (no first occurrence moves) |
| P5 | prepending a copy of `second`'s last character to `second` preserves the count (every last occurrence shifts by one) |
| P6 | appending `first` to itself preserves the count |

All 15,000 checks pass: `1500 cases: checksum 88160823, 15000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 rounds of two 200000-character
lowercase strings drawn from the LCG. String generation is inside
the timed program in every mirror (Kāra builds a `String` by
pushing characters and the arm reads it back through `bytes()`;
Rust/C/Go/Python generate byte buffers), so the numbers include
generation plus the two linear scans — generation is the larger
share at this size. Every implementation prints `50 rounds of
200000 chars each: checksum 265490305`. The Go mirror is written
but untested here (no Go toolchain in this container).

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
