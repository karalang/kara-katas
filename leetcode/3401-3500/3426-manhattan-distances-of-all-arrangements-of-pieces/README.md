# 3426. Manhattan Distances of All Arrangements of Pieces

Given an `m x n` grid and `k` identical pieces, place
the pieces on distinct cells in every possible way
and, for each arrangement, sum the Manhattan distances
over all pairs of pieces. Return the total over all
arrangements, modulo `10^9 + 7`.

```
m = 2, n = 2, k = 2  ->  8
m = 1, n = 4, k = 3  ->  20
```

In the first example there are `C(4, 2) = 6`
arrangements: four adjacent pairs at distance 1 and
two diagonal pairs at distance 2, for `4 + 4 = 8`. In
the second, the four arrangements of 3 pieces on a
row of 4 score 4, 6, 6 and 4.

**Constraints:** `1 <= m, n <= 10^5`; `m * n <= 10^5`;
`1 <= k <= m * n`. Each arm is
`fn distance_sum(m: i64, n: i64, k: i64) -> i64`
(the solution arm as `Solution.distance_sum`; the
brute arm as `distance_sum_brute`). The arms also
answer 0 for `k < 2` or `k > m * n`, outside the
constraints, where no pair of pieces exists.

The factorisation behind the first two arms: fix two
distinct cells. They both hold pieces in exactly
`C(mn - 2, k - 2)` arrangements -- the remaining
`k - 2` pieces go on any of the other cells -- so
every pair of cells contributes its Manhattan
distance that many times, and the answer is
`C(mn - 2, k - 2) * S`, where `S` is the sum of
Manhattan distances over all unordered cell pairs.
`S` splits by coordinate. The row parts: any pair of
rows contributes its gap once for each of the `n^2`
choices of the two columns, and the row gaps sum to
`sum_d d * (m - d) = C(m + 1, 3)` over gaps
`d = 1..m - 1` (there are `m - d` row pairs at gap
`d`). Symmetrically the column parts give
`m^2 * C(n + 1, 3)`, so
`S = n^2 * C(m + 1, 3) + m^2 * C(n + 1, 3)`.

## Approaches

| file | mechanism |
|---|---|
| `manhattan_distances_of_all_arrangements_of_pieces.kara` ★ | the closed form: `C(mn - 2, k - 2)` read off factorial and inverse-factorial tables precomputed up to `mn` on every call (the inverse factorial seeded by Fermat's little theorem, `fact[mn] ^ (MOD - 2)`, and walked back down), times `S` with the gap sums collapsed to `C(m + 1, 3)` and `C(n + 1, 3)`, each exact in i64 before reducing. O(mn) time and space per call |
| `manhattan_distances_of_all_arrangements_of_pieces_solution.kara` | the Solution template's arm: the same factorisation, but neither factor uses a closed form or a table -- `S` is summed gap by gap, `n^2 * sum_d d*(m - d) + m^2 * sum_d d*(n - d)` accumulated modulo MOD, and the binomial is built multiplicatively, folding the `min(k - 2, mn - k)` numerator terms in one at a time and dividing by `i` at step `i` through its modular inverse. O(m + n + min(k, mn - k) log MOD) time, O(1) space |
| `manhattan_distances_of_all_arrangements_of_pieces_brute.kara` | enumerate every arrangement literally: a recursion chooses `k` cells in row-major order (pruned so enough cells remain), adding each newly chosen cell's Manhattan distance to every already-chosen cell, so a leaf's running sum is that arrangement's pairwise total. `C(mn, k)` leaves, no factorisation |
| `differential.kara` | the three arms against a literal bitmask-enumeration oracle (every subset of cells, kept only when it holds exactly `k` pieces, scored by a double loop), ten more properties, and fixed example / edge / constraint-maximum-line cases |

Idiomatic probing notes. The one gap: there is no
modular exponentiation in the language -- neither a
free `pow_mod` nor an `i64` method (probed:
`error[E0236]: no method 'pow_mod' on type 'i64'`).
Plain `pow` exists but overflows long before a
modular exponent finishes, and it wants a `u32`
exponent (probed in the differential's oracle:
`(2).pow(cells)` is `error[E0200]: pow expects an
exponent of type 'u32', got 'i64'`, fixed with
`cells as u32`), so every arm that needs a modular
power writes the square-and-multiply by hand
(ledger row B-2026-12-24-11). Everything else
is there: `Vec.filled(cells + 1, 1)`
builds the tables, `(1..cells + 1).rev()` walks the
inverse factorial back down, and the brute arm's
recursion over a `mut ref Vec[i64]` chosen list with
`push`/`pop` checks and runs as written.

All three arms print the same 3 lines: the examples
above plus `(1, 1, 1)`, `(2, 2, 1)`, `(1, 2, 2)`,
`(2, 3, 2)`, `(2, 3, 3)`, `(2, 3, 6)`, `(3, 3, 2)`,
`(3, 3, 4)`, `(1, 5, 5)`, `(5, 1, 3)`, `(4, 4, 8)`,
`(1, 10, 2)`, `(10, 1, 10)` and `(3, 5, 7)`
(`8 20 0 0 1 25 100 25 72 1512 20 60 960960 165 165
360360`); a big case, a `4x5` grid with `k = 10`,
where the brute arm enumerates `C(20, 10) = 184756`
arrangements -- the largest shape all three arms can
run in one harness, the constraint-maximum shapes
being left to the bench and to fixed differential
cases for the closed-form arms (`big case:
24942060`); and 2000 random cases from the LCG
(`m` and `n` in 1..4, `k` in 1..mn, small enough for
the brute arm to enumerate)
(`2000 random cases: checksum 968562137`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`manhattan_distances_of_all_arrangements_of_pieces.py`
mirrors the ★ arm (Python's three-argument `pow` is
the modular exponentiation the Kara arm writes by
hand) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal bitmask oracle: every subset of the
`mn` cells is enumerated by mask, kept only when it
holds exactly `k` pieces, and scored by a double
loop over its cells. No arm enumerates subsets this
way: the star and the solution use the
`C(mn - 2, k - 2)` factorisation, and the brute
recurses over combinations accumulating distances as
cells are chosen. 1500 random cases from the LCG
(`m` and `n` in 1..3, `k` in 1..mn, so single rows,
single columns and `k = 1` all occur), plus fixed
example, `k = 1`, single-cell and full-grid cases on
all three arms and the oracle, and two
constraint-maximum line cases for the closed-form
arms only -- a full `100000x1` column and `k = 2` on
a `1x100000` row, both `C(100001, 3)` mod MOD =
665483338, the star rebuilding its 100001-entry
tables and the solution summing 99999 gaps -- before
the loop. `S` below is the all-pairs Manhattan sum
by a literal double loop over cell pairs.

| | property |
|---|---|
| P1 | the three arms equal the bitmask oracle |
| P2 | transposing the grid (`m`/`n` swap) changes nothing |
| P3 | `k = 1` answers 0: no pair to score |
| P4 | `k = 2` is exactly `S` |
| P5 | `k = mn` (the one full arrangement) is exactly `S` |
| P6 | `k = mn - 1` is `(mn - 2) * S` |
| P7 | consecutive-`k` ratio, cross-multiplied: `a(k + 1) * (k - 1) = a(k) * (mn - k)` |
| P8 | a single row with `k = 2` is `C(n + 1, 3)` exactly |
| P9 | a residue in range, positive exactly when a pair of pieces exists |
| P10 | summing over every `k` gives `S * 2^(mn - 2)` |
| P11 | the arms agree |

All 19,559 checks pass: `1500 cases: checksum
17373456, 19559 checks over 3 arms: 0 failures`
(P6 and P7 are conditional, so the count is not a
round multiple of the case count).

## Benchmarks

The bench runs the ★ arm on 200 queries from the
LCG, each with `m` in 100..1000 and `n = 100000 / m`
so `mn` sits just under the 100000 constraint, and
`k` in 2..mn, so every call rebuilds both
factorial tables of about 100001 entries, folding
each answer into the checksum. Every implementation
prints `200 queries: checksum 799805667`; that sink
was verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 2.3-2.6, with sibling katas benching on the
same VM, so the medians are soft), one warmup run
then medians of 5 interleaved runs (Python median
of 3): Kara 366 ms, Rust 637 ms (618 ms with
overflow checks on), C 627 ms, and Python 8.14 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
