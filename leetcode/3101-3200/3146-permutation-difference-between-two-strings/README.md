# 3146. Permutation Difference between Two Strings

You are given two strings `s` and `t` such that every character occurs
at most once in `s` and `t` is a permutation of `s`. The permutation
difference between `s` and `t` is defined as the sum of the absolute
difference between the index of the occurrence of each character in `s`
and the index of the occurrence of the same character in `t`. Return
the permutation difference between `s` and `t`.

```
s = "abc",   t = "bac"    ->  2
s = "abcde", t = "edbac"  ->  12
```

**Constraints:** `1 <= s.length <= 26`, each character occurs at most
once in `s`, `t` is a permutation of `s`, `s` consists only of
lowercase English letters.

## Approaches

Each letter appears once in each string, so the answer pairs up the two
indices of every letter; the arms differ in how a letter's index in the
other string is found.

| file | mechanism |
|---|---|
| `permutation.kara` ★ | each letter's place in `s` noted in an array of 26 indexed by its byte, then `t` walked once, summing how far each letter moved. O(n) |
| `permutation_find.kara` | each letter of `s` looked up in `t` with `find`, its offset there against its offset in `s`. O(n^2) |
| `permutation_map.kara` | a `Map` from each letter of `t` to its index, collected from `enumerate`, and the sum taken over `s` with `map` and `sum`. O(n) |
| `permutation_sorted.kara` | both strings turned into `(letter, index)` pairs and sorted, so the same letter sits at the same place in both lists, and the two lists zipped. O(n log n) |
| `permutation_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `[0i32; 26]` of places indexed by `(c as u8 - b'a') as usize`, then one iterator chain over `t`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and the
alphabet against itself reversed, the constraints' longest; then 3000
random cases of 1 to 26 letters in one shuffled order against another,
totalled and folded into a checksum. `permutation.py` mirrors the ★
arm, and its output is byte-identical.

```
2 12 338
3000 random cases: difference sum 229568, checksum 786536935
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each index `i` of `s`, `t` is scanned for the letter
`s[i]` and the distance between the two indices added. It draws 2000
random cases of 1 to 26 letters in one shuffled order against another,
all before any arm answers.

| | property |
|---|---|
| P1 | the difference is the literal reading's |
| P2 | `s` and `t` swapped: the same difference |
| P3 | both strings reversed: the same difference |
| P4 | every letter renamed seven letters on in both: the same difference |
| P5 | the difference is even and at most `n^2 / 2` |
| P6 | each arm agrees with at least three of the other four |

P5's evenness: the signed moves of a permutation sum to 0, and each
move's size has the parity of the move itself, so the sizes sum to an
even number. The bound `n^2 / 2` (rounded down) is reached by the
reversal.

The differential prints `2000 cases, difference sum 151692: checksum
139520308, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cases, `s.index` against
`t.index` for every letter, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the moves summed with their signs | P1 1868, P6 1868 |
| M2 | ★: each place in s noted one too far | P1 1657, P2 1376, P3 1376, P5 1026, P6 1657 |
| M3 | find: each letter looked up in s, not t | P1 1868, P6 1868 |
| M4 | find: the offsets in s counted from 1 | P1 1657, P2 1376, P3 1376, P5 1026, P6 1657 |
| M5 | map: the moves summed with their signs | P1 1868, P6 1868 |
| M6 | map: the Map built from s, not t | P1 1868, P6 1868 |
| M7 | sorted: t's pairs left unsorted | P1 1715, P2 1721, P3 1816, P4 1673, P6 1715 |
| M8 | sorted: the two indices added, not subtracted | P1 1881, P5 1845, P6 1881 |
| M9 | solution: every place in s noted as 0 | P1 1850, P5 1010, P6 1850 |
| M10 | solution: each letter counted one move further | P1 2000, P5 1184, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 10000 pairs of the whole alphabet in two
shuffled orders, the constraints' longest; all drawn before any is
answered, each answered 100 rounds over, in all five languages. Every
implementation prints `10000 pairs of 26 letters, 100 rounds: checksum
486143924`.

BENCHTAB

## Verification

All five arms print the same output as `permutation.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 7 fixes; a second run found nothing left. `struct
Solution {}` was added; both `c as u8` became `c as u32 as u8` (a
`char` does not narrow to `u8` in one cast, E_CHAR_AS_NARROW_INT); and
in the glue `Solution::` became `Solution.`, both `.clone()` calls were
dropped, and the `as i64` on the result was dropped. The `[0i32; 26]`,
the `as usize` and the `i as i32` casts were kept as written.
