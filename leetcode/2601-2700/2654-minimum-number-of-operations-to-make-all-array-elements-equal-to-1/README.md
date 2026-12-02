# 2654. Minimum Number of Operations to Make All Array Elements Equal to 1

You are given a 0-indexed array `nums` of positive integers. In one
operation you may pick an index `i` with `0 <= i < n - 1` and replace
either `nums[i]` or `nums[i + 1]` with their gcd. Return the minimum
number of operations that make every number in `nums` equal to 1, or
`-1` if that is impossible.

```
nums = [2,6,3,4]   ->  4
nums = [2,10,6,14] ->  -1
```

**Constraints:** `2 <= nums.length <= 50`; `1 <= nums[i] <= 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `ones.kara` ★ | with c ones already there, each other number takes one step from a neighbouring 1: `n - c`. With none, the gcd of the stretch from each place is carried forward until it reaches 1; the shortest such stretch, of length L, makes a first 1 in L - 1 steps and the rest take n - 1 more, and no such stretch means -1. O(n^2 log m) |
| `ones_levels.kara` | level by level: level L holds the gcd of every stretch of L numbers, each found from level L - 1 and the number after it, and the first level holding a 1 gives the shortest stretch. O(n^2 log m) |
| `ones_naive.kara` | every stretch of every length, shortest first, its gcd taken from scratch; the first whose gcd is 1 gives the answer, a stretch of one being a 1 already there. O(n^3 log m) |
| `ones_rec.kara` | recursion: the ones are counted by a recursion over the places, the gcd is Euclid's recursion, and the shortest stretch from each place is a recursion that carries the gcd one place further until it is 1 or the end. Depth: n |
| `ones_iter.kara` | iterators: `filter` and `count` take the ones; otherwise `find` walks the lengths from 2, asking whether `any` of the `windows` of that length `fold`s to a gcd of 1, and `map` and `unwrap_or` give the answer |
| `ones_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `i32` out, a nested `fn gcd`, `filter(\|&&x\| x == 1).count()`, `usize::MAX` for no stretch yet and `best.min(j - i)`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five more
(a lone 1, ones already there, 6, 10 and 15, which are pairwise not
coprime, a lone 7, and two coprime neighbours), then 2000 random arrays
of 1 to 8 numbers from 1 to 30 and 3 of 50 multiples of 30 up to 10^6
but for a stretch of five multiples of 6, 10, 15, 6 and 10, as a total of
the answers and a checksum. `ones.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against a breadth-first search
over the arrays one operation apart, on 4000 random arrays of 1 to 6
numbers, half from 1 to 30 and half products of two drawn from 1, 2, 3,
5 and 7, and the two agreed on all of them.

## Check and fix

The iter arm was first written with `nums.windows(len).any(...)`. `check`
reports it (E0236: iterator adaptors and terminals need an explicit
`.into_iter()`) and `karac fix` inserts `.into_iter()` in one call.
`check` flagged none of the other four Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `Vec<i32>` twice, a nested `fn gcd`, `|&&x|` and
`|&a|` closures, `usize::MAX` twice, `struct Solution;` and a
`Solution::` call. `check` reports 9 errors and `karac fix` carries the
arm in one call, reporting 15 edits. The nested `fn` moves to the top
level, as Kāra has no nested items and it captures nothing; the generic
brackets take Kāra's spelling; the `&&` and `&` leave the closures;
`usize::MAX` becomes `i64.MAX`, as the `usize`s are `i64` in Kāra; the
struct gets its braces and the `::` path becomes `.`; and the adapter's
`as i64` goes, as the `i32` result widens. The `as i32` casts on the
method's returns stand. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: a breadth-first search over the arrays one operation apart,
each operation replacing either of two neighbours with their gcd, until
every number is 1, or -1 when the search runs out. It checks 400 random
arrays of 1 to 5 numbers, each the product of two drawn from 1, 2, 3, 5
and 7, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array reversed: the same answer |
| P3 | every number doubled: -1 |
| P4 | a 1 placed after the array: the count of its numbers other than 1 |
| P5 | every number squared: the same answer |
| P6 | each arm agrees with at least three of the other five |

The numbers were first drawn from 1 to 12. That range holds no three
numbers that are pairwise not coprime but coprime together (the least
such are 6, 10 and 15), so a slip that takes the gcd of a stretch's two
ends rather than of the whole stretch survived (M7 below). Products of
two small primes make such stretches common, and M7 is killed on
`[35, 15, 21]`.

The differential prints `400 arrays, total 855: checksum 589034193,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
breadth-first search in Python. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the ones never counted | P1 54, P4 400, P6 54 |
| M5 | ★: the neighbour next to each start skipped | P1 215, P6 215 |
| M6 | ★: no stretch answered as 2n - 1 | P1 120, P3 400, P6 120 |
| M7 | levels: each level built from the numbers, not the level below | P1 1, P6 1 |
| M9 | levels: the numbers other than 1 counted as ones | P1 389, P3 400, P4 322, P6 389 |
| M11 | levels: the whole array never tried | P1 51, P6 51 |
| M12 | naive: the gcd started from 1 | P1 132, P3 400, P6 132 |
| M13 | naive: each stretch one number short | P1 280, P2 92, P4 400, P6 280 |
| M15 | naive: the longest stretches first | P1 223, P4 400, P6 223 |
| M17 | rec: only the first place counted for a 1 | P1 3, P4 54, P6 3 |
| M18 | rec: each stretch counted one short | P1 226, P6 226 |
| M19 | rec: the rest never recursed into | P1 80, P2 117, P6 80 |
| M22 | iter: the fold started from 1 | P1 63, P3 325, P6 63 |
| M23 | iter: all windows asked, not any | P1 150, P6 150 |
| M24 | iter: every stretch taken as two long | P1 12, P6 12 |
| M30 | solution: the last number never ending a stretch | P1 82, P2 63, P6 82 |
| M31 | solution: every stretch started from the first number | P1 24, P2 23, P6 24 |

P1 and P6 kill all seventeen, P4 five, P2 and P3 four each, and P5 none:
squaring every number keeps every gcd of 1 and every gcd above 1, and no
edit here tells them apart.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
each failing with the same counts as a kept edit, because the same slip
fails alike in every arm: the ones not taken off or half counted (M14,
M25, M29, as M1); a single 1 taken off however many (M2, as M17); a
stretch one longer or one short, the longer of two kept, the gcd carried
as the new number alone, or the longest stretch kept in the template
arm, is off on every array with no 1 and a stretch whose gcd is 1 (M3,
M20, M21, M27, M28, as M18); the first stretch found kept (M4, as M19);
the levels started at 3 (M8, as M5); the last stretch of each level left
out (M10, as M30); and no stretch answered as something other than -1
(M16, M26, as M6).

No edit was replaced; M7 survived the first run only because the
differential's numbers were too small, as above.

## Verification

Every arm prints the same output as `ones.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.24 to 0.49 s under every lane (compile included where there is one),
and the differential 0.53 to 0.92 s.

## Benchmarks

The bench builds 3000 multiples of 30 up to 10^6 once from its own
generator, then makes 40 passes, each giving two places the generator
picks a multiple of 6, 10 or 15 and two a multiple of 30 again, and
asking for the answer, and folds every answer plus one and the pass into
the checksum. With every number a multiple of 30 save a few, most
stretches never reach a gcd of 1, so each pass runs close to the full
n^2 / 2 gcds. It uses the ★ arm's search in all five languages. Every
implementation prints `40 passes over 3000 numbers: checksum 37055126`,
under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
