# 2697. Lexicographically Smallest Palindrome

You are given a string `s` of lowercase English letters. In one
operation you may replace any character of `s` with another lowercase
letter. Make `s` a palindrome with the minimum number of operations; if
several palindromes need that many, choose the lexicographically
smallest. Return the resulting palindrome.

```
s = "egcfe"  ->  "efcfe"
s = "abcd"   ->  "abba"
s = "seven"  ->  "neven"
```

**Constraints:** `1 <= s.length <= 1000`; `s` consists of lowercase
English letters.

## Approaches

| file | mechanism |
|---|---|
| `palindrome.kara` ★ | two indices walk in from the ends; a mirrored pair that differs costs one operation whichever letter changes, and the smaller letter gives the smaller string, so both become `min` of the two. O(n) |
| `palindrome_half.kara` | by position, nothing changed in place: the answer's letter at i is the smaller of s's letters at i and at its mirror n - 1 - i, the same letter for both of a pair. O(n) |
| `palindrome_naive.kara` | every pair tries all 26 letters, counting the operations each would cost, and keeps the cheapest, the first found, so the smallest, among equal costs. O(26 n) |
| `palindrome_rec.kara` | recursion: the answer for the letters from i to j is the smaller end, then the answer for those between, then the smaller end again; one letter is itself and none is empty. Depth: n / 2 |
| `palindrome_iter.kara` | iterators: the letters `zip`ped with themselves `rev`ersed, so each meets its mirror, `map`ped to the smaller of the two and `collect`ed |
| `palindrome_solution.kara` | LeetCode's Rust template: `String` in and out, the string taken apart with `into_bytes()`, each pair of bytes set to `b[i].min(b[n - 1 - i])` over `0..n / 2`, and put back with `String::from_utf8(b).unwrap()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's three examples and three
more (one letter, a string that falls the whole way, and a palindrome
already), then 2000 random strings of 1 to 12 letters from a to e and 3
of 1000 from a to z, as the count of letters changed and a checksum.
`palindrome.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against the statement read literally, every
palindrome over a to e tried, on all 21844 strings of 1 to 7 letters
from a to d, and the two agreed on all of them.

## Check and fix

The ★, rec and iter arms were written the way Rust spells the smaller of
two letters, `letters[i].min(letters[j])` and `a.min(b)` on `char`s.
Kāra's `min` and `max` are methods on numbers, and a `char` takes the
free `min(a, b)`; `check` said only "no method 'min' on type 'char'",
with no hint and no fix, so the arms could not be carried. That was
B-2026-12-03-15, fixed in kara 33bd2705c9: `check` now names the free
function for a `char`, a `bool` or a string, as it already did for a
tuple, and `karac fix` rewrites each call, two edits apiece. The half
and naive arms compare with `<` and `!=` and `check` flagged nothing on
them.

The template reports 3 errors, and `karac fix` carries it in one call,
reporting 4 edits: `String::from_utf8` and `Solution::` take Kāra's `.`
path, `struct Solution;` becomes `struct Solution {}`, and
`s.into_bytes()` becomes `s.bytes().to_vec()`. `b[i].min(..)` on two
`u8`s stays, as `min` is a method on numbers. A second call finds
nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every palindrome of the string's length over the letters a
to f is built from its first half, the fewest letters changed wins, and
the smallest of those is the answer. It checks 400 random strings of 1
to 8 letters from a to e, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the answer reads the same backwards |
| P3 | for the string reversed, the answer is the same |
| P4 | given the answer as the string, an arm gives it back |
| P5 | with every letter one later in the alphabet, every letter of the answer is one later |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 strings, 683 letters changed: checksum
752564299, 14400 checks over 6 arms: 0 failures` under every lane in
Verification; the count and checksum of the literal answers were checked
against the same reading in Python. On a failure it prints the first ten
and then the count by property. Writing it, `check` caught a `u32` cast
to `char` (E_INT_AS_CHAR, which asks for `char.try_from`) and six
`s.clone()`s passed where the arms only borrow.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M4 | ★: each letter paired with the one before its mirror | P1 336, P2 332, P3 331, P6 336 |
| M5 | ★: the left letter given the right one | P1 220, P2 220, P3 332, P4 220, P6 220 |
| M6 | ★: every other pair skipped | P1 219, P2 219, P3 219, P6 219 |
| M8 | half: the last letter dropped | P1 400, P2 273, P4 358, P6 400 |
| M9 | half: the string kept as it is | P1 332, P2 332, P3 332, P6 332 |
| M11 | half: a matching pair made a | P1 234, P4 260, P5 279, P6 234 |
| M12 | naive: a cost of 1 never beating the start | P1 254, P3 332, P6 254 |
| M15 | naive: a never tried | P1 230, P5 230, P6 230 |
| M16 | naive: the right letter counting twice | P1 220, P3 332, P6 220 |
| M17 | rec: the middle letter dropped | P1 199, P6 199 |
| M19 | rec: the right end kept | P1 220, P2 220, P3 332, P6 220 |
| M21 | rec: an empty middle as a | P1 201, P5 201, P6 201 |
| M22 | iter: the larger letter kept | P1 332, P6 332 |
| M25 | iter: each letter met with its mirror's neighbour | P1 400, P3 300, P4 358, P6 400 |
| M26 | iter: only the first half and the middle | P1 312, P2 265, P4 300, P6 312 |
| M30 | solution: each pair one letter later | P1 358, P4 358, P6 358 |
| M31 | solution: the middle letter set to a | P1 155, P5 199, P6 155 |

P1 and P6 kill all seventeen, P3 eight, P2 seven, P4 six and P5 four.
The larger letter kept (M22) is a palindrome, the same whichever way the
string is read, and changes no more letters than the answer, so only the
literal reading sees it. Keeping one side's letter instead of the
smaller makes a palindrome too, but a different one for the string
reversed (P3: M5, M12, M16, M19). A letter lost or a pair misread shows
as an answer that is not a palindrome (P2) or that is not a fixed point
(P4); and an edit that writes a letter the string did not have, `a` or
one past it, breaks the shift by one (P5: M11, M15, M21, M31).

All thirty-one edits were killed, and none crashed or failed
differently under the two backends. Fourteen are not kept. Thirteen fail
with the same counts as another edit: the larger letter kept in the ★,
half, rec and template arms and the naive arm's last cheapest kept
(M1, M7, M18, M27, M13, as M22, all P1 332 and P6 332, since the last
cheapest letter is the larger one); the innermost pair left in the ★
arm and, for an even length, in the naive arm (M2, M14), which fail
alike; the ★ arm's left letter alone changed, as M19 (M3); the half arm's
first letter dropped and the iter arm's, as M8 (M10, M24); the rec arm's
first letter left out, as M25 (M20); each letter met with itself, as M9
(M23); and the template's left byte given the right one, as M5 (M29).
The template's innermost pair left (M28) is distinct, but that arm had
its two.

No edit was replaced.

## Verification

Every arm prints the same output as `palindrome.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.24 to 0.54 s under every lane (compile included where there is one);
the differential takes 0.46 to 1.1 s, except under `karac __mir-run`,
4.1 s, as the literal reading builds every palindrome of the length.

## Benchmarks

The bench builds 100000 random letters once, then makes 1000 passes,
each changing 1000 letters at places the generator picks, asking for the
palindrome, and folding 100 of its letters, at places the generator
picks, and the pass into the checksum. It uses the ★ arm in all five
languages: Kāra, Rust and Go turn the string into a list of `char`s or
runes and back as the arm does, and C copies it into a new byte buffer.
Every implementation prints `1000 passes over 100000 letters: checksum
898018416`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
