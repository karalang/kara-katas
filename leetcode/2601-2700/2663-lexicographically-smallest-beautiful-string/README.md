# 2663. Lexicographically Smallest Beautiful String

A string is beautiful if it consists of the first `k` letters of the
English lowercase alphabet and does not contain any substring of length
2 or more which is a palindrome. You are given a beautiful string `s` of
length `n` and a positive integer `k`. Return the lexicographically
smallest string of length `n`, which is larger than `s` and is
beautiful. If there is no such string, return an empty string.

```
s = "abcz", k = 26  ->  "abda"
s = "dc", k = 4     ->  ""
```

**Constraints:** `1 <= n == s.length <= 10^5`; `4 <= k <= 26`; `s` is a
beautiful string.

## Approaches

| file | mechanism |
|---|---|
| `beautiful.kara` ★ | a string has no palindrome of length 2 or more exactly when every letter differs from the one and the two before it. The last place that can take a larger letter fitting the two before it takes the smallest such, and every place after it takes the smallest letter that fits. O(n k) |
| `beautiful_carry.kara` | an odometer: the string counted up in base k a place at a time, the place being fixed going up by one, carrying to the place before past the last letter and going up again while it equals one of the two before it; once it fits, the next place is reset to the first letter and fixed in turn. O(n k) |
| `beautiful_naive.kara` | every place from the last back and every larger letter there makes a candidate, the places after it given the smallest letter differing from the two before, and the first candidate that passes a check of the whole string is the answer. O(n^2 k) |
| `beautiful_rec.kara` | recursion: `raise` tries the places from the last back, recursing on the place before when no larger letter fits; `fill` gives each place after the raised one its smallest fitting letter, recursing on the next, and `first_fit` finds that letter by recursing on the letters up. Depth: n |
| `beautiful_iter.kara` | iterators: the place to raise is the first of the places from the last back, `rev`, for which `find_map` gets a larger letter that fits from `find`, a letter fitting when `all` of the `take(2)` letters before it differ; the places after are refilled by a `fold`, each the smallest letter `find` gives |
| `beautiful_solution.kara` | LeetCode's Rust template: `String` and `i32` in, `String` out, the letters as bytes from `s.into_bytes()`, the bound `b'a' + k as u8`, an odometer over `usize` places with `&&` and `\|\|`, `String::new()` when the carry runs off the front, and `String::from_utf8(b).unwrap()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five more
(one letter raised, the largest letter alone with no way up, a carry two
places back, the last letter raised past the one before it, and a carry
three places back), then 2000 random beautiful strings of 1 to 8 letters
with k from 4 to 6 and 3 of 2000 letters with k of 4, 5 and 26, as the
number with no answer, the total length of the answers and a checksum of
their letters. `beautiful.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every string of the same
length tried in order and the first past `s` with no palindromic
substring kept, on 3000 random beautiful strings of 1 to 6 letters with
k of 4 or 5, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds nothing
on them.

The template wrote `s.into_bytes()`, `let mut i: usize`,
`String::new()`, `String::from_utf8(b)`, `&&` twice and `||`,
`struct Solution;` and a `Solution::` call. `check` reports 7 errors and
`karac fix` carries the arm in one call, reporting 9 edits. The `::`
paths become `.`, `&&` and `||` become `and` and `or`, and the struct
gets its braces; with them `s.into_bytes()` becomes `s.bytes().to_vec()`,
the owned bytes taken as a copy of the string's, and `usize` becomes
`i64`. `b'a'`, `k as u8`, `b[i] += 1` on a `u8` and the adapter's
`k as i32` stand as Rust wrote them. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the strings of n of the first k letters counted up from `s`
in order, and the first one past `s` that has no palindrome among all
its substrings of length 2 or more, each checked by reversing it, is the
answer, or none when the count runs out. It checks 400 random beautiful
strings of 1 to 5 letters with k of 4 or 5, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | k one larger: an answer still, and no larger |
| P3 | when a letter above `s`'s last differs from the two before it: `s` with its last letter the smallest such |
| P4 | the answer, when there is one: as long as `s`, larger, of letters below k, each differing from the one and the two before it |
| P5 | `s` without its last letter, when the answer changes `s` before its last place: the answer without its last letter |
| P6 | each arm agrees with at least three of the other five |

P3 was first two fitting letters put in front of `s`, the answer being
those two and the answer for `s`. Every arm failed it on 624 checks: the
two letters in front limit what the first two places of `s` may take,
so the answer for `s` need not fit after them. The property was wrong,
not the arms, and it was replaced.

The differential prints `400 strings, 27 with none: checksum 901641997,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal answers were checked against every
string tried in order in Python. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: a place raised by two at least | P1 264, P3 178, P6 264 |
| M5 | ★: the letter k allowed | P1 139, P4 139, P6 139 |
| M6 | ★: the places after left as they were | P1 112, P4 55, P6 112 |
| M7 | carry: only the letter before checked | P1 111, P3 48, P4 111, P6 111 |
| M10 | carry: the carry off the front answered with s | P1 27, P2 27, P4 27, P6 27 |
| M11 | carry: the letter three back checked, not two | P1 153, P3 71, P4 137, P6 153 |
| M12 | naive: the whole-string check blind two back | P1 94, P3 48, P4 94, P6 94 |
| M13 | naive: the places after filled looking one back | P1 32, P5 18, P6 32 |
| M14 | naive: the places tried from the first | P1 256, P2 62, P3 178, P6 256 |
| M17 | rec: the last letter always fitting | P1 58, P2 53, P4 58, P6 58 |
| M18 | rec: the fill started one place late | P1 112, P4 47, P6 112 |
| M19 | rec: the raise skipping a place | P1 81, P5 84, P6 81 |
| M23 | iter: three letters back looked at | P1 75, P3 33, P6 75 |
| M24 | iter: the largest fitting letter raised to | P1 178, P2 261, P3 125, P6 178 |
| M26 | iter: the places after filled with the largest | P1 112, P6 112 |
| M27 | solution: one letter fewer | P1 221, P2 126, P3 95, P4 126, P6 221 |
| M31 | solution: the carry off the front answered with the bytes as they stand | P1 27, P4 27, P6 27 |

P1 and P6 kill all seventeen, P4 ten, P3 eight, P2 five and P5 two.

All thirty-one edits were killed, and none crashed or failed
differently under the two backends. Fourteen are not kept. Seven fail
with the same counts as a kept edit, because the same slip fails alike
in every arm: only the letter before checked, in the ★, rec, iter and
template arms (M1, M20, M22, M28, as M7); only the last place tried in
the ★ arm (M4, as M26); and the places tried from the first, or the
largest letter tried first, in the other of the naive and iter arms
(M25, as M14; M15, as M24). The other seven fail alike in pairs or more
and none of them was kept: the places after filled from b, in the ★,
carry, rec and template arms (M3, M8, M21, M29), and `s` never raised or
the letter itself tried, in the carry, naive and template arms (M9, M16,
M30).

## Verification

Every arm prints the same output as `beautiful.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.28 to 0.59 s under every lane (compile included where there is one),
and the differential 0.65 to 0.96 s.

## Benchmarks

The bench builds a beautiful string of 100000 of the first 4 letters
once from its own generator, then makes 600 passes, each giving every
place from one the generator picks the largest letter that fits, so that
the answer must reach back before that place, asking for the answer and
taking it as the next string; the answer's length, every 1000th letter
and the pass are folded into the checksum. It uses the ★ arm's raise and
fill in all five languages, each pass turning the string into letters
and back as the function's `String` in and out ask. Every implementation
prints `600 passes over a string of 100000 letters: checksum 92925667`,
under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
