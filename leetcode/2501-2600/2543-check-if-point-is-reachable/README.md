# 2543. Check if Point Is Reachable

There exists an infinitely large grid. You are currently at point
`(1, 1)`, and you need to reach the point `(targetX, targetY)` using a
finite number of steps.

In one **step**, you can move from point `(x, y)` to any one of the
following points:

- `(x, y - x)`
- `(x - y, y)`
- `(2 * x, y)`
- `(x, 2 * y)`

Given two integers `targetX` and `targetY` representing the
X-coordinate and Y-coordinate of your final position, return `true`
if you can reach the point from `(1, 1)` using some number of steps,
and `false` otherwise.

```
targetX = 6, targetY = 9   ->  false
targetX = 4, targetY = 7   ->  true
```

**Constraints:** `1 <= targetX, targetY <= 10^9`.

## Approaches

A subtraction keeps the gcd of the point and a doubling at most doubles
it, so from `(1, 1)` the gcd is always a power of two; and every point
whose gcd is a power of two can be reached.

| file | mechanism |
|---|---|
| `reach.kara` ★ | the gcd by Euclid's loop, the pair stepped with `a, b = b, a % b`, and reachable when it has one bit set (`count_ones`). O(log n) |
| `reach_back.kara` | walking back: every factor of two halved away and the smaller coordinate taken from the larger, the moves run backwards, until the two are equal; reachable when they end at 1. O(log^2 n) |
| `reach_naive.kara` | trial division: out of reach exactly when the coordinates share an odd factor above 1, so every odd number up to the smaller is tried. O(min(x, y)) |
| `reach_rec.kara` | recursion: Euclid's gcd as a recursion, and the power of two a recursion that halves the gcd while it is even; both tail calls |
| `reach_iter.kara` | iterators: Euclid's pairs from `successors`, the first whose second is 0 `find`s the gcd, and `(0..31).map(..).any(..)` asks whether it is a power of two |
| `reach_solution.kara` | LeetCode's Rust template: two `i32` in, `bool` out; a recursive `fn gcd` nested in the method and `g & (g - 1) == 0`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 13 lines: LeetCode's two examples and eight
more (the start itself, equal points, powers of two, a shared factor of
6, 10^9 against 6, 2^29, and 999999999 against 3); then 2000 random
points to 40, 20 to 10^6, and 20 to 1000 times a common factor (a power
of two to 2^9 or an odd number to 15), as how many are reachable and a
checksum. `reach.py` mirrors the ★ arm and its output is
byte-identical, and the mirror was checked on every target to 60
against a breadth-first search over the four moves within the square up
to twice the target's larger coordinate, and the two agreed on all
3600. The naive arm's trial division runs to the smaller coordinate, so
the harness keeps that small: its largest is 10^6, and the fixed points
near 10^9 pair it with a small one.

## Check and fix

`check` reported nothing on the back, naive and rec arms as first
written.

The ★ arm stepped Euclid's pair with Rust's destructuring assignment,
`(a, b) = (b, a % b);`. A parenthesized tuple is a value in Kāra, not a
place, so `check` refused it (E_ASSIGN_TARGET_NOT_PLACE), with the
machine fix that drops the parentheses on both sides: `a, b = b, a % b;`.
`karac fix` applied it.

The iter arm called `find` on `let pairs = successors(..)`, which needs
the iterator to be mutable, as Rust's `find` does. `check` refused the
call on a binding declared without `mut` (E0510), and `karac fix` added
the `mut`.

The template wrote `struct Solution;`, a `fn gcd` nested in the method
and a `Solution::is_reachable` call. `check` reports those 3 errors and
`karac fix` carries the arm in one call, reporting 4 edits: it moves
`gcd` above `impl Solution`, since a nested `fn` captures nothing and
means the same at the top level. `g & (g - 1) == 0` stands as written,
`&` binding tighter than `==` in Kāra as in Rust. A second call on each
arm finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: a breadth-first search over the four moves from `(1, 1)`,
kept within the square up to twice the target's larger coordinate. The
search is finite only within some bound; this one was checked in Python
on every target to 60, where the search within it finds exactly the
points whose gcd is a power of two, while within the target's own
square it misses 738 of the 1600 targets to 40. It checks 300 random
points to 12, 50 whose coordinates share a factor of 3 or 5, and 50
that share a power of two from 2 to 8; all are drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the coordinates swapped: the same answer |
| P3 | both doubled: the same answer |
| P4 | both tripled: out of reach |
| P5 | `(x, x + y)`: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, 304 reachable: checksum 283207771,
14400 checks over 6 arms: 0 failures` under every lane in
Verification; the count and checksum of the literal answers were
checked against a Python search of its own. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: one bit set or none, unless the first is three times the second | P1 16, P2 26, P5 16, P6 16 |
| M2 | ★: reachable when the gcd is odd | P1 192, P3 252, P4 252, P6 192 |
| M3 | ★: Euclid's step takes the difference | P1 45, P2 41, P3 26, P4 200, P5 54, P6 45 |
| M6 | back: an equal pair always reachable | P1 96, P4 400, P6 96 |
| M8 | back: the walk stops at the first odd pair whose sum passes 20 | P5 36 |
| M10 | back: the larger halved instead of losing the smaller | P1 28, P2 64, P4 61, P5 75, P6 28 |
| M11 | naive: the trial from 5 | P1 53, P4 304, P6 53 |
| M13 | naive: a factor of one coordinate enough | P1 130, P3 50, P5 97, P6 130 |
| M14 | naive: the trial below the smaller only | P1 52, P3 52, P4 49, P5 20, P6 52 |
| M16 | rec: Euclid's step one past `a` | P1 158, P2 102, P3 102, P4 365, P5 103, P6 158 |
| M17 | rec: an odd gcd of 9 reachable | P1 1, P4 53, P6 1 |
| M19 | rec: the gcd of the first coordinate with itself | P1 163, P2 171, P6 163 |
| M21 | iter: the powers only to 2^2 | P1 26, P3 26, P6 26 |
| M22 | iter: the powers from 2 | P1 182, P3 182, P6 182 |
| M23 | iter: any power of two dividing the gcd | P1 208, P3 252, P4 148, P6 208 |
| M26 | solution: the test with `g + 1` | P1 162, P3 222, P4 207, P6 162 |
| M30 | solution: the coordinates halved first | P1 110, P3 75, P4 354, P5 92, P6 110 |

P1 and P6 kill sixteen of the seventeen, P4 eleven, P3 ten, P5 eight
and P2 five. M8 is killed by P5 alone: its points to 12 never sum past
20 while odd, and only `(x, x + y)` takes a pair that far.

Four of the edits were replaced. Two crashed, overflowing the stack:
the rec and template arms' gcd stepping to a pair that never reaches 0.
Two are equivalent: the back arm halving the second coordinate only
once the first is 1 still reaches the same end, and the rec arm's power
of two halving by fours, true at 1 or 2, answers the same for every
gcd. They became the edits listed above as M7, M16, M17 and M29.

Fourteen are not kept, and none survives. Five fail exactly as a kept
one: the back arm's equal pair reachable at 1 or 3 (M9) as the naive
arm's trial from 5 (M11); the rec arm's odd gcd always a power of two
(M18) as the back arm's equal pair always reachable (M6); the iter arm's
first pair taken and the template's gcd of the first coordinate (M25,
M27) as the rec arm's (M19); and the template's test on `g - 2` (M31) as
the iter arm's powers from 2 (M22). Three fail exactly as one another:
the ★ arm's gcd at most 2, the naive arm's every number tried and the
iter arm's second of the pair taken (M4, M12, M24). The other six (M5,
M7, M15, M20, M28, M29) fail in ways of their own, in arms that already
hold their kept edits.

## Verification

Every arm prints the same output as `reach.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 s, the naive arm 1.4 s, and the
differential 0.9 s; under `karac __mir-llvm-asan` the arms take 0.3 to
0.5 s and the differential 0.6 s.

## Benchmarks

The bench builds 10^6 points to 10^9 once from its own generator, then
makes 10 passes. Each pass asks every point, starting at an offset the
checksum so far picks, and folds each answer plus the pass into the
checksum. The bench uses the ★ arm in all five languages, with each
language's own bit count (`count_ones`, `__builtin_popcountll`,
`bits.OnesCount64`, and `bin(..).count("1")` in Python). Every
implementation prints `10 passes over 1000000 points: checksum
136584244`.

BENCHTAB
