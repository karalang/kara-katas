# 3170. Lexicographically Minimum String After Removing Stars

You are given a string `s`. It may contain any number of `'*'`
characters. Your task is to remove all `'*'` characters. While there is
a `'*'`, do the following operation: delete the leftmost `'*'` and the
smallest non-`'*'` character to its left. If there are several smallest
characters, you can delete any of them. Return the lexicographically
smallest resulting string after removing all `'*'` characters.

```
s = "aaba*"  ->  "aab"
s = "abc"    ->  "abc"
```

**Constraints:** `1 <= s.length <= 10^5`; `s` consists only of
lowercase English letters and `'*'`; the input is generated such that
it is possible to delete all `'*'` characters.

## Approaches

Which letter a star takes is fixed (the smallest to its left); the only
choice is which copy, and taking the rightmost copy always leaves the
smaller string, since the copies to its left then stay in front of
anything larger. So every arm takes the smallest letter's most recent
copy.

| file | mechanism |
|---|---|
| `stars.kara` ★ | one stack of positions per letter in a `Vec[Vec[i64]]`; a star pops from the first stack that has a position, and the characters never marked gone are kept. O(26 n) |
| `stars_heap.kara` | every letter pushed onto a `PriorityQueue` as `(letter, -position)`, which pops the smallest letter and its rightmost copy; a star pops one. O(n log n) |
| `stars_mask.kara` | the per-letter stacks with a 26-bit mask of the ones that are not empty, so a star finds the smallest letter by the mask's `trailing_zeros`; the result rebuilt from the bytes. O(n) |
| `stars_sorted.kara` | the letters still standing kept in a `SortedSet` of `(letter, -position)`; a star takes `pop_first`, and the positions left are marked and read off. O(n log n) |
| `stars_solution.kara` | a Rust solution as LeetCode's Rust users write it: `Vec<Vec<usize>>` stacks, a `rem` vector of removed positions, and a `filter_map` over the characters; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (stars taking `a`s from a run of them; a tie broken toward the
right; one letter left of many); then three strings of 10^5 characters,
the constraints' most (26 letters with stars 30 times in 100; 2 letters
with stars 45 times in 100; 26 letters with none), each result's length
and checksum; then 3000 random strings of 1 to 20 characters from the
first 1 to 4 letters, folded into a checksum. `stars.py` mirrors the ★
arm, and its output is byte-identical.

```
aab abc aa abb z
40392 (317739205) 9892 (316185809) 100000 (905771855)
3000 random strings: 16712 characters, checksum 204789535
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the leftmost star is deleted with any one of the
smallest letters to its left, every such choice is followed in turn,
and the smallest string that any order of choices leaves is the
answer. It draws 2000 random strings of 1 to 10 characters from the
first 1 to 4 letters, all before any arm answers.

| | property |
|---|---|
| P1 | the result is the literal reading's |
| P2 | every letter renamed five letters on: the result renamed the same way |
| P3 | a `z` in front: the result with the `z` in front |
| P4 | as long as the letters less twice the stars, with no star left |
| P5 | an `a` and a star at the end: the same result |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, 6324 characters in all: checksum
671900310, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings, the same search
over every choice (memoised with `lru_cache`), gives the same length
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M3 and M7 replace two edits that made a
position negative, so that the arm indexed before the start and stopped.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a star takes the newest copy of every letter | P1 446, P3 1178, P4 446, P5 1103, P6 446 |
| M2 | ★: the largest letter taken first | P1 446, P3 1178, P5 1150, P6 446 |
| M3 | heap: every letter queued with position 0 | P1 781, P3 1178, P4 662, P5 1734, P6 781 |
| M4 | heap: the star itself kept | P1 1178, P4 1178, P5 2000, P6 1178 |
| M5 | mask: the largest letter present taken | P1 446, P3 1178, P5 1150, P6 446 |
| M6 | mask: only the newest letter's bit kept in the mask | P1 371, P4 132, P6 371 |
| M7 | sorted: two neighbouring positions share one key | P1 1591, P3 1223, P4 1506, P5 423, P6 1591 |
| M8 | sorted: the largest letter taken | P1 446, P3 1178, P5 1150, P6 446 |
| M9 | solution: an 'a' never taken | P1 885, P2 885, P3 599, P4 599, P5 2000, P6 885 |
| M10 | solution: every letter filed as an 'a' | P1 284, P6 284 |

## Benchmarks

The bench runs the ★ arm on 24 strings of 100000 characters, the
constraints' most, from the first 1 to 26 letters with a star 0 to 46
times in 100, all drawn before any is answered, each answered 8 rounds
over, in all five languages. Every implementation prints `24 strings of
100000 characters, 8 rounds: 10366480 characters left, checksum
868102187`.

BENCHTAB

## Verification

All five arms print the same output as `stars.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The mask arm first cleared a letter's bit with `present &= !(1 <<
letter)`, Rust's complement; `karac check` stopped it (E0001: the `!`
operator is not used in Kāra; `~` is an integer's complement), and one
`karac fix` run made it `~(1 << letter)`. The differential first tested
`g.contains('*')` with a `char` (E0200: `contains` takes a `Str`
pattern), and `karac fix` made it `"*"`. The sorted arm's
`standing.pop_first();` discards an `Option` without a warning, as the
design's displaced-value exception lists `pop_first`. The ★, heap and
sorted arms checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 13 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<char>` became `Vec[char]`; `Vec<Vec<usize>>`
became `Vec[Vec[i64]]` and `vec![vec![]; 26]` became `Vec.filled(26,
Vec.new())`; `vec![false; n]` became `Vec.filled(n, false)`; `s[i] as
u8` on a `char` became `s[i] as u32 as u8`; `|(i, &c)|` lost its `&`;
and in the glue `Solution::` became `Solution.`. The `as usize` on the
letter's index was kept as written.
