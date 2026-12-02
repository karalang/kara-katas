# 3138. Minimum Length of Anagram Concatenation

You are given a string `s`, which is known to be a concatenation of
anagrams of some string `t`. Return the minimum possible length of the
string `t`. An anagram is formed by rearranging the letters of a
string.

```
s = "abba"  ->  2    (t = "ba")
s = "cdef"  ->  4    (t = "cdef")
```

**Constraints:** `1 <= s.length <= 10^5`; `s` consists only of lowercase
English letters.

## Approaches

`t`'s length divides `n`, and a length works exactly when every block of
that length is a rearrangement of the first, so the answer is the
smallest divisor that passes.

| file | mechanism |
|---|---|
| `anagram.kara` ★ | the divisors tried from the smallest, each block's letters counted into a `[0; 26]` array and compared with the first block's with `==`, stopping at the first block that differs. O(n d(n)) |
| `anagram_sorted.kara` | the divisors taken with `filter`, a closure that cuts a block with `to_vec()` and sorts it, and `all` over the blocks against the first sorted block. O(n d(n) log n) |
| `anagram_prefix.kara` | prefix counts in a `Vec[Array[i64, 26]]`, each row copied from the last and one letter added, so a block's counts are two rows subtracted; nested `all` closures check every block and letter. O(26 n) to build |
| `anagram_map.kara` | the divisors collected first, each block's letters tallied in a `Map[char, i64]`, and the tallies compared with the first block's by `Map` equality in a `while`. O(n d(n)) |
| `anagram_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes()`, a `check` closure over `[i32; 26]` counts walked with `step_by`, and the divisors tried with `for k in 1..=n`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; strings of
100000 letters, the constraints' longest, made of shuffled copies of a
`t` of 1, 40 and 50000 letters; then 2000 random strings of 1 to 6
shuffled copies of a `t` of 1 to 6 letters over 1 to 3 letters, the
lengths summed and folded into a checksum. `anagram.py` mirrors the ★
arm, and its output is byte-identical.

```
2 4
1 40 50000
2000 random strings: length sum 4959, checksum 779600998
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each length that splits `s` evenly, shortest first,
every block is checked to be a rearrangement of the first block by
striking the first block's letters off it one at a time. It draws 2000
random strings, two in three made of 1 to 6 shuffled copies of a `t` of
1 to 4 letters and one in three of 1 to 12 random letters, over 1 to 3
letters, all before any arm answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | `s` reversed: the same length |
| P3 | every `a` and `b` swapped: the same length |
| P4 | the length divides the length of `s` |
| P5 | at least `n / g`, `g` the greatest common divisor of the letter counts |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, length sum 5351: checksum
435360839, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same strings, every block's
`Counter` compared with the first block's, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only the count of a compared | P1 120, P3 248, P5 115, P6 120 |
| M2 | ★: every other block checked | P1 82, P2 149, P5 79, P6 82 |
| M3 | sorted: blocks reversed instead of sorted | P1 451, P6 451 |
| M4 | sorted: the last block never checked | P1 257, P2 103, P5 210, P6 257 |
| M5 | prefix: each row counts only its own letter | P1 1473, P6 1473 |
| M6 | prefix: only the letter a compared | P1 120, P3 248, P5 115, P6 120 |
| M7 | map: the last block never checked | P1 257, P2 103, P5 210, P6 257 |
| M8 | map: letters marked present, not counted | P1 80, P5 37, P6 80 |
| M9 | solution: only the count of a compared | P1 120, P3 248, P5 115, P6 120 |
| M10 | solution: every other block checked | P1 82, P2 149, P5 79, P6 82 |

## Benchmarks

The bench runs the ★ arm on twelve strings of 100000 letters, the
constraints' longest, made of shuffled copies of a `t` of 1, 2, 4, 5, 8,
10, 20, 25, 40, 100, 1000 and 50000 letters over 3 letters, all drawn
before any is answered, each answered 30 rounds over, in all five
languages. Every implementation prints `12 strings of 100000 letters,
30 rounds: checksum 172952164`.

BENCHTAB

## Verification

All five arms print the same output as `anagram.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The sorted arm first wrote its closure Rust's way, `|b: i64| ->
Vec[char] { .. }`; `karac check` refuses a declared closure return type
with E0001, and `karac fix` took the `-> Vec[char]` out. The other arms
checked clean as written.

The differential first drew its random strings with an early
`return (0..n).map(..).collect();` inside the closure that builds the
cases. `karac check` refused it with E0200 and no machine fix: the inner
`collect()` was asked for a `Vec[String]`, the type of the outer
`collect()` the closure feeds, rather than the closure's own `String`.
rustc accepts the same shape. It was fed back by binding the value
first, `let random: String = ..; return random;`. That is a typing gap
in karac, held for a fix there.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 16 fixes; a second run found nothing left. `struct
Solution {}` was added; `as_bytes()` became `bytes()`; the closure's
`|k: usize| -> bool` became `|k: i64|`; `for &c in &s[..k]` became `for
c in s[..k]` (and the same for the later blocks); the `(c - b'a') as
usize` indices lost their casts; `&&` became `and`; and in the glue
`Solution::` became `Solution.`, the `.clone()` was dropped and so was
the `as i64` on the result. `[0i32; 26]`, `step_by(k)`, `cnt != first`
and the `as i32` casts were kept as written.
