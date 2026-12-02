# 3083. Existence of a Substring in a String and Its Reverse

Given a string `s`, find any substring of length `2` which is also
present in the reverse of `s`.

Return `true` *if such a substring exists, and* `false` *otherwise.*

```
s = "leetcode"  ->  true
s = "abcba"     ->  true
s = "abcd"      ->  false
```

**Constraints:** `1 <= s.length <= 100`; `s` consists only of
lowercase English letters.

## Approaches

The two-letter pieces of reverse(s) are the pieces of s read back to
front, so a piece (a, b) of s is in reverse(s) exactly when (b, a) is
also a piece of s; a doubled letter is its own mirror.

| file | mechanism |
|---|---|
| `present.kara` ★ | the pieces in a `Set[(char, char)]`, and `any` piece whose mirror is in the set. O(n) |
| `present_reverse.kara` | as the statement reads: reverse(s) built and each piece of s looked for in it by `contains`. O(n^2) |
| `present_grid.kara` | `seen[a][b]` in a `[[false; 26]; 26]`, set as the walk meets each piece, true as soon as the mirror of the piece just met is set. O(n) |
| `present_windows.kara` | the letters' `windows(2)` against the reversed letters' `windows(2)`, `any` inside `any`. O(n^2) |
| `present_solution.kara` | a Rust solution as LeetCode's Rust users write it: the reverse collected from `chars().rev()`, and each two-byte window of `as_bytes()` looked for in it through `std::str::from_utf8`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The ★ arm walks a `Set`, whose order is the per-process hash order, but
`any` gives the same answer in every order.

Every arm prints the same 3 lines: LeetCode's three examples; the
alphabet once, and followed by its reverse; then 20000 random strings
of 1 to 20 letters from a to b, e or z, how many answer true and a
checksum. `present.py` mirrors the ★ arm with a Python set, and its
output is byte-identical.

```
true true false
false true
20000 random strings: 14994 true, checksum 600211242
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: reverse(s) written out letter by letter, and every
two-letter substring of s compared, letter by letter, with every
two-letter substring of it. It draws 2000 random strings of 1 to 10
letters from a to b, d or z, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | s reversed: the same answer |
| P3 | the first letter written twice at the front: true |
| P4 | every letter moved one on (z to a): the same answer |
| P5 | s followed by its reverse: true |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, 1216 true: checksum 317390736,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading of the same strings, `s[i:i + 2] in s[::-1]`,
gives the same count and checksum. On a failure it prints the first
ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a piece looked up as itself, not its mirror | P1 571, P6 571 |
| M2 | ★: the first piece never gathered | P1 164, P2 167, P3 784, P5 213, P6 164 |
| M3 | reverse: each piece looked for back to front | P1 571, P6 571 |
| M4 | reverse: the pieces looked for in s, not its reverse | P1 571, P6 571 |
| M5 | grid: a piece checked against itself, not its mirror | P1 571, P6 571 |
| M6 | grid: the mirror checked before the piece is set | P1 284, P3 922, P5 213, P6 284 |
| M7 | windows: windows of three letters against windows of two | P1 1216, P3 2000, P5 2000, P6 1216 |
| M8 | windows: the letters left unreversed | P1 571, P6 571 |
| M9 | solution: the string left unreversed | P1 571, P6 571 |
| M10 | solution: windows of one byte | P1 784, P6 784 |

## Benchmarks

The bench builds 100 strings of 100000 letters, every other one
climbing a to z over and over (no piece has its mirror, so the whole
set is built and searched) and the rest random, all first, then
answers each twice by the ★ arm in all five languages, every answer
folded into the checksum: `Set` in Kāra, `HashSet` in Rust, a Go map
keyed by `[2]byte`, a Python set of pairs, and in C a small
open-addressing hash set keyed by the pair, as C has none. Every
implementation prints `100 strings of 100000 letters, 2 rounds:
checksum 797675073`.

BENCHTAB

## Verification

All five arms print the same output as `present.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

`Vec.windows(2)` returns a `Vec` of windows, not an iterator, so the
windows arm's `chars.windows(2).any(..)` was refused with E0236 ("no
method 'any' on type 'Vec': iterator adaptors/terminals require an
explicit `.into_iter()`"); `karac fix` added `.into_iter()` at both
calls. The harness first passed `f"{alphabet}{backwards}"` inside
another f-string's hole, which `karac check` warns is deprecated
(design.md §3); it binds the inner string first. The other three arms
checked clean as written.

LeetCode's Rust template took 9 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `s.as_bytes()` became
`s.bytes()`, `.windows(2)` gained `.into_iter()`, and
`std::str::from_utf8(w)` became `String.from_utf8(w)`; `&String`
became `ref String`, `Solution::` became `Solution.` and the glue's
`s.clone()` was dropped.
