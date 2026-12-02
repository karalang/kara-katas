# 3078. Match Alphanumerical Pattern in Matrix I

You are given a 2D integer matrix `board` and a 2D character matrix
`pattern`. Where `0 <= board[r][c] <= 9` and each element of `pattern`
is either a digit or a lowercase English letter.

Your task is to find a submatrix of `board` that **matches** `pattern`.

An integer matrix `part` matches `pattern` if we can replace cells
containing letters in `pattern` with some digits (each **distinct**
letter with a **unique** digit) in such a way that the resulting matrix
becomes identical to the integer matrix `part`. In other words,

- The matrices have identical dimensions.
- If `pattern[r][c]` is a digit, then `part[r][c]` must be the **same**
  digit.
- If `pattern[r][c]` is a letter `x`:
  - For every `pattern[i][j] == x`, `part[i][j]` must be the **same**
    as `part[r][c]`.
  - For every `pattern[i][j] != x`, `part[i][j]` must be
    **different** than `part[r][c]`.

Return *an array of length* `2` *containing the row number and column
number of the upper-left corner of a submatrix of* `board` *which
matches* `pattern`*. If there is more than one such submatrix, return
the coordinates of the submatrix with the lowest row index, and in case
there is still a tie, return the coordinates of the submatrix with the
lowest column index. If there are no suitable answers, return* `[-1,
-1]`.

```
board = [[1,2,2],[2,2,3],[2,3,3]], pattern = ["ab","bb"]  ->  [0, 0]
board = [[1,1,2],[3,3,4],[6,6,6]], pattern = ["ab","66"]  ->  [1, 1]
board = [[1,2],[2,1]], pattern = ["xx"]                   ->  [-1, -1]
```

**Constraints:** `1 <= board.length <= 50`; `1 <= board[i].length <=
50`; `0 <= board[i][j] <= 9`; `1 <= pattern.length <= 50`; `1 <=
pattern[i].length <= 50`; `pattern[i][j]` is either a digit represented
as a string or a lowercase English letter.

(At its widest, the bullet `for every pattern[i][j] != x` takes in the
digit cells too. The usual solutions, the Rust one here among them,
compare a letter only with the other letter cells, so a letter may
stand for a digit the pattern also has as a digit; all five arms and
the literal reading in the differential read it that way.)

## Approaches

| file | mechanism |
|---|---|
| `pattern.kara` ★ | every top-left corner in row-major order, the window checked cell by cell against two fixed tables, `[-1; 26]` letter to digit and `[-1; 10]` digit to letter. O(RC hw) |
| `pattern_maps.kara` | the same check with a `Map[char, i64]` and a `Map[i64, char]`, a `match` on the pair of lookups failing the window at the first clash |
| `pattern_first.kara` | the pattern read once into its digit cells, each letter's first place, and the later places of each letter; a window fits when its digits match, every later place holds what the first does, and the first places hold different digits |
| `pattern_find.kara` | the corners as one row-major stream by `flat_map`, and `find` taking the first whose window's (letter, digit) pairs, in a `Set`, pair no letter twice and no digit twice |
| `pattern_solution.kara` | a Rust solution as LeetCode's Rust users write it: the pattern as byte rows by `as_bytes`, two tables per window and a labelled `break 'outer` at the first clash, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; on a 50 x
50 board of random digits, the place of a 4 x 4 window cut at (45, 43)
with some digits put as letters (an earlier window may fit first), and
a 2 x 2 pattern of a's on a board with no two equal neighbours; then
3000 random boards of 1 to 6 by 1 to 6 digits below 2, 4 or 10, each
searched for a pattern cut from it or drawn at random, with how many
are found, the found places' coordinates summed and a checksum over
every answer. `pattern.py` mirrors the ★ arm, and its output is
byte-identical.

```
[0, 0] [1, 1] [-1, -1]
[45, 43] [-1, -1]
3000 random boards: 2063 found, place sum 1675, checksum 922244840
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the first corner in row-major order whose window has
every digit cell equal, and any two letter cells holding the same digit
exactly when they hold the same letter, all pairs compared. It draws
2000 random boards of 1 to 5 by 1 to 5 digits below 2, 4 or 10, each
with a pattern cut from it (digits kept or put as letters a to j) or
drawn at random (digits and letters a to f), all before any arm
answers.

| | property |
|---|---|
| P1 | the place is the literal reading's |
| P2 | every letter moved ten on (a to k, ...): the same place |
| P3 | every digit d, on the board and in the pattern, made 9 - d: the same place |
| P4 | a row of 0s appended to the board: the same place, when one was found |
| P5 | the letters replaced by the digits under them at the place found: the same place |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 boards, 1412 with a place: checksum
421018783, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same boards, by the sets of
letters, digits and (letter, digit) pairs, gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M2 and M9 replace mutants that dropped the
digit-to-letter check from a window's test: a letter meeting a digit
another letter holds already fails the letter-to-digit check, as its
table entry is still unset, so both were equivalent.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a letter bound to a digit another letter holds | P1 74, P6 74 |
| M2 | ★: a digit's letter never recorded | P1 1133, P6 1133 |
| M3 | maps: a new letter bound whatever holds its digit | P1 74, P6 74 |
| M4 | maps: a digit cell then bound as if a letter | P1 469, P6 469 |
| M5 | first: repeated letters never compared | P1 60, P6 60 |
| M6 | first: a digit never marked taken | P1 80, P6 80 |
| M7 | find: two letters on one digit allowed | P1 80, P6 80 |
| M8 | find: the corners walked column by column | P1 53, P4 45, P6 53 |
| M9 | solution: a digit's letter never recorded | P1 384, P6 384 |
| M10 | solution: the last column of corners never tried | P1 796, P6 796 |

## Benchmarks

The bench builds 100 boards of 50 x 50 digits below 10, each with the
pattern of its last 4 x 4 window put all in letters, all first, then
searches each ten times by the ★ arm in all five languages, every place
folded into the checksum. Every implementation prints `100 boards of 50
x 50, 10 rounds: checksum 342021647`.

BENCHTAB

## Verification

All five arms print the same output as `pattern.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Two of my four arms needed `karac fix`, three edits in all. In the
first-places arm, `for (i, j) in heads.iter()` binds copies, so
`at(*i, *j)` was refused with E0209 and fixed to `at(i, j)`; the same
arm's `.all(\|(i, j, d)\| at(*i, *j) == *d)` over a `Vec` of tuples binds
references and keeps its `*`. In the find arm, a Rust-style `move \|c\|`
inside `flat_map` was refused (E_MOVE_NOT_USED: captures are inferred)
and the `move` deleted, and `find(\|(r, c)\| .. *r, *c)` lost its `*`s, as
`find` lends each item as a bare `Self.Item`. `c as u8` from a `char`
is refused with E_CHAR_AS_NARROW_INT, so the arms read a digit by
`to_digit(10)` and a letter by `p as i64 - 'a' as i64`.

LeetCode's Rust template took 33 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `Vec<&[u8]>` of `s.as_bytes()`
became `Vec[Slice[u8]]` of `s.bytes()`; `vec![..]` became `[..]`; `&&`
and `||` became `and` and `or`; `Vec<..>` became `Vec[..]`, `&Vec<..>`
became `ref Vec[..]`, `|&x|` became `|x|`, `Solution::` became
`Solution.`, and the glue's `pattern.clone()` was dropped. The labelled
`'outer: for` with `break 'outer`, `[-1i32; 26]`, `b'0'` and `b'a'`,
and every `as usize` were kept as written.
