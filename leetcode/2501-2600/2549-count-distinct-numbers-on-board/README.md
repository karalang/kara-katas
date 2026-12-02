# 2549. Count Distinct Numbers on Board

You are given a positive integer `n`, that is initially placed on a
board. Every day, for `10^9` days, you perform the following procedure:

- For each number `x` present on the board, find all numbers
  `1 <= i <= n` such that `x % i == 1`.
- Then, place those numbers on the board.

Return the number of **distinct** integers present on the board after
`10^9` days have elapsed.

Once a number is placed on the board, it will remain on it until the
end. `%` stands for the modulo operation.

```
n = 5  ->  4    5 brings 2 and 4 (5 % 2 == 5 % 4 == 1), 4 brings 3: 2, 3, 4, 5
n = 3  ->  2    3 brings 2 (3 % 2 == 1): 2, 3
```

**Constraints:** `1 <= n <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `board.kara` ★ | for `x > 2`, `x % (x - 1) == 1`, so `x - 1` joins the next day, and so on down to 2; 2 brings nothing (`2 % i == 1` needs an `i` above 1 and below 2), and 1 is never brought (`x % 1` is 0). So the board ends as 2 to `n`, `n - 1` numbers, except a lone 1. O(1) |
| `board_sim.kara` | a simulation by work list: each number that joins is asked once against every `i` from 1 to `n`, and each new one pushed; the days do not matter, only what is ever reached. O(n^2) |
| `board_naive.kara` | the statement as written: day by day, every number on the board tried against every `i`, the day's finds put on together, until a day adds nothing (at most `n` days stand in for 10^9). O(n^4) with its `contains` |
| `board_rec.kara` | recursion: a depth-first walk from `n`, each number reached marked and walked from in turn, and the count of what it marks returned up the walk |
| `board_iter.kara` | iterators: the days as `successors`, each board the numbers from 1 to `n` either on the last one or reached from it, ending once a day changes nothing; the `last` board's size |
| `board_solution.kara` | LeetCode's Rust template: an `i32` in and out, and `(n - 1).max(1)`, which also covers `n = 1`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and four
more (1, 2, 4 and the constraint's top, 100); then every `n` from 1 to
100 as a total and a checksum. `board.py` mirrors the ★ arm and its
output is byte-identical, and the mirror was checked against a Python
simulation of 200 days on every `n` to 300, and the two agreed on all of
them.

## Check and fix

`check` reported nothing on four of the five Kāra arms as first written.
The iter arm wrote `std.iter.successors`, a Rust path; `check` reports
that Kāra's library needs no `std.iter` module path and `karac fix`
writes `successors`.

The template wrote `struct Solution;` and a `Solution::distinct_integers`
call. `check` reports those 2 errors and `karac fix` carries the arm in
one call, reporting 3 edits: past the two, the adapter's `as i64` is
dropped, since the `i32` widens on its own. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the days carried out one by one on a `Set`, each day every
number on the board tried against every `i` from 1 to `n` and the day's
finds put on together, for `n + 1` days (more than enough: each day
before the board stops growing adds at least one number). It checks
every `n` from 1 to 60; the properties ask arms of up to 120.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the answer is from 1 to `n` |
| P3 | for `n` of 2 or more, the board of `n + 1` holds one more |
| P4 | for `n` of 2 or more, the board of `n` holds at least as many as `n - 1`'s |
| P5 | the board of `2n` holds at least as many as `n`'s and at most twice as many and one more |
| P6 | each arm agrees with at least three of the other five |

The differential prints `60 cases, total 1771: checksum 53363163, 2160
checks over 6 arms: 0 failures` under every lane in Verification; the
total and checksum of the literal answers were checked against a Python
simulation. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: n counted too | P1 59, P6 59 |
| M4 | ★: the board to n halved | P1 57, P3 30, P6 57 |
| M5 | ★: only the odd n reach down | P1 28, P3 57, P4 27, P5 28, P6 28 |
| M6 | sim: n not on the board | P1 60, P2 2, P5 59, P6 60 |
| M8 | sim: the finds not walked from | P1 57, P3 54, P4 24, P5 30, P6 57 |
| M10 | sim: only up to n - 1 | P1 58, P3 58, P4 28, P5 38, P6 58 |
| M12 | naive: a day's finds kept twice | P1 40, P2 28, P3 35, P4 8, P5 28, P6 40 |
| M13 | naive: the days stop at one find | P1 58, P3 43, P4 15, P5 29, P6 58 |
| M15 | naive: only odd numbers and n tried | P1 56, P3 42, P4 18, P5 3, P6 56 |
| M16 | rec: a walk counts none for itself | P1 60, P2 60, P3 59, P6 60 |
| M17 | rec: i only up to half of x | P1 58, P3 56, P4 26, P5 37, P6 58 |
| M19 | rec: the walk's depth, not its size | P1 56, P3 29, P6 56 |
| M21 | iter: the first next board taken | P1 58, P3 59, P6 58 |
| M22 | iter: the board not kept | P1 60, P2 2, P3 52, P4 19, P5 35, P6 60 |
| M24 | iter: i from 2 | P1 1, P2 1, P6 1 |
| M28 | solution: the board to n - 2 | P1 58, P3 1, P5 58, P6 58 |
| M31 | solution: the board less one each 10 | P1 51, P3 6, P6 51 |

P1 and P6 kill all seventeen, P3 fourteen, P5 ten, P4 eight and P2
five. M24 is killed by one case: starting at `i = 2` loses only what
`i = 1` brings, which is nothing for any `n` above 1 (`x % 1 == 0`), but
for `n = 1` the iter arm's board is built from the numbers 2 to `n`,
none, so it comes out empty.

Six of the thirty-one first edits were replaced, and two of those
replacements again. Four were equivalent and survived, each a reading
the board never reaches: the sim arm's `i` from 2 (`x % 1` is never 1),
the naive arm's `i` to `n - 1` (`x % n == 1` would need `x = 1`, which
`n` never brings), and the rec arm's `n` left unmarked and its walk from
`i` asking only up to `i` (every number reached from `x` is below it).
The naive arm's finds no longer checked against the board ran forever,
re-finding 2 each day; and its board counted less its first number
failed exactly as the sim arm's `n` not on the board (M6), so it was
replaced for one of its own. Of the replacements, the naive arm's first
find of each day dropped ran forever too, and the rec arm's number
marked after its walk was equivalent (nothing below `i` reaches `i`
again). M7, M12, M13, M15, M17 and M19 are the last of each, and all but
M7 are kept.

Fourteen are not kept, and none survives. Ten fail exactly as a kept
one: the ★ arm's lone 1 as none (M2) as M24; the sim arm's remainder of
0 and the template's board to `n` and `n` read as `n + 1` (M9, M26,
M30) as M1; the naive arm's one day and the rec arm's walk from `n` only
(M11, M18) as M8; the naive arm's `i` times `x`, the rec arm's
remainder of `x - 1`, and the iter arm's board reaching `n` and
remainder of `i` by `x` (M14, M20, M23, M25) as M21. The ★ arm's 2
alone and the template's at least 2 (M3, M27) fail alike; the sim
arm's multiples of 3 never found (M7) and the template's board halved
(M29) fail in ways of their own and are left out only because each arm
keeps three and the template two.

## Verification

Every arm prints the same output as `board.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 2.3 s (the iter and naive arms, which
search their boards with `contains`, the slowest) and the differential
6.0 s; under `karac __mir-llvm-asan` the arms take 0.3 to 0.9 s.

## Benchmarks

The bench builds 10^6 values of `n` from 1 to 100 once from its own
generator, then makes 10 passes. Each pass asks every value, starting at
an offset the checksum so far picks, and folds each answer plus the pass
into the checksum. The bench uses the ★ arm in all five languages; the
answer is a branch, so the bench measures the loop around it. Every
implementation prints `10 passes over 1000000 values of n: checksum
928178983`.

BENCHTAB
