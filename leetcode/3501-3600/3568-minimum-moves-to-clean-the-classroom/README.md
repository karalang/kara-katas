# 3568. Minimum Moves to Clean
the Classroom

You are given a classroom grid as a
list of strings. `S` is the start cell
(exactly one), `L` is a piece of
litter (at most ten), `R` is an energy
reset cell, `X` is an obstacle, and
`.` is an empty cell. You start on `S`
with full energy: the capacity is the
given `energy`. Each move to a four-
neighbour (up, down, left, right)
costs one energy, and you cannot move
with zero energy. Entering an `R` cell
refills your energy to full, even when
that move spent your last unit, and
reset cells are reusable. Stepping on
an `L` collects it. Return the minimum
number of moves needed to collect
every piece of litter, or `-1` if it
is impossible. With no litter the
answer is `0`.

```
classroom = ["S.", "XL"], energy = 2
  -> 2
classroom = ["LS", "RL"], energy = 4
  -> 3
classroom = ["L.S", "RXL"], energy = 3
  -> -1
```

In the first example, walk right then
down onto the litter, spending both
units. In the second, collect one
litter, step on the reset to refill,
then collect the other, in three
moves. In the third, the obstacles
seal the lower litter off from every
reachable cell, so there is no route
at any energy.

**Constraints:** `1 <= m, n <= 20` for
the `m x n` grid, `1 <= energy <= 50`,
exactly one `S`, and at most ten `L`
cells. Each arm is `fn
min_moves(classroom: ref Vec[String],
energy: i64) -> i64` (the solution arm
as `Solution.min_moves`; the brute arm
as `min_moves_brute`), keeping
LeetCode's own method name
(`minMoves`) for the question. The
arms also answer `-1` for an empty
grid or empty first row, and `0`
whenever there is no litter, as
generalities.

## Approaches

The state that matters is where you
are, which litter you hold, and how
much energy is left; moves are
uniform-cost, so every arm is a
breadth-first search or an enumeration
in increasing move count, and they
differ in how much of that state they
merge. The star arm merges energy by
dominance, the Solution arm keeps
exact states, and the brute arm merges
nothing across branches, so the
differential can check all three
against an independently coded
frontier oracle. All arms parse the
strings once into flat kind codes (0
empty, 1 start, 2 litter, 3 reset, 4
obstacle) and a litter index per
litter cell, so a mask bit names each
piece of litter.

| file | mechanism |
|---|---|
| `min_moves.kara` ★ | BFS over (cell, mask) carrying energy left, with best-energy dominance: a state is pruned when the same (cell, mask) was already enqueued with at least as much energy, since that earlier state has no more moves and no less energy, so every continuation feasible from the new state is feasible from it in no more total moves; `best[(cell << nl) \| mask]` records the best energy enqueued |
| `min_moves_solution.kara` | the Solution template's arm: BFS over the exact state (cell, energy left, mask) with a `Set[i64]` of visited states encoded as `((cell * (capacity + 1) + energy) << nl) \| mask`; visits differing only in energy left are distinct states and both expand |
| `min_moves_brute.kara` | the statement literally: iterative-deepening DFS enumerating every walk of at most `limit` moves for `limit = 0, 1, 2, ...`, checking whether the walk's mask is full, with the only prune that an exact state already on the current path is not re-entered; the limit stops at the number of exact states, `m * n * (capacity + 1) * 2^nl`, beyond which the answer is `-1` |
| `differential.kara` | the three arms against an independent oracle (level-by-level frontier expansion over exact states encoded mask-first, directions in reverse order, distance kept as the frontier level) and fifteen properties |

Idiomatic probing notes. Probed and
working as written: `VecDeque` of
tuples -- `let mut queue:
VecDeque[(i64, i64, i64, i64)] =
VecDeque.new()`, `push_back((cell,
mask, energy, 0))`, and `let (cell,
mask, e, d) = queue.pop_front()
.unwrap()`; `Set[i64]` with `insert`,
`contains` and `remove` for the exact
visited set and the brute arm's path;
`classroom[i].chars().collect()`
collected into a `Vec[char]` for
parsing, and the reverse,
`row.iter().collect()` into a
`String`, with `grid.iter().map(|r|
r.iter().collect()).collect()` turning
a `Vec[Vec[char]]` back into rows;
`Vec.filled(n, '.')` for char rows; a
`Vec[(Vec[String], i64)]` of harness
cases read as `cases[i].0` and
`cases[i].1`; and `(1 << nl) - 1` full
masks with `mask | (1 << litter[v])`
collection. Diagnostics met while
probing, quoted exactly: binding `let
ch = rows[0].chars();` and using it as
a vector fails with `error[E0236]: no
method 'len' on type 'StrChars'`,
`error[E0275]: 'StrChars' does not
support indexing with []`, and
`error[E0200]: 'ch' is used as a
'Vec[char]': collect the iterator into
one with '.collect()'`, so the rows
are collected up front; indexing a
string, `s[0]`, fails with
`error[E0268]: String does not support
indexing with []` (its help offers
`s.char_at(i)`, returning
`Option[char]`, or `s.bytes()[i]`,
both probed working but not needed
once rows are collected);
`String.from_chars(row)` fails with
`error[E0236]: no associated function
'from_chars' on type 'String'`, so
rows are built by collecting an
iterator of chars instead; and a
writing receiver spelled `mut self` in
the differential's tally fails with
`error[E0001]: 'mut self' is Rust
syntax -- a receiver that writes is
'mut ref self'`. No silent workarounds
were needed: every construct in the
arms is the natural spelling probed
above.

All three arms print the same 3 lines.
The first line is the three examples
above (`2`, `3`, `-1`) plus extras:
`["S"]` energy 1 (no litter), `["SL"]`
energy 1 (the last unit collects),
`["S.L"]` energies 2 and 1, `["SRL"]`
energy 1 (the reset refills after the
last unit), `["LS", "RL"]` energies 1
and 2, `["S.R.L"]` energies 2 and 1,
`["S", "L"]` energy 1, `["SX", "XL"]`
energy 5 (litter sealed off), `["S..",
"XX.", "L.."]` energies 6 and 5 (the
long way round), `["LSL"]` energies 3
and 2 (backtrack past the start),
`["S."]` energy 3 (no litter) and
`["LRSRL"]` energy 2 (the same reset
reused on both sides), in order: `2 3
-1 0 1 2 -1 2 -1 3 4 -1 1 -1 6 -1 3 -1
0 6`; a big case folding every 3x3
with the start in the centre, one
litter, one obstacle and one reset on
distinct other cells, at energies 1..4
(1344 cases) (`big case: checksum
735338332`); and 1000 random cases
from the LCG (seed `3568`: a shape
drawn from eight small shapes of at
most nine cells, 0..3 litter, energy
1..6, the cells shuffled by Fisher-
Yates draws with the start and litter
placed first, and each remaining cell
an obstacle with probability 2/10, a
reset with probability 1/10, else
empty, small enough for the brute
arm's literal enumeration) (`1000
random cases: checksum 578824038`).
Every checksum folds the answer as
`check = (check * 131 + got + 1) %
1000000007`, the `+1` keeping `-1`
answers distinct in the fold.
`min_moves.py` mirrors the ★ arm with
the identical search order and
generation, and its output is byte-
identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: a level-by-level frontier
expansion over exact states encoded
the other way round, `((mask * cells +
cell) * (capacity + 1) + energy)`,
expanding directions in reverse order
(left, down, right, up), with the
distance kept as the frontier level
rather than stored per state. No
dominance table (the star arm), no
queue of tuples with a visited set
keyed cell-first (the Solution arm),
no walk enumeration (the brute arm).
Cases are the structured harness
cases, two sealed-litter cases, the
big-case sweep, and 1000 random cases
from the LCG (seed `3568`, the same
generation as the harness).

| | property |
|---|---|
| P1 | every arm agrees with the frontier oracle |
| P2 | the arms agree with each other |
| P3 | the three examples, exactly 2, 3, -1 |
| P4 | sealed litter is unreachable at energy 50, on every arm |
| P5 | the structured harness cases, all arms against the oracle |
| P6 | the big-case sweep, all arms against the oracle, folding to the harness big checksum 735338332 |
| P7 | transposing the grid preserves the answer, by star arm and by oracle |
| P8 | with no litter the answer is 0 |
| P9 | more energy never hurts: one more unit, and capacity 50 |
| P10 | removing obstacles never hurts |
| P11 | removing resets never helps |
| P12 | one more litter never helps, when a free cell exists to hold it |
| P13 | bounds: at least the farthest litter's Manhattan distance, at most the number of exact states |
| P14 | each generated case is in the valid domain: one `S`, at most 3 litter in the random generation, energy 1..6, rectangular, only `S`/`L`/`R`/`X`/`.` cells |
| P15 | the oracle checksum is the harness checksum |

All 20,398 checks pass: `1000 cases:
checksum 578824038, 20398 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 100 grids
of 12x12 generated in the loop from
the LCG (seed `3568`): energy uniform
in 7..12, the 144 cells shuffled by
Fisher-Yates draws, the start and 10
litter placed on the first eleven
shuffled cells, and each remaining
cell an obstacle with probability
2/10, a reset with probability 1/10,
else empty; 76 of the 100 grids are
solvable. Generation is inside the
timed region for every implementation.
The sink folds each answer as `check =
(check * 131 + got + 1) % 1000000007`.
Every implementation prints `100
cases: checksum 643923968`; that sink
was verified on the Kara bench source
(via `karac __mir-run`), the Rust
mirror (`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror,
and `bench.sh` checks the compiled
Kara sink against the Rust, C and Go
mirrors before timing. The Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.4, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 351 ms, Rust 271 ms (293 ms overflow-checks), C 256 ms, Python 14209 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.