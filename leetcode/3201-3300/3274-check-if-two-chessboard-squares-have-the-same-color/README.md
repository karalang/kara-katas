# 3274. Check if Two Chessboard Squares Have the Same Color

You are given two strings, `coordinate1` and `coordinate2`, representing
the coordinates of a square on an 8 x 8 chessboard. Return `true` if
these two squares have the same color and `false` otherwise. The
coordinate will always represent a valid chessboard square. The
coordinate will always have the letter first (indicating its column),
and the number second (indicating its row).

```
coordinate1 = "a1", coordinate2 = "c3"  ->  true
coordinate1 = "a1", coordinate2 = "h3"  ->  false
```

**Constraints:** `coordinate1.length == coordinate2.length == 2`, `'a'
<= coordinate1[0], coordinate2[0] <= 'h'`, `'1' <= coordinate1[1],
coordinate2[1] <= '8'`.

## Approaches

Every step along a rank or a file changes colour, so a square's colour
is the parity of its file plus its rank.

| file | mechanism |
|---|---|
| `color.kara` ★ | the parity of `(file - 'a') + (rank - '1')` from the string's bytes, compared for the two squares. O(1) |
| `color_board.kara` | the board itself: an 8 by 8 table of `bool` filled rank by rank, each square the opposite of its neighbour, and both squares looked up through a closure. O(64) |
| `color_xor.kara` | the character codes straight: `'a'` and `'1'` are both odd, so the low bit of the xor of all four codes is 0 exactly when the colours match. O(1) |
| `color_named.kara` | by name: files a, c, e and g start dark, odd ranks keep a file's colour and even ranks turn it, so each square is named `"dark"` or `"light"` through a `match` and the names compared. O(1) |
| `color_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes()`, the two `u8`s of each square added and the sums' parities compared; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (a square against itself, the long diagonal's ends, and neighbours
on a rank), on one line; then every ordered pair of the 64 squares,
folded bit by bit into a count and a checksum; then 100000 random pairs
folded the same way. `color.py` mirrors the ★ arm, and its output is
byte-identical.

```
[true, false, true, true, false]
4096 pairs: 2048 the same colour, checksum 941048777
100000 random pairs: 49934 the same colour, checksum 750982108
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each square's colour found by walking to it from a1,
which is dark, one file at a time and then one rank at a time, the
colour changing at every step. It runs every ordered pair of the 64
squares, 4096 cases.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the two squares swapped: the same answer |
| P3 | a square against itself: the same colour |
| P4 | the answer is whether both squares match a1 or both do not |
| P5 | the second square moved one file over: the opposite answer |
| P6 | each arm agrees with at least three of the other four |

It prints `4096 pairs, 2048 the same colour: checksum 941048777, 122880
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same pairs, walking with `chr(ord(..) + 1)`, gives
the same count and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: file and rank multiplied, not added | P1 1536, P5 2048, P6 1536 |
| M2 | ★: the first square compared with itself | P1 2048, P5 4096, P6 2048 |
| M3 | board: a rank one colour all along | P1 2048, P6 2048 |
| M4 | board: the answer inverted | P1 4096, P3 4096, P4 4096, P6 4096 |
| M5 | xor: the ranks left out | P1 2048, P6 2048 |
| M6 | xor: the second bit read, not the first | P1 2048, P5 1536, P6 2048 |
| M7 | named: file g starting light | P1 896, P5 1024, P6 896 |
| M8 | named: even ranks keeping the file's colour | P1 2048, P6 2048 |
| M9 | solution: the second square's file counted twice | P1 2048, P2 2048, P3 2048, P4 2048, P5 4096, P6 2048 |
| M10 | solution: the sums compared mod 3 | P1 2042, P4 924, P5 1364, P6 2042 |

## Benchmarks

The bench runs the ★ arm on 4000000 random pairs of the 64 squares, all
drawn before any is answered, in all five languages. Every
implementation prints `4000000 random pairs: 1999702 the same colour,
checksum 864049963`.

BENCHTAB

## Verification

All five arms print the same output as `color.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written: `bytes()` indexed and
subtracted as `u8`s, then cast; a `Vec[Vec[bool]]` filled through an
`if` / `else if` expression and read through a closure that captures it;
`^` and `&` on `i64` codes, with `&` binding tighter than `==` as in
Rust; and a `match` on a `char` with an or-pattern. The literal reading
in the differential first stepped a file with Rust's `(file as u8 + 1)
as char`, which Kāra refuses E_CHAR_AS_NARROW_INT, a `char` being wider
than 8 bits; `karac fix` rewrote it to `file as u32 as u8` (2 fixes, one
for the rank), as the diagnostic's help says.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 8 fixes; a second run found nothing left. `struct Solution {}`
was added; `as_bytes()` became `bytes()`; and in the glue `&String`
became `ref String`, `Solution::` became `Solution.` and the two
`.clone()` calls went, the parameters borrowing. The `u8` additions
`(a[0] + a[1]) % 2`, which stay below 256 for any square, passed as
written.
