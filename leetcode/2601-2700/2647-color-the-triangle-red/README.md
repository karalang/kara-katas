# 2647. Color the Triangle Red

Given an integer `n`, consider an equilateral triangle
of side length `n` broken up into `n^2` unit
equilateral triangles. The triangle has `n` 1-indexed
rows, row `i` holding `2i - 1` unit triangles with
coordinates `(i, 1)` to `(i, 2i - 1)`. Two unit
triangles are neighbors if they share a side: `(1, 1)`
and `(2, 2)` are neighbors, `(3, 2)` and `(3, 3)` are
neighbors, and `(2, 2)` and `(3, 3)` are not.
Initially all unit triangles are white. Choose `k`
triangles and color them red, then repeatedly choose
a white triangle with at least two red neighbors and
color it red, stopping when no such triangle exists.
Choose the minimum `k` and the `k` triangles to color
initially so that after the algorithm stops, all unit
triangles are red. Return a 2D list of the coordinates
`[i, j]` of the triangles colored red initially; any
minimum set is accepted.

Constraints: `1 <= n <= 1000`.

```
n = 3  ->  [[1,1],[2,1],[2,3],[3,1],[3,5]]
n = 2  ->  [[1,1],[2,1],[2,3]]
```

In the first example, `(2, 2)` has three red neighbors
and turns red, then `(3, 2)` and `(3, 4)` each have two
and turn red, then `(3, 3)`; no choice of 4 initial
triangles fills the triangle. The arms here return a
different minimum set for `n = 3`,
`[[1,1],[2,2],[3,1],[3,3],[3,5]]`, which also fills:
`(2, 1)` and `(2, 3)` each gain two red neighbors, and
then `(3, 2)` and `(3, 4)` do. The three corners
`(1, 1)`, `(n, 1)` and `(n, 2n - 1)` each have only one
neighbor, so they can never turn red by the rule and
belong to every valid initial set. In coordinates, the
neighbors of `(i, j)` are `(i, j - 1)` and `(i, j + 1)`
when in range, plus `(i + 1, j + 1)` below when `j` is
odd (an upward-pointing triangle) or `(i - 1, j - 1)`
above when `j` is even (downward-pointing).

Each arm is a `color_red(n)` function taking `i64` and
returning `Vec[Vec[i64]]`, the coordinates in row
order. The minimum sizes for `n = 1..8` are
`1, 3, 5, 7, 10, 14, 18, 22`.

## Approaches

| file | mechanism |
|---|---|
| `color_triangle_red.kara` ★ | the four-row cycle anchored at the bottom row, plus the apex `(1, 1)`: counting up from row `n`, the phases are every odd position, only position 2, every odd position from 3 on, only position 1, then repeat; row `i` takes phase `(n - i) % 4`, so coordinates are emitted in row order with no sort. O(n^2) out |
| `color_triangle_red_solution.kara` | induction on blocks of four rows: explicit minimum sets for `n <= 4`, and for larger `n` the recursive answer for the top `n - 4` rows plus the bottom four rows seeded directly (position 1 of row `n - 3`, odd positions from 3 of row `n - 2`, position 2 of row `n - 1`, every odd position of row `n`), adding `2n - 1` cells. O(n^2) out |
| `color_triangle_red_brute.kara` | exhaustive set search over bitmasks for `n <= 5`, one bit per unit triangle at `(i - 1)^2 + j - 1`; the three forced corners are seeded for free and combinations of the remaining cells are tried in increasing total size, each tested by bitmask propagation of the rule, so the first size that fills is the proven minimum. Exponential; its harness sweeps are scaled to `n <= 4` with `n = 5` in the fixed list |
| `differential.kara` | the three arms against a literal rule-simulation oracle, six more properties, exhaustive minimality for `n <= 5` |

Probing notes: the idiomatic forms work as written --
`Vec[Vec[i64]]` built by pushing `[i, j]` literals,
lexicographic `sort()` on it (probed, then designed
away by emitting rows in order), ragged
`Vec[Vec[bool]]` rows from `Vec.filled(2 * i - 1,
false)`, `VecDeque[(i64, i64)]` with tuple
destructuring on pop in the oracle, bit operations
`1 << cell`, `&`, `|=` and `&= near - 1` bit-clearing
in the brute arm, and forwarding a `mut ref` chosen
list through the combination recursion. One diagnostic
worth recording: pushing `cells[idx]` out of a
`Slice[Vec[i64]]` is error E0515 (cannot move a
non-`Copy` value out of a collection element), and the
suggested `cells[idx].clone()` is the fix, used in the
differential's subset search. No feature gap found;
nothing here needs a ledger row.

The harness folds each case's side, answer length and
every coordinate into a checksum by
`(check * 131 + got) % 1000000007`. One LCG stream
(`seed = (seed * 1103515245 + 12345) % 2147483648`,
`next = seed / 65536`) from seed 2647 drives both
sweeps of the star and Solution arms, whose outputs
are identical: the fixed `n = 1..5` above; 12 big
triangles of side 200..1000 (`big sweep: 12 triangles
of side 200..1000: total 1171546, checksum 96423837`);
and 2000 random triangles of side 1..40 (`2000 random
triangles: total 302000, checksum 331598635`). The
brute arm's harness is scaled to its exponential
search: the same fixed list, then 12 and 2000
triangles of side 1..4 from the same LCG stream
(`total 44, checksum 278294381` and `total 7886,
checksum 404910052`). `color_triangle_red.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle sharing no construction mechanism
with any of them: it simulates the stated rule
directly, keeping a red-neighbor count per triangle
and a queue of triangles that have just turned red,
and reports whether the whole triangle ends red. The
minimum size is checked exhaustively for `n <= 5` --
every set one smaller than the arms' answer that
contains the three forced corners is enumerated and
none fills (a valid smaller set could be padded to
that size) -- and for larger `n` against the four-row
cycle's count computed phase by phase without building
coordinates. Cases are every `n` from 1 to 60, then 500
random `n` of 1..80 from the harness LCG at seed 2647;
the brute arm and the exhaustive minimality check join
in the deterministic sweep for `n <= 5`.

| | property |
|---|---|
| P1 | both constructions fill the triangle under the literal rule |
| P2 | both have the cycle's size, so the arms agree on size |
| P3 | coordinates are in range, sorted and distinct |
| P4 | the three corners are seeded |
| P5 | for `n <= 5` the brute arm fills at the same size and no set one smaller fills at all |
| P6 | for `n <= 12` the star set is irredundant: removing any one seeded triangle breaks the fill |
| P7 | for `n <= 30` the mirror-image set also fills at the same size |

All 5,093 checks pass: `560 cases: checksum 769144025,
5093 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 16 triangles of side
800..1000 from the LCG at seed 2647, each case's side,
answer length and coordinates folded into the
checksum as in the harness. The mirrors keep the same
four-row cycle emitted in row order and differ only in
the coordinate representation each language reaches
for: `Vec[Vec[i64]]` in Kara, `[i64; 2]` pairs in Rust
and Go, packed `row * 4096 + position` integers in C,
and lists in Python. Every implementation prints `16
random cases: checksum 247590294`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for
every implementation. BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.8
at the start and 1.9 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 246 ms, Rust 72 ms (75 ms with overflow checks on), C
62 ms, and Python 3.17 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors.

The Go mirror
is written but untested -- no Go toolchain on this
machine.
