# 2575. Find the Divisibility Array of a String

You are given a 0-indexed string `word` of `n` digits and a positive
integer `m`. The divisibility array `div` of `word` has `div[i] = 1`
when the number `word[0..=i]` is divisible by `m`, and `div[i] = 0`
otherwise. Return it.

```
word = "998244353", m = 3   ->  [1,1,0,0,0,1,1,0,0]
word = "1010",      m = 10  ->  [0,1,0,1]
```

**Constraints:** `1 <= n <= 10^5`; `word` holds only digits `0` to `9`;
`1 <= m <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `divisibility.kara` ★ | each prefix's remainder is the last one's times 10 plus the new digit, taken mod m, so one pass over the bytes keeps it below m and never holds the prefix itself. O(n) |
| `divisibility_digits.kara` | by chars: the digits read with `to_digit` into a `Vec` first, then walked by index in a `while` loop, each remainder kept from the last. O(n) |
| `divisibility_naive.kara` | the statement as written: each prefix's remainder worked out afresh from its first digit, so nothing is carried from one prefix to the next. O(n^2) |
| `divisibility_rec.kara` | recursion: each call takes one digit with the remainder so far carried in, and writes its own place before handing the new remainder on. O(n), n deep |
| `divisibility_iter.kara` | iterators: the bytes `scan`ned with the remainder as the state, each step yielding the new remainder, then each `map`ped to 1 or 0. O(n) |
| `divisibility_solution.kara` | LeetCode's Rust template: `m as i64`, `for b in word.bytes()`, `(b - b'0') as i64`, and `ans.push(if r == 0 { 1 } else { 0 })` into a `Vec::with_capacity(word.len())`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and four
more, then 2000 random words of 1 to 12 digits with m from 1 to 20, 20
of 1 to 1000 digits with m to 60 and 20 with m to 10^9, each set as the
count of divisible places and a checksum. The words in the harness are
capped at 1000 digits so the O(n^2) naive arm stays quick under the MIR
interpreter. `divisibility.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against each prefix converted
to a Python integer and divided, on 20000 random words of 1 to 14
digits with m from 1 to 20 or to 10^9, and the two agreed on all of
them.

## Check and fix

`check` flagged one thing in four of the five Kāra arms as first
written: `(b - b'0') as i64` is an unnecessary cast, since a `u8`
widens to `i64` on its own (W0310), and `karac fix` drops it in one
edit. The digits arm reads `to_digit` and `check` reported nothing on
it.

The template wrote `struct Solution;`, `Vec<i32>`, `Vec::with_capacity`
and a `Solution::` call, with the same `as i64` cast and the wrapper
passing `word.clone()`. `check` reports 4 errors and `karac fix` carries
the arm in one call, reporting 7 edits: the struct gets its braces, the
type is written `Vec[i32]`, the paths are written with `.`, the cast
goes and the clone goes, since the parameter borrows. `for b in
word.bytes()` stands as written. A second call finds nothing on any
arm.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: each prefix of the word parsed as a number with `i64.parse`
and tested against m. It checks 400 random words of 1 to 15 digits, so
every prefix fits an `i64`, with m from 1 to 20 or, one time in four,
to 10^9; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | a 0 put at the front: a 1, then the same answer |
| P3 | m doubled: a place divisible by 2m is divisible by m |
| P4 | m = 9: a place is divisible when its prefix's digits sum to a multiple of 9 |
| P5 | m = 10^k, k from 1 to 3: a place is divisible when the prefix ends in k 0s, or is all 0s |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 words, 391 divisible: checksum 466910704,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the digit read as its byte | P1 143, P2 296, P4 296, P5 143, P6 143 |
| M3 | ★: the remainder times 100 | P1 97, P5 71, P6 97 |
| M4 | ★: a place marked when the remainder is 1 | P1 237, P2 400, P3 7, P4 315, P5 156, P6 237 |
| M7 | digits: the loop stopping one short | P1 45, P4 55, P5 18, P6 45 |
| M9 | digits: the remainder in base 9 | P1 195, P4 319, P5 107, P6 195 |
| M11 | digits: every other digit read | P1 156, P2 184, P4 246, P5 54, P6 156 |
| M12 | naive: each prefix one digit short | P1 388, P4 394, P5 398, P6 388 |
| M13 | naive: each prefix from the second digit | P1 335, P2 335, P4 338, P5 366, P6 335 |
| M15 | naive: a divisible place pushed twice | P1 185, P2 400, P3 135, P4 240, P5 100, P6 185 |
| M17 | rec: the remainder not carried | P1 198, P4 319, P5 124, P6 198 |
| M19 | rec: the digits summed rather than shifted | P1 159, P5 98, P6 159 |
| M20 | rec: a place marked one to the right | P1 174, P2 400, P4 209, P5 88, P6 174 |
| M24 | iter: a nonzero remainder mapped to 1 | P1 400, P2 400, P3 112, P4 400, P5 400, P6 400 |
| M25 | iter: the scan started at 1 | P1 170, P2 345, P4 315, P5 19, P6 170 |
| M26 | iter: the last byte dropped | P1 400, P3 400, P4 400, P5 400, P6 400 |
| M28 | solution: a place marked for an even remainder | P1 347, P3 114, P4 360, P5 375, P6 347 |
| M30 | solution: the bytes walked backward | P1 217, P2 388, P4 284, P5 113, P6 217 |

P1, P5 and P6 kill all seventeen, P4 fifteen, P2 nine and P3 five. The
rec arm's digits summed rather than shifted (M19) passes P4 by
construction, since a digit sum is the remainder mod 9.

All thirty-one first edits were killed, so none was replaced. None
crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Seven fail exactly as a kept
edit: the digits arm's remainder kept as the digit and the iter arm's
state never moving (M8, M22, as M17); the digits arm's nonzero
remainder marked (M10, as M24); the naive arm's last place left out
(M14, as M26); the rec arm's recursion stopping one short (M18, as
M7); the iter arm's old remainder yielded (M23, as M12); and the
template's remainder starting at 1 (M29, as M25). Four fail alike in
pairs: the ★ arm's remainder not taken mod m and the template's taken
mod 10m (M1, M27), and the ★ arm's mod m + 1 and the template's m one
high (M5, M31). Three fail their own way and are left out because their
arm already has three: the ★ arm's first digit skipped (M6), the naive
arm's 0 digit read as 1 (M16) and the rec arm's walk started at the
second digit (M21).

## Verification

Every arm prints the same output as `divisibility.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output for
every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.4 s, except the naive arm at 2.5 s,
and the differential 0.7 s; under `karac __mir-llvm-asan` (compile
included) every arm and the differential take 0.4 to 0.8 s.

## Benchmarks

The bench builds 100 words of 5000 digits once from its own generator,
then makes 200 passes. Each pass asks every word, starting at an offset
the checksum so far picks, with an m from 1 to 1000 the generator
picks, and folds the positions of the divisible places plus the pass
into the checksum. The bench uses the ★ arm in all five languages; the
C mirror allocates a fresh answer array per call, as the others do.
Every implementation prints `200 passes over 100 words of 5000 digits:
checksum 583582415`.

BENCHTAB
