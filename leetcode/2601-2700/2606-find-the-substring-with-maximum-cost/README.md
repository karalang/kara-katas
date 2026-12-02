# 2606. Find the Substring With Maximum Cost

You are given a string `s`, a string `chars` of distinct characters and
an integer array `vals` of the same length as `chars`. The cost of a
substring is the sum of the values of each character in the substring;
the cost of an empty string is 0. The value of a character is its index
in `chars`' `vals` if it appears in `chars`, and otherwise its position
in the alphabet, 1-indexed (`'a'` is 1, `'z'` is 26). Return the maximum
cost among all substrings of `s`.

```
s = "adaa", chars = "d", vals = [-1000]          ->  2
s = "abc", chars = "abc", vals = [-1,-1,-1]      ->  0
```

**Constraints:** `1 <= s.length <= 10^5`; `s` consists of lowercase
English letters; `1 <= chars.length <= 26`; `chars` consists of distinct
lowercase English letters; `vals.length == chars.length`; `-1000 <=
vals[i] <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `cost.kara` ★ | every letter's value goes into a table of 26, its place in the alphabet unless `chars` revalues it. Then Kadane's walk: the best substring ending here extends the best one ending at the letter before or starts afresh, and a substring that falls below nothing is dropped for the empty one. O(n + 26) |
| `cost_prefix.kara` | prefix sums: a substring's cost is the prefix sum at its end less the one at its start, so the best ending here takes away the least prefix sum seen so far (the empty prefix's 0 among them). Letter values from a `Map`. O(n) |
| `cost_naive.kara` | every substring by its start and end, its cost summed as the end moves, each letter's value found by searching `chars` for it. O(n^2 + n m) |
| `cost_rec.kara` | recursion: the walk from letter i on carries the best substring ending just before i and the best seen so far, and returns the best seen once past the end. n deep |
| `cost_iter.kara` | iterators: the letter values by `zip` over `chars` and `vals` into a table, then Kadane's walk as a `fold` over the letters carrying (best ending here, best so far) |
| `cost_solution.kara` | LeetCode's Rust template: `String` and `Vec<i32>` in, `i32` out, a `[i32; 26]` table filled through `as_bytes` and `(b - b'a') as usize`, and Kadane's walk with `std::cmp::max`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (no letter revalued, every letter worth less than nothing, a dear
letter between two cheap ones, and a letter revalued upward), then
2000 random strings of 1 to 12 letters from the first 5 and 5 strings
of 3000 letters from all 26, each with letters revalued at random from
-1000 to 1000, each as a total of the answers and a checksum. `cost.py`
mirrors the ★ arm and its output is byte-identical. The mirror was
checked against a brute force that sums every substring's cost from
scratch, on the harness's 2000 short strings, 5000 more random strings
of up to 10 letters with up to five revalued from -30 to 30, and the six
fixed cases, and the two agreed on all of them.

The harness first built each random `chars` with `String.insert`, to
put the letters in a random order. `check` refuses it (E0236: a
`String` is not edited by position; collect its characters into a
`Vec[char]`), a choice of the language, so the harness builds a
`Vec[char]` and collects it into the `String`.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `Vec<i32>`, `for (i, &b) in chars.as_bytes().iter()`,
`for &b in s.as_bytes()`, `std::cmp::max`, `struct Solution;`, a `|&v|`
closure and a `Solution::` call with an `as i64`. `check` reports 8
errors and `karac fix` carries the arm in one call, reporting 14 edits:
the generic brackets take Kāra's spelling, `as_bytes()` becomes
`bytes()` and the `&` leaves the patterns, `std::cmp::max` loses its
path, the struct gets its braces, the `::` path becomes `.` and the `as
i64` widening goes. It also writes `let mut best: i32 = 0;` and `let mut
here: i32 = 0;`, so the walk's sums are `i32` as the table is. The `[0i32;
26]` table and the `(b - b'a') as usize` indices stand. A second call
finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every substring by its start and end, its cost the sum of
its letters' values, each letter's value its entry in `vals` if it is in
`chars` and its place in the alphabet if not, and the empty substring's
cost 0; the most of them. It checks 400 random strings of 1 to 8 letters
from the first 6, with some of the first 8 letters revalued from -10 to
10, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the string reversed: the same answer |
| P3 | every letter revalued at twice its value: twice the answer |
| P4 | `chars` and `vals` both in reverse order: the same answer |
| P5 | the string twice, with a `z` worth -1000000 between: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 strings, total 5836: checksum 902156289,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
Python mirror. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the revalued letter given the next letter's value | P1 199, P3 374, P4 132, P5 226, P6 199 |
| M5 | ★: a substring dropped below 1 | P1 85, P2 89, P3 85, P5 315, P6 85 |
| M6 | ★: revalued letters left at their place | P1 245, P3 400, P5 400, P6 245 |
| M7 | prefix: the least prefix taken before the empty one counts | P1 315, P2 270, P5 315, P6 315 |
| M8 | prefix: the empty substring not counted | P1 16, P6 16 |
| M9 | prefix: the largest prefix kept instead of the least | P1 336, P2 75, P6 336 |
| M13 | naive: substrings ending before the last letter | P1 312, P2 270, P5 312, P6 312 |
| M14 | naive: substrings starting at the first letter only | P1 59, P2 94, P6 59 |
| M16 | naive: each substring's cost doubled for its first letter | P1 383, P2 247, P6 383 |
| M17 | rec: the best not carried | P1 63, P2 94, P6 63 |
| M19 | rec: each letter counted twice | P1 383, P6 383 |
| M20 | rec: letters valued one more than their place | P1 361, P3 361, P6 361 |
| M24 | iter: vals paired one letter late | P1 230, P3 377, P4 223, P5 399, P6 230 |
| M25 | iter: only the first 5 letters walked | P1 130, P2 133, P6 130 |
| M26 | iter: the best taken before the letter | P1 339, P2 247, P5 400, P6 339 |
| M30 | solution: a revalued letter worth one more | P1 185, P3 347, P6 185 |
| M31 | solution: the walk starting worth 1 | P1 325, P2 78, P3 325, P6 325 |

P1 and P6 kill all seventeen, P2 ten, P3 and P5 seven each, and P4
two: P4 sees only the edits that pair a letter of `chars` with the
wrong value (M2, M24).

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept, and each
fails with the same counts as a kept edit, because the same slip fails
alike in every arm: letters valued from 0 or one more (M1, M10, M27, as
M20); a substring never dropped, or a prefix taken whole (M3, M11, as
M14); the best only taken at the end, or the walk's
last value returned (M4, M15, M23, M28, as M17); a substring dropped
below 1 (M29, as M5); revalued letters left at their place (M12, as
M6); and a walk that misses the first letter (M18, M22, as M7) or the
last (M21, as M13).

Five edits were replaced before this run. Three were equivalent: the
prefix arm's least prefix updated before the best is read (the best is
then at least 0, as it is anyway), the rec arm's best compared with the
substring before it is dropped below 0 (the best is never below 0), and
the iter arm's walk from the end (Kadane's walk over the reversed
string has the same best). Two failed with the same counts as a kept
edit: the iter arm's substring never dropped (as M14) and the
template's revalued letters left at their place (as M6). Their places
went to M8, M19, M22, M25 and M30.

## Verification

Every arm prints the same output as `cost.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.28 to 0.52 s under every lane (compile included where there is one),
except the naive arm, which sums every substring of five 3000-letter
strings and takes 6.9 s under `karac __mir-run` and 1.3 s under `karac
__mir-llvm-asan`; the differential takes 0.55 to 0.7 s, and 1.4 s under
`karac __mir-run`.

## Benchmarks

The bench builds a string of 100000 letters once from its own
generator, then makes 2000 passes, each revaluing every letter with
chance one in four at -1000 to 1000 and asking the best cost, and folds
every answer plus the pass into the checksum. It uses the ★ arm's table
and walk in all five languages. Every implementation prints `2000
passes over 100000 letters: checksum 296563744`, under both a
`KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
