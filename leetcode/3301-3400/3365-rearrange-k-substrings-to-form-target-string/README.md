# 3365. Rearrange K Substrings to Form Target String

You are given two strings `s` and `t`, anagrams of each other, and an
integer `k`. Cut `s` into `k` substrings of the same length, put them
in any order, and join them. Return whether the result can be `t`.

```
s = "abcd",   t = "cdab",   k = 2  ->  true
s = "aabbcc", t = "bbaacc", k = 3  ->  true
s = "aabbcc", t = "bbaacc", k = 2  ->  false
```

**Constraints:** `1 <= s.length == t.length <= 2 * 10^5`, `1 <= k <=
s.length`, `s.length` divisible by `k`, `s` and `t` lowercase English
letters and anagrams of each other.

## Approaches

| file | mechanism |
|---|---|
| `rearrange.kara` ★ | `s` and `t` each cut into `k` pieces of the same length; the pieces of `s` can be put in `t`'s order exactly when the two hold the same pieces as often, counted in a `Map[String, i64]`, up for each piece of `s` and down for each piece of `t`, every count back at 0. O(n) |
| `rearrange_sorted.kara` | both strings cut into their `k` pieces by a closure, each list sorted, and the two lists compared with `==`. O(n log k) |
| `rearrange_tree.kara` | the pieces of `s` counted in a `SortedMap`; each piece of `t` then takes one of its kind away through a `match` with a guarded arm, and a piece with none of its kind left means `t` cannot be made. O(n log k) |
| `rearrange_indices.kara` | no piece copied out: the pieces' starts in each string sorted by `sort_by` on the byte slices they begin, compared with `cmp`, and the two strings' pieces then read side by side in that order with `zip` and `all`. O(n log k) |
| `rearrange_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap<&str, i32>` keyed by slices of the two strings, `(0..n).step_by(m)` over the pieces' starts, and `cnt.values().all(|&v| v == 0)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (one letter a piece, the whole string one piece with `t` another
order of it, and pieces that hold the same letters in another order),
on one line; then `2 * 10^5` letters, the constraints' most (one letter
a piece, 1000 pieces in another order, and the same with `t`'s first
and last letters swapped), on one line; then 2000 random strings, `k`
from 1 to 6 pieces of 1 to 5 letters from the first 1 to 3, `t` either
`s`'s pieces in another order or `s`'s letters in another order, folded
into a count and a checksum. `rearrange.py` mirrors the ★ arm, and its
output is byte-identical.

```
[true, true, false, true, false, false]
[true, true, false]
2000 random strings: 1527 true, checksum 654157514
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: `s` cut into its `k` pieces, every order of the pieces
tried by recursion, each piece used once, and the answer whether any
order, joined, is `t`. It draws 2000 random strings, `k` from 1 to 5
pieces of 1 to 4 letters from the first 1 to 3, `t` either `s`'s pieces
in another order or `s`'s letters in another order, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `k = 1`: true exactly when `s` is `t`; `k` the length: true |
| P3 | `s` and `t` swapped: the same answer |
| P4 | `t`'s first piece moved to its end: the same answer |
| P5 | every letter of both moved one on, `z` to `a`: the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 strings, 1623 true: checksum 643748407, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same strings, the same orders of the pieces, gives the
same count and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: t's pieces counted up, like s's | P1 1623, P2 2000, P6 1623 |
| M2 | ★: every other piece skipped | P1 422, P2 495, P4 429, P6 422 |
| M3 | sorted: the pieces compared in the order they come | P1 510, P2 887, P4 284, P6 510 |
| M4 | sorted: each piece cut a letter short | P1 31, P6 31 |
| M5 | tree: a piece of s never used up | P1 17, P3 20, P6 17 |
| M6 | tree: t's first piece never looked for | P1 64, P2 887, P3 21, P4 35, P6 64 |
| M7 | indices: s's pieces sorted by their first letter only | P1 202, P3 103, P6 202 |
| M8 | indices: one pair of pieces alike taken as enough | P1 170, P6 170 |
| M9 | solution: s's pieces counted down in t's place | P1 377, P2 887, P6 377 |
| M10 | solution: one count back at 0 taken as enough | P1 163, P6 163 |

## Benchmarks

The bench runs the ★ arm on `2 * 10^5` letters from the first 3, the
constraints' most, with `t` as `s`'s pieces of 40 letters in another
order, both drawn once; then 30 passes over every piece length `m` that
divides `2 * 10^5`, answering with `k = n / m`, in all five languages.
Every implementation prints `1260 rounds over 200000 letters: 240 true,
checksum 707298492`. Kāra and Rust copy each piece into a `String` key,
as the ★ arm does, and C into a key of its own in a hash table of its
own; Go's map keys are substrings that share the strings' bytes.

BENCHTAB

## Verification

All five arms print the same output as `rearrange.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `s[i..i + m].to_string()`
on a `String`, `(0..s.len()).step_by(m)`, `*counts.entry(..).or_insert(0)
-= 1`, `counts.values().all(|c| c == 0)`, a `match left.get(piece)` arm
`Some(c) if c > 0 => left[piece] = c - 1`, `let a = s.bytes();` with
`from_s.sort_by(|x, y| a[x..x + m].cmp(a[y..y + m]))`, and two byte
slices compared with `==` inside `zip(..).all(..)`. The sorted arm,
written with a closure `|word: ref String| -> Vec[String] { .. }`, drew
E0001, Kāra's closures not declaring a return type; `karac fix` removed
`-> Vec[String]`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 18 fixes; a second run found nothing left. `use
std::collections::HashMap;` became `struct Solution {}`; `HashMap<&str,
i32>` became `Map[Str, i32]` and `HashMap::new()` `Map.new()`; `n / k as
usize` became `n / k`; `&s[i..i + m]` and `&t[i..i + m]` lost their `&`;
`|&v|` lost its `&`; and in the glue `&String` became `ref`,
`s.clone()` and `t.clone()` lost their `.clone()` and `Solution::`
became `Solution.`. `String` parameters taken by value, `(0..n)
.step_by(m)` and `k as i32` passed as written.
