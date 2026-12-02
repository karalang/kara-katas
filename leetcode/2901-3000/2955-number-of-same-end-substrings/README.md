# 2955. Number of Same-End Substrings

You are given a **0-indexed** string `s`, and a 2D array of integers
`queries`, where `queries[i] = [l_i, r_i]` indicates a substring of `s`
starting from the index `l_i` and ending at the index `r_i` (both
**inclusive**), i.e. `s[l_i..r_i]`.

Return *an array* `ans` *where* `ans[i]` *is the number of
**same-end** substrings of* `queries[i]`.

A **0-indexed** string `t` of length `n` is called **same-end** if it
has the same character at both of its ends, i.e., `t[0] == t[n - 1]`.

A **substring** is a contiguous non-empty sequence of characters
within a string.

```
s = "abcaab", queries = [[0,0],[1,4],[2,5],[0,5]]  ->  [1, 5, 5, 10]
s = "abcd", queries = [[0,3]]                      ->  [4]
```

**Constraints:** `2 <= s.length <= 3 * 10^4`; `s` consists only of
lowercase English letters; `1 <= queries.length <= 3 * 10^4`;
`queries[i] = [l_i, r_i]`; `0 <= l_i <= r_i < s.length`.

## Approaches

| file | mechanism |
|---|---|
| `same.kara` ★ | prefix counts: a letter seen c times in a range starts and ends c * (c + 1) / 2 same-end substrings, a pair of its places or one place twice, so a `Vec[Array[i64, 26]]` of every letter's count before every position answers each query in 26 subtractions. O(26 (n + q)) |
| `same_walk.kara` | each range walked with a count per letter: a letter met for the (c + 1)th time ends c + 1 new same-end substrings. O(n q) |
| `same_places.kara` | a sorted list of each letter's places, and a range's count of it from two `partition_point`s. O(n + 26 q log n) |
| `same_tally.kara` | each range's letters counted into a `Map[char, i64]`, and the pairs summed over `values()`, which no walk order changes. O(n q) |
| `same_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![vec![0; n + 1]; 26]` of counts per letter, and each query an iterator `map(..).sum()` over the 26 letters, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's two examples; 3 * 10^4
letters, LeetCode's most, from the whole alphabet and from `ab`, with
1000 random ranges each; then a total and a checksum over 3000 random
cases of 1 to 50 letters from the first 1, 3 or 26 with 1 to 20 ranges.
`same.py` mirrors the ★ arm and its output is byte-identical.

```
[1, 5, 5, 10] [4]
26 letters: sum 3187229904, checksum 311105535
2 letters: sum 42716315331, checksum 295452798
3000 random cases: 1437929 substrings, checksum 505857221
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring of each range taken in turn, its first
and last letters compared. It draws 1500 random cases of 1 to 12
letters from the first 1, 3 or 26 of the alphabet with 1 to 6 ranges,
all before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | the text reversed, each range mirrored: the same answers |
| P3 | every letter one along the alphabet, z to a: the same answers |
| P4 | each range that can be, one letter longer on the right: more by the count of that letter in the longer range |
| P5 | each answer at least the range's length, at most len(len + 1)/2 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1500 cases, 29500 substrings: checksum
647816225, 45000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each range's last letter left out | P1 1500, P2 350, P4 882, P5 1328, P6 1500 |
| M2 | ★: a letter alone not counted as a substring | P1 1500, P4 1004, P5 1175, P6 1500 |
| M3 | walk: each letter met adds one, not its count | P1 966, P4 839, P6 966 |
| M4 | walk: the walk stops before the range's end | P1 1500, P2 350, P4 882, P5 1328, P6 1500 |
| M5 | places: the first place of the range left out | P1 1500, P2 350, P4 705, P5 1317, P6 1500 |
| M6 | places: the last place of the range left out | P1 1500, P2 350, P4 882, P5 1328, P6 1500 |
| M7 | tally: the range's first letter left out | P1 1500, P2 350, P4 705, P5 1317, P6 1500 |
| M8 | tally: pairs counted without the letter alone, plus one | P1 966, P4 839, P6 966 |
| M9 | solution: counts not carried from one position to the next | P1 1337, P2 737, P4 1211, P5 1337, P6 1337 |
| M10 | solution: each range's first letter left out | P1 1500, P2 350, P4 705, P5 1317, P6 1500 |

## Benchmarks

The bench draws 10 texts of 3 * 10^4 letters with 3 * 10^4 random
ranges each, LeetCode's most, all first, then answers each text's
ranges twice by the ★ arm in all five languages, every answer folded
into the checksum. Every implementation prints `10 texts of 30000
letters and queries, 2 rounds: checksum 458921739`.

BENCHTAB

## Verification

All five arms print the same output as `same.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★ arm was first written with Rust's array type, `Vec[[i64; 26]]`;
the check refused it (E0001, "`[T; N]` is Rust's array type -- in Kāra
a fixed-size array is `Array[T, N]`") and `karac fix` rewrote it to
`Vec[Array[i64, 26]]`, dropping the `as i64` on the letter's index as
it went. The value `[0; 26]` passed as written. The other three arms
and the differential checked clean as written.

LeetCode's Rust template took 22 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`Vec<Vec<i32>>` and `Vec<i32>` became `Vec[Vec[i32]]` and `Vec[i32]`;
`vec![vec![0; n + 1]; 26]` became `Vec.filled(26, Vec.filled(n + 1,
0))`; `s.bytes().enumerate()` took the `.iter()` between; the `&str`
and `&Vec<Vec<i64>>` parameters became `Str` and `ref Vec[Vec[i64]]`;
`Solution::` took `.`, and the `|&x|`s lost their `&`. The `as usize`
casts and the iterator chain's `.sum()` with no type passed as
written.
