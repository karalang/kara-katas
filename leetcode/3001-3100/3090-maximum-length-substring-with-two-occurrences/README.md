# 3090. Maximum Length Substring With Two Occurrences

Given a string `s`, return the **maximum** length of a substring such
that it contains *at most two occurrences* of each character.

```
s = "bcbbbcba"  ->  4
s = "aaaa"      ->  2
```

**Constraints:** `2 <= s.length <= 100`; `s` consists only of lowercase
English letters.

## Approaches

If a substring has no letter more than twice, neither has any substring
of it, so the longest one ending at each place starts at the earliest
place that keeps every count at two or less, and that start never moves
back as the end moves on.

| file | mechanism |
|---|---|
| `window.kara` ★ | a sliding window over the bytes with counts in `[0; 26]`; each new letter joins, and while it has three copies the window gives up its first letter. O(n) |
| `window_brute.kara` | from every start, the substring grown a letter at a time with fresh counts until a letter's third copy stops it. O(n^2) |
| `window_last.kara` | the last two places of each letter in two `[-1; 26]` arrays; the start is pushed past the older of the new letter's last two places, never back. O(n) |
| `window_map.kara` | the window's counts in a `Map[char, i64]`, each char counted in by `entry` and the window's first char counted out, its key removed at zero, while the new char has three copies. O(n) |
| `window_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s.as_bytes()`, counts in `[0; 26]` indexed by `(b - b'a') as usize`, and the answer kept as `(r - l + 1) as i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; the
alphabet over and over and one letter over and over, 100000 letters
each; then 20000 random strings of 1 to 60 letters from a to b, e or z,
the lengths summed and a checksum. `window.py` mirrors the ★ arm, and
its output is byte-identical.

```
4 2
52 2
20000 random strings: length sum 200272, checksum 272376916
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring `s[i..=j]` written out, each of its
letters counted in it, and the longest with no letter more than twice
kept. It draws 2000 random strings of 1 to 30 letters from a to b, d or
z, all before any arm answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | s reversed: the same length |
| P3 | every letter moved one on (z to a): the same length |
| P4 | s written twice: no shorter |
| P5 | at least the smaller of 2 and n, at most the smaller of 52 and n |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, length sum 15289: checksum
377642387, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same strings, over every
slice and `count`, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: three copies of a letter allowed | P1 1495, P6 1495 |
| M2 | ★: the first letter never joining the window | P1 1001, P2 436, P5 66, P6 1001 |
| M3 | brute: a letter stopping at its second copy | P1 1798, P5 27, P6 1798 |
| M4 | brute: each substring one letter short | P1 2000, P5 131, P6 2000 |
| M5 | last: the start allowed to move back | P1 1375, P2 654, P6 1375 |
| M6 | last: the newest place recorded before the older one moves | P1 1798, P5 27, P6 1798 |
| M7 | map: a letter stopping at its second copy | P1 1798, P5 27, P6 1798 |
| M8 | map: a new char counted from 1 | P1 1798, P5 27, P6 1798 |
| M9 | solution: a byte stopping at its second copy | P1 1798, P5 27, P6 1798 |
| M10 | solution: the last window kept, not the longest | P1 963, P2 1162, P6 963 |

## Benchmarks

The statement stops at 100 letters; the bench runs the ★ arm far past
that. It builds 12 random strings of 1000000 letters, the first from 4
letters and each next from 2 more, up to 26, all first, then answers
each once in all five languages, every answer folded into the
checksum. Every implementation prints `12 strings of 1000000 letters:
checksum 509152330`.

BENCHTAB

## Verification

All five arms print the same output as `window.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

`String.bytes()` returns a slice, not an iterator, so the ★ arm's
`s.bytes().collect()` and the last-two arm's `s.bytes().enumerate()`
were refused with E0236 ("iterator adaptors/terminals require an
explicit `.iter()`"), and `karac fix` added `.iter()` to each. The
brute and map arms checked clean as written.

LeetCode's Rust template took 7 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `s.as_bytes()` became
`s.bytes()`; `let mut ans = 0` was annotated `ans: i32`, as the answer
is kept with `as i32`; `&String` became `ref String`, `Solution::`
became `Solution.`, the glue's `s.clone()` was dropped, and so was its
`as i64` on the `i32` answer.
