# 3391. Design a 3D Binary Matrix with Efficient Layer Tracking

You are given an `n x n x n` binary 3D array `matrix`.
Implement the `Matrix3D` class:

- `Matrix3D(int n)` initializes the object with the 3D
  binary array, where all elements are initially `0`.
- `void setCell(int x, int y, int z)` sets
  `matrix[x][y][z]` to `1`.
- `void unsetCell(int x, int y, int z)` sets
  `matrix[x][y][z]` to `0`.
- `int largestMatrix()` returns the index `x` where
  `matrix[x]` contains the most `1`s; if several
  indices tie, return the largest `x`.

```
Matrix3D(3); setCell(0,0,0); largestMatrix() -> 0
setCell(1,1,2); largestMatrix() -> 1   (tie, larger index)
setCell(0,0,1); largestMatrix() -> 0
Matrix3D(4); setCell(2,1,1); largestMatrix() -> 2
unsetCell(2,1,1); largestMatrix() -> 3 (all zero, largest index)
```

**Constraints:** `1 <= n <= 100`; `0 <= x, y, z < n`;
at most `10^5` calls in total to `setCell` and
`unsetCell`; at most `10^4` calls to `largestMatrix`.

Each arm is a `Matrix3D` struct (`Matrix3DBrute` for
the brute) with `new(n)`, `set_cell`, `unset_cell` and
`largest_matrix` in snake case. The two details that
decide correctness are both in the examples above:
repeated `setCell`/`unsetCell` calls on a cell already
in that state must not move any count, and the tie
rule prefers the largest layer index -- which is also
what an all-zero matrix answers, `n - 1`, with no
special case in any arm.

## Approaches

| file | mechanism |
|---|---|
| `matrix_3d.kara` ★ | flat `Vec[bool]` cells indexed `(x * n + y) * n + z`, a per-layer count, and the layers ranked in a `SortedSet[(count, x)]`; an update that actually flips a cell removes its layer's old pair and inserts the new one, and `largest_matrix` reads the ranked set's last pair -- the pair order is the tie rule. set/unset O(log n), largest reads the last pair, space O(n^3) |
| `matrix_3d_solution.kara` | the Solution template's arm: only the set cells are stored, encoded in a `Set[i64]`, beside the per-layer counts; `largest_matrix` scans the counts keeping the last maximum (`>=` is the tie rule). set/unset O(1), largest O(n) |
| `matrix_3d_brute.kara` | the statement's matrix itself, a nested `Vec[Vec[Vec[bool]]]` indexed `[x][y][z]`, with no bookkeeping: updates assign the cell, and `largest_matrix` recounts every layer from scratch, keeping the last maximum. set/unset O(1), largest O(n^3) |
| `differential.kara` | the three arms against a flat-record oracle, eight more properties |

Idiomatic probing notes. Everything here works as
written: a `SortedSet[(i64, i64)]` field seeded with
`(0, x)` pairs, `ranked.remove((counts[x], x))` /
`ranked.insert((counts[x], x))` moving a layer, and
`ranked.iter().last().unwrap().1` reading the winning
layer back out of the pair; `Vec.filled(n * n * n,
false)` for the flat cells and the nested brute's
`cells[x][y][z] = true` assignment through three
index levels; `Set.insert` reporting whether it
actually added the code, which is exactly the
idempotence test the solution arm needs (the unset
side spells it `contains` then `remove`); `mut ref
self` update receivers against a `ref self` query; and
tuple ops `(kind, x, y, z)` with `op.0`..`op.3` field
access in the harness. No feature gap found; nothing
here needs a ledger row.

The harness encodes a call sequence as ops
`(kind, x, y, z)`: kind 0 is `set_cell`, kind 1 is
`unset_cell`, kind 2 is `largest_matrix` (coordinates
generated but unused). Every op folds its kind into
the checksum, and a largest op also folds its answer,
by `(check * 131 + value + 1) % 1000000007`.

The three arms print the same 3 lines: the examples
above plus `n = 1` with repeated set/unset of the
only cell and a two-layer tie sequence
(`0 1 0 2 3 0 0 0 1 1 0 1`); every sequence of 5
calls over an 8-call alphabet on `n = 2` (sets in both
layers, unsets of cells that may or may not be set, a
largest query, a repeated set) (`big sweep: 32768
sequences, 16737 in all, checksum 562517146`); and
2000 random sequences from the LCG (`n` in 1..6,
1..60 calls, kinds and coordinates uniform, so
repeated updates of the same cell are common) (`2000
random sequences: 33540 in all, checksum 755893898`).
`matrix_3d.py` mirrors the ★ arm (the ranking a
`bisect`-maintained sorted list of `(count, x)`
pairs), and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle (the set cells as a flat list of
`(x, y, z)` records; a layer's count is a scan of the
records, sharing no storage shape with any arm). 1500
random cases from the same LCG generation as the
harness.

| | property |
|---|---|
| P1 | the three arms equal the record oracle at every query |
| P2 | the final answer is a layer index in `[0, n)` |
| P3 | the final layer holds the most ones, and every layer after it holds strictly fewer |
| P4 | clearing every cell answers `n - 1` |
| P5 | setting every cell answers `n - 1` (all layers tie full) |
| P6 | transposing `y` and `z` in every op changes no answer |
| P7 | duplicating every update op changes no answer (idempotence) |
| P8 | reversing the layer index maps the final answer to `n - 1` minus the smallest maximum layer |
| P9 | the arms agree |

All 18,000 checks pass: `1500 cases: checksum
857325119, 18000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 150 random cases from the
LCG (`n = 32`, 20000 set/unset calls each, kinds and
coordinates drawn from two LCG values per call),
folding `largest_matrix` into the checksum after
every 64 calls and at the end of each case. Every
implementation prints `150 random cases: checksum
747996734`; that sink was verified identical across
the Kara, Rust, C and Python mirrors. The Rust mirror
spells the ranking as a `BTreeSet<(count, x)>`, while
C and Go have no ordered set, so their mirrors keep
the ranking as a sorted array/slice maintained by
remove-and-reinsert shifts (`n = 32` entries), and
Python keeps it as a `bisect`-maintained sorted list;
all pay for the same flat cells, counts and ranking
moves the star arm makes. Generation is inside the
timed region for every implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 2.4, sibling katas benching on the same VM, so
the medians are soft), one warmup run then medians of
5 runs: Kara 334 ms, Rust 245 ms (242 ms with overflow
checks on), C 153 ms, and Python 4.66 s (median of
3). Three million updates each moving a layer in the
ranking dominate; C's 32-entry array shifts beat the
tree-ordered sets at this `n`, and Kara's `SortedSet`
sits behind Rust's `BTreeSet` on the same work. The
Go mirror is written but untested -- no Go toolchain
on this machine.
