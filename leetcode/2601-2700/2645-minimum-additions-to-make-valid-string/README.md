# 2645. Minimum Additions to Make Valid String

Given a string `word` to which you can insert letters "a", "b" or "c"
anywhere and any number of times, return the minimum number of letters
that must be inserted so that `word` becomes valid. A string is called
valid if it can be formed by concatenating the string "abc" several
times.

```
word = "b"    ->  2
word = "aaa"  ->  6
word = "abc"  ->  0
```

**Constraints:** `1 <= word.length <= 50`; `word` consists of letters
"a", "b" and "c" only.

## Approaches

| file | mechanism |
|---|---|
| `additions.kara` ★ | a new copy of "abc" starts wherever a letter is not after the one before it, and each of the k copies needs 3 letters, so the answer is 3k minus the length. O(n) |
| `additions_walk.kara` | a walk along "abcabc...": the letter expected next cycles a, b, c, and while the word's letter is not it, one is added and the cycle moves on; the letters still owed after the last are added too. O(n) |
| `additions_naive.kara` | the statement read literally: letters can only be added, so the word can become k copies of "abc" exactly when it is a subsequence of them; k is tried from 1 up, and the first that holds needs 3k minus the length. O(n^2) |
| `additions_rec.kara` | recursion over the letters with the letter expected next: a match moves both on, a mismatch adds the expected letter and moves the cycle on alone, and the letters owed are added at the end. Depth: about 3n |
| `additions_iter.kara` | iterators: `zip` pairs each letter with the next, `filter` and `count` give the places where a new copy starts, and the answer is 3 per copy minus the length |
| `additions_solution.kara` | LeetCode's Rust template: `String` in, `i32` out, `word.as_bytes()`, a `vec![0i32; n + 1]` table filled over `1..=n`, where a letter after the one before it costs one fewer than starting a new copy, and `&&`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more (the letters backwards, "abc" twice, a gap in the middle, and two
copies that each lack a letter), then 2000 random words of 1 to 10
letters and 3 of 50, as a total of the answers and a checksum.
`additions.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a brute force that finds the fewest copies of
"abc" the word is a subsequence of, on 5000 random words of 1 to 12
letters, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `&&`, `struct Solution;` and a `Solution::` call.
`check` reports 3 errors and `karac fix` carries the arm in one call,
reporting 6 edits: `&&` becomes `and`, the struct gets its braces and
the `::` path becomes `.`, and on its second round `word.as_bytes()`
becomes `word.bytes()`, the `vec!` becomes `Vec.filled(n + 1, 0i32)` and
the adapter's `as i64` goes, as the `i32` result widens. The `1..=n`
range stands. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the fewest copies of "abc" the word can be grown into, found
by trying every count and matching each letter to the earliest place it
fits. It checks 400 random words of 1 to 10 letters, all drawn before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | "abc" added to the end: the same answer |
| P3 | the word written twice: twice the answer, less 3 when its first letter comes after its last |
| P4 | every letter doubled: the answer plus twice the length |
| P5 | the word reversed, a and c swapped: the same answer |
| P6 | each arm agrees with at least three of the other five |

The harness first passed `word.clone()`, `longer.clone()` and four more
copies to the arms and the literal reading. `check` warns on all six
(W0300: the parameter only borrows, so the copy is wasted), and `karac
fix` drops the six `.clone()`s in one call.

The differential prints `400 words, total 2626: checksum 390112559,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against
Python. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a repeated letter not starting a copy | P1 282, P2 138, P3 149, P4 400, P6 282 |
| M2 | ★: the second letter never compared | P1 243, P2 43, P3 286, P4 157, P5 138, P6 243 |
| M6 | ★: each letter compared with the first | P1 217, P2 278, P3 134, P4 193, P5 227, P6 217 |
| M7 | walk: the letters owed at the end never added | P1 270, P2 270, P3 270, P5 286, P6 270 |
| M8 | walk: each addition counted twice | P1 380, P2 270, P3 270, P4 400, P5 286, P6 380 |
| M11 | walk: a match not moving the cycle on | P1 354, P2 400, P3 187, P4 400, P5 197, P6 354 |
| M12 | naive: any place fitting any letter | P1 335, P3 220, P4 400, P6 335 |
| M13 | naive: the copies tried from 2 | P1 60, P2 60, P3 60, P4 60, P6 60 |
| M14 | naive: the copies spelt "bac" | P1 158, P2 268, P3 88, P5 179, P6 158 |
| M17 | rec: the last letter never read | P1 400, P2 282, P3 400, P4 118, P5 138, P6 400 |
| M19 | rec: the walk starting at b | P1 400, P3 400, P5 196, P6 400 |
| M20 | rec: a mismatch moving the cycle back | P1 315, P2 270, P3 270, P4 400, P5 286, P6 315 |
| M23 | iter: each letter paired with the one two on | P1 257, P2 247, P3 279, P4 312, P6 257 |
| M25 | iter: a rising letter starting a copy | P1 223, P2 400, P3 251, P6 223 |
| M26 | iter: each letter paired with itself | P1 400, P2 400, P3 266, P6 400 |
| M29 | solution: a continued copy costing nothing less | P1 290, P2 400, P3 134, P6 290 |
| M30 | solution: the second letter never continuing | P1 114, P3 114, P4 114, P5 138, P6 114 |

P1, P3 and P6 kill all seventeen, P2 fourteen, P4 eleven and P5 ten.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Four fail in ways of their own but would give their arm a fourth: the ★
arm's length never taken off (M4), the naive arm's counts tried two at a
time (M15) and its last letter allowed to miss (M16), and the template's
new copy costing 3 (M27). Ten fail with the same counts as another edit,
because the same slip fails alike in every arm: a repeated letter not
starting a copy (M22, M28, as M1); a rising letter starting one (M5, as
M25); the copies counted from 0 and the first copy not counted (M3,
M24), which fail alike and are both left out; the letters owed at the
end never added or miscounted (M9, as M7); the walk starting at b (M10,
as M19); each addition counted twice (M18, as M8); a match not moving
the cycle on (M21, as M11); and the last letter never answered (M31, as
M17).

Two edits to the rec arm were replaced before the final run, because
they failed with the same counts as the walk arm's M7, so the rec arm
could not keep three of its own: nothing owed at the end, and the
letters owed miscounted. Their places went to M17 and M20.

## Verification

Every arm prints the same output as `additions.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.20 to 0.47 s under every lane (compile included where there is one),
and the differential 0.52 to 0.92 s.

## Benchmarks

The bench builds a word of 1000000 letters once from its own generator,
then makes 150 passes, each changing 100 letters the generator picks and
asking for the additions, and folds every answer plus the pass into the
checksum. It uses the ★ arm's count of copies in all five languages; as
a pass changes letters in place, the word is held as its letters (`char`
in Kāra, bytes in C, Rust and Go, and a list in Python) rather than as a
string. Every implementation prints `150 passes over 1000000 letters:
checksum 957854472`, under both a `KARAC_AUTO_PAR=0` build and a default
one.

BENCHTAB
