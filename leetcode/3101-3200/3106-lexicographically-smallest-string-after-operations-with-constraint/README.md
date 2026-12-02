# 3106. Lexicographically Smallest String After Operations With Constraint

You are given a string `s` and an integer `k`.

Define a function `distance(s1, s2)` between two strings `s1` and `s2`
of the same length `n` as:

- The **sum** of the **minimum distance** between `s1[i]` and `s2[i]`
  when the characters from `'a'` to `'z'` are placed in a **cyclic**
  order, for all `i` in the range `[0, n - 1]`.

For example, `distance("ab", "cd") == 4`, and `distance("a", "z") ==
1`.

You can **change** any letter of `s` to **any** other lowercase English
letter, **any** number of times.

Return a string denoting the **lexicographically smallest** string `t`
you can get after some changes, such that `distance(s, t) <= k`.

```
s = "zbbz",  k = 3  ->  "aaaz"
s = "xaxcd", k = 4  ->  "aawcd"
s = "lol",   k = 0  ->  "lol"
```

**Constraints:** `1 <= s.length <= 100`; `0 <= k <= 2000`; `s`
consists only of lowercase English letters.

## Approaches

An earlier letter outweighs everything after it, so every arm is
greedy from the left: each letter goes as low as the budget left
allows, which is `'a'` when the budget covers its distance there (the
shorter way round the cycle), and otherwise the letter that many places
below it.

| file | mechanism |
|---|---|
| `smallest.kara` ★ | the greedy over the bytes, the distance to `'a'` taken as `min(up, 26 - up)`; once a letter cannot reach `'a'` the whole budget pulls it down and is spent. O(n) |
| `smallest_search.kara` | for each place, the letters tried from `'a'` up with `find` over the range `'a'..='z'`, the first whose cyclic distance the budget still covers taken. O(26 n) |
| `smallest_scan.kara` | the greedy as one `scan` over the characters, the budget left as its state and each step yielding the new letter, collected and joined. O(n) |
| `smallest_recursive.kara` | recursive over the places with the budget left, the rest of the string copied once the budget is spent. O(n) deep |
| `smallest_solution.kara` | a Rust solution as LeetCode's Rust users write it: the string as `into_bytes()` changed in place through `iter_mut`, `k` a `mut` parameter, `String::from_utf8` at the end; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 2000
random letters with k = 2000 and k = 20000, the first 40 letters of
the first and a digest of each; then 20000 random strings of 1 to 30
letters, each with k up to 60, the digests summed and a checksum.
`smallest.py` mirrors the ★ arm, and its output is byte-identical.

```
aaaz aawcd lol
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa 769273164 621908635
20000 random strings: digest sum 9077729902237, checksum 167312136
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every string t of s's length taken in lexicographic
order, its distance from s summed letter by letter the shorter way
round the cycle, and the first within k kept. It draws 2000 random
strings of 1 to 3 letters, each with k up to 20, all before any arm
answers.

| | property |
|---|---|
| P1 | the string is the literal reading's |
| P2 | its distance from s is at most k |
| P3 | one more unit of budget: no larger string |
| P4 | k = 0: s itself |
| P5 | k = 13 per letter: every letter `'a'` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, digest sum 1143397963: checksum
600026466, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same strings, `product` over
the alphabet in order, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only the way down to 'a', never round past 'z' | P1 708, P5 895, P6 708 |
| M2 | ★: half the budget kept after pulling a letter down | P1 451, P2 451, P6 451 |
| M3 | search: the way round the cycle one letter short | P1 418, P2 418, P4 153, P6 418 |
| M4 | search: half the cost charged | P1 895, P2 895, P6 895 |
| M5 | scan: a change to 'a' charged nothing | P1 508, P2 508, P6 508 |
| M6 | scan: an exact budget not spent on 'a' | P1 80, P6 80 |
| M7 | recursive: a budget of 1 not used | P1 186, P6 186 |
| M8 | recursive: the cost not taken from the budget | P1 508, P2 508, P6 508 |
| M9 | solution: only the way down to 'a' | P1 708, P5 895, P6 708 |
| M10 | solution: the walk going on after the budget is spent | P1 534, P2 534, P6 534 |

## Benchmarks

The bench runs the ★ arm on 12 strings of 400000 random letters, built
first, each answered under five budgets 260000 apart starting from
20000 r for string r, in all five languages, every answer's digest
folded into the checksum. Every implementation prints `12 strings of
400000 letters, 5 budgets each: checksum 837227589`.

BENCHTAB

## Verification

All five arms print the same output as `smallest.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The scan arm first built its letter with Rust's `char::from_u32(..)`
and passed the collected `Vec[char]` straight to `String.from_iter`;
`karac check` refused the first with E0236, naming `char.try_from(n)`
with `.ok()` for Rust's `Option`, and the second with E0200 (a `Vec` is
a collection, not an `Iterator`), and `karac fix` wrote
`char.try_from(..).ok().unwrap()` and `letters.into_iter()`. The
recursive arm first passed `s.bytes()` to a `ref Vec[u8]` parameter;
`karac check` refused it with E0200, naming both `.to_vec()` and a
`Slice[u8]` parameter, and `karac fix` applied the copy, `.to_vec()`.
The ★ and search arms checked clean as written. The harness and the
differential first wrote `b as i64` on a `u8` added to an `i64`, which
`karac check` flags as an unnecessary cast (the widening is implicit);
the casts were removed.

LeetCode's Rust template took 8 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; the `mut k` parameter became
`k: i32` with `let mut k = k;`, as E0002 names; `s.into_bytes()` became
`s.bytes().to_vec()`; `String::from_utf8` became `String.from_utf8`;
and in the glue `&String` became `ref String`, `Solution::` became
`Solution.` and the `.clone()` of the argument was dropped. The
`iter_mut` loop writing through `*c` took no edit.
