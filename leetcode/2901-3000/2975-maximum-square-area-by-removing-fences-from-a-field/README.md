# 2975. Maximum Square Area by Removing Fences From a Field

There is a large `(m - 1) x (n - 1)` rectangular field with corners at
`(1, 1)` and `(m, n)` containing some horizontal and vertical fences
given in arrays `hFences` and `vFences` respectively.

Horizontal fences are from the coordinates `(hFences[i], 1)` to
`(hFences[i], n)` and vertical fences are from the coordinates
`(1, vFences[i])` to `(m, vFences[i])`.

Return *the **maximum** area of a **square** field that can be formed
by **removing** some fences (**possibly none**) or* `-1` *if it is
impossible to make a square field*.

Since the answer may be large, return it **modulo** `10^9 + 7`.

**Note:** The field is surrounded by two horizontal fences from the
coordinates `(1, 1)` to `(1, n)` and `(m, 1)` to `(m, n)` and two
vertical fences from the coordinates `(1, 1)` to `(m, 1)` and `(1, n)`
to `(m, n)`. These fences **cannot** be removed.

```
m = 4, n = 3, hFences = [2, 3], vFences = [2]  ->  4
m = 6, n = 7, hFences = [2], vFences = [4]     ->  -1
```

**Constraints:** `3 <= m, n <= 10^9`; `1 <= hFences.length,
vFences.length <= 600`; `1 < hFences[i] < m`; `1 < vFences[i] < n`;
`hFences` and `vFences` are unique.

A square's side is a gap between two horizontal fences that is also a
gap between two vertical ones, the edges counting as fences, so the
answer is the largest gap the two sides share.

## Approaches

| file | mechanism |
|---|---|
| `squares.kara` ★ | every horizontal gap inserted into a `Set`, every vertical gap looked up in it, and the largest found squared, modulo 10^9 + 7. O(h^2 + v^2) |
| `squares_sorted.kara` | each side's gaps gathered, sorted and deduplicated, then the two lists walked together from the top until they meet on a gap. O(h^2 log h + v^2 log v) |
| `squares_search.kara` | the horizontal gaps sorted once, and each vertical gap, from the largest down, sought there by `binary_search`; the first found is the side. O((h^2 + v^2) log) |
| `squares_sets.kara` | each side's edges added by `chain`, its gaps gathered by `flat_map` into a `SortedSet`, the two sets intersected, and the largest common gap read by `max`. O((h^2 + v^2) log) |
| `squares_solution.kara` | a Rust solution as LeetCode's Rust users write it: the edges pushed onto the `mut` fence lists, every horizontal gap in a `HashSet`, and `ans: i64` starting at -1, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; a field of
10^9 by 10^9 - 1, LeetCode's largest, with 600 fences each way,
LeetCode's most; then the count with no square, the areas' sum modulo
10^9 + 7 and a checksum over 20000 random fields with sides from 3 up
to 12, 100 or 10^9 and 1 to 12 fences each way. `squares.py` mirrors
the ★ arm and its output is byte-identical.

```
4 -1
600 600 515617120
20000 random fields: 7341 with no square, areas 7383108, checksum 356471101
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of horizontal fences and every pair of
vertical ones, the field's edges among them, taken as the field left
once the fences between are removed, and the largest of those that are
square kept. It draws 2000 random fields with sides from 3 up to 8, 30
or 10^9, a fifth of them square, and up to 6 fences each way, all
before any arm answers. A side may have no fences at all, which
LeetCode leaves out; every arm treats it as the two edges alone.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the field turned, m with n and the fence lists swapped: the same area |
| P3 | every fence mirrored, x to m + 1 - x and y to n + 1 - y: the same area |
| P4 | each fence list in reverse order: the same area |
| P5 | -1 or an area from 1 to 10^9 + 6, and for a square field the whole field's, (m - 1)^2 modulo 10^9 + 7 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 fields, 762 with no square: checksum
932682385, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same fields gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the field's far horizontal edge left out | P1 866, P2 620, P3 454, P5 495, P6 866 |
| M2 | ★: the area left without its modulus | P1 114, P5 114, P6 114 |
| M3 | sorted: the smallest horizontal gap never compared | P1 211, P2 270, P5 84, P6 211 |
| M4 | sorted: the field's far vertical edge left out | P1 889, P2 620, P3 430, P5 495, P6 889 |
| M5 | search: the vertical gaps tried from the smallest up | P1 773, P5 252, P6 773 |
| M6 | search: the field's near vertical edge left out | P1 866, P2 631, P3 430, P5 495, P6 866 |
| M7 | sets: the smallest common gap taken | P1 773, P5 252, P6 773 |
| M8 | sets: neighbouring fences never paired | P1 1118, P3 399, P4 192, P5 495, P6 1118 |
| M9 | solution: the last common gap found kept | P1 193, P2 328, P3 104, P4 235, P6 193 |
| M10 | solution: the last horizontal fence never a far end | P1 866, P2 620, P3 454, P5 495, P6 866 |

## Benchmarks

The bench draws 50 fields of 10^9 by 10^9 - 1 with 600 fences each way,
LeetCode's most, all first, then answers each 3 times by the ★ arm in
all five languages, every area folded into the checksum. Each answer
inserts about 180000 gaps and looks up as many. Rust uses `HashSet`,
Go a `map`, Python a `set`, and C an open-addressing table with linear
probing, rebuilt for each field; Kāra's `Set` and Rust's `HashSet` both
hash with SipHash-1-3. Every implementation prints `50 fields with 600
fences each way, 3 rounds: checksum 218193058`.

BENCHTAB

## Verification

All five arms print the same output as `squares.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three of the four arms of my own and the differential checked clean as
written. The sets arm first added the edges with
`h_fences.iter().cloned().chain([1, m])`, as Rust's `chain` takes any
`IntoIterator`; Kāra's takes an `Iterator`, the check said so (E0200),
and `karac fix` wrote `chain([1, m].into_iter())`, for the vertical
edges too.

LeetCode's Rust template took 26 `karac fix` edits in one run, the
wrapper included: `use std::collections::HashSet;` went and
`HashSet::new()` became `Set.new()`; `struct Solution {}` came for the
`impl`; the two `mut .._fences: Vec<i32>` parameters became `own
Vec[i32]` with a `let mut` rebinding each; `Vec<..>` became `Vec[..]`;
`hs.contains(&d)` lost its `&`; the `&Vec<i64>` parameters became `ref
Vec[i64]`; `Solution::` took `.`, the `|&x|`s lost their `&`, and the
final `as i64` went. The `1_000_000_007` literal and the
`if ans == -1 { -1 } else { .. as i32 }` passed as written.
