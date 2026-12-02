# 1886. Determine Whether Matrix Can Be Obtained By Rotation

Given two `n x n` binary matrices `mat` and `target`, return `true` if
it is possible to make `mat` equal to `target` by rotating `mat` in
90-degree increments, or `false` otherwise.

```
mat = [[0,1],[1,0]],             target = [[1,0],[0,1]]             ->  true
mat = [[0,1],[1,1]],             target = [[1,0],[0,1]]             ->  false
mat = [[0,0,0],[0,1,0],[1,1,1]], target = [[1,1,1],[0,1,0],[0,0,0]] ->  true
```

**Constraints:** `n == mat.length == target.length`, `n == mat[i].length
== target[i].length`, `1 <= n <= 10`, `mat[i][j]` and `target[i][j]` are
either `0` or `1`.

The arms are `fn find_rotation(mat: Vec[Vec[i64]], target:
Vec[Vec[i64]]) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `find_rotation.kara` ★ | one pass over the cells, the four turns each kept alive in an `Array[bool, 4]` while every cell so far lands on its match: a quarter turn clockwise takes cell `(i, j)` to `(j, n - 1 - i)`. O(n^2), no matrix built |
| `find_rotation_rotate.kara` | the matrix turned into a new one by a `rotate` function up to three times, compared whole with `==` before each turn. O(n^2) |
| `find_rotation_in_place.kara` | a copy turned in place, a transpose then each row reversed through `iter_mut`, compared before each turn. O(n^2) |
| `find_rotation_iter.kara` | a turn as a closure that collects each new row from a column read bottom up, and the four turns tried by `any`. O(n^2) |
| `find_rotation_solution.kara` | a Rust solution as LeetCode's Rust users write it (the rotate arm's loop, inline), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`true
false true`); seven edges, a single cell against itself and against its
opposite, a 3 by 3 with one cell set against itself and turned once,
twice and three times, and a bent shape against its mirror image, which
no turn makes (`true false true true true true false`); the constraints'
most, a random 10 by 10 against each of its three turns and its mirror
image (`the most: true true true false`); and 3000 random cases of 1 by
1 to 4 by 4, the target a turn of the matrix half of the time and drawn
on its own otherwise (`3000 random cases: 1778 true, checksum
584171420`). `find_rotation.py` mirrors the ★ arm, and its output is
byte-identical; Python's own turn, `zip(*m[::-1])`, agrees with it on
3000 more random cases, half of them a turn with one cell flipped. Every
arm gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: every arm but one and the harness check clean as first
written. The iter arm first wrote its closure as `|m: Vec[Vec[i64]]| ->
Vec[Vec[i64]] { ... }`, which is refused with E0001, as a Kāra closure
does not declare its return type; `karac fix` moves the type onto the
binding, `let turn: Fn(ref Vec[Vec[i64]]) -> Vec[Vec[i64]] = |m:
Vec[Vec[i64]]| { ... }` (2 fixes), and the arm checks clean. The Rust
solution takes 12 fixes by `karac fix`'s count, and its diff is: `struct
Solution {}` added; `Vec<Vec<i32>>` to `Vec[Vec[i32]]` twice;
`vec![vec![0; n]; n]` to `Vec.filled(n, Vec.filled(n, 0))`; and in the
harness, the narrowing closure's return type moved onto its binding as
in the iter arm, and `Solution::` to `Solution.`. The solution takes
`i32`s, so its harness narrows the grids. Every arm's output matches on
the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the matrix turned a quarter at a time about its centre, each
cell's doubled coordinates `(2j - c, c - 2i)` with `c = n - 1` taken to
`(y, -x)`, and compared cell by cell after 0, 1, 2 and 3 turns. It runs
2000 random cases drawn as the harness draws them. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the target turned once more is reached as well, or not at all |
| P3 | the target turns into the matrix exactly when the matrix turns into the target |
| P4 | both matrices seen across their diagonal give the same answer |
| P5 | both matrices with every cell flipped give the same answer, and the matrix reaches itself |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 299742115, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the quarter turn checked against the cell across the diagonal | P1 173, P2 324, P3 349, P4 349, P6 692 |
| M2 | ★: the half turn ruled out from the start | P1 179, P2 364, P6 716 |
| M3 | rotate: the three-quarter turn never tried | P1 200, P2 379, P3 385, P4 385, P6 200 |
| M4 | rotate: each turn a transpose, not a quarter turn | P1 531, P2 442, P6 531 |
| M5 | in place: every pair swapped twice, so the transpose undoes itself | P1 482, P2 402, P4 173, P6 482 |
| M6 | in place: only the first rows compared | P1 274, P2 230, P3 229, P4 230, P6 274 |
| M7 | iter: each new row read top down, a transpose | P1 531, P2 442, P6 531 |
| M8 | iter: the three-quarter turn never tried | P1 200, P2 379, P3 385, P4 385, P6 200 |
| M9 | solution: each turn a mirror, not a quarter turn | P1 482, P2 402, P4 173, P6 482 |
| M10 | solution: only no turn and one quarter turn tried | P1 379, P2 385, P3 385, P4 385, P6 379 |

## Benchmarks

The bench builds 1000 pairs of 10 by 10 grids once, each target the
matrix turned 0 to 3 times and, half of the time, one cell flipped, and
makes 10^6 calls of the ★ arm, each call's pair drawn from the checksum
so far. Each call is handed the grids themselves, not copies. Kāra,
Rust, Go and Python hold each grid as a list of rows; C holds all of
them in two fixed `[1000][10][10]` arrays, which is the C a C programmer
writes and spares it the rows' pointers. It checks clean as first
written. Every implementation prints `1000000 calls: checksum
488383066`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.44 s against Rust's 0.35 s (0.41 s with overflow checks
on), C's 0.17 s and Go's 2.3 s; Python takes 23.7 s.
