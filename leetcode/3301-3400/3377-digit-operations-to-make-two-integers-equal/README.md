# 3377. Digit Operations to Make Two Integers Equal

You are given two integers `n` and `m` with the same number of digits.
Any number of times, raise a digit of `n` that is not 9 by 1, or lower
a digit that is not 0 by 1. `n` must never be prime, at the start or
after any step. The cost is the sum of every value `n` takes, the first
and the last included. Return the least cost to turn `n` into `m`, or
-1 if it cannot be done.

```
n = 10, m = 12  ->  85    (10, 20, 21, 22, 12)
n = 4,  m = 8   ->  -1
n = 6,  m = 2   ->  -1
```

**Constraints:** `1 <= n, m < 10^4`, `n` and `m` have the same number
of digits.

## Approaches

| file | mechanism |
|---|---|
| `digits.kara` ★ | every number of `n`'s width is a node, joined to the numbers one digit step away; entering a node costs its value, and primes are walls. The cheapest walk by Dijkstra over a smallest-first `PriorityQueue` of (cost, node), the primes from a sieve, the steps found place by place. O(10^d d log 10^d) |
| `digits_ordered.kara` | the same walk by Dijkstra, the frontier a `SortedSet` of (cost, node) taken with `pop_first()`, a node's old entry removed when a cheaper way to it is found; primes by trial division, the width from `n.to_string().len()` and the limit from `10.pow(..)`. O(10^d d log 10^d) |
| `digits_spfa.kara` | no ordering at all: the costs corrected from a `VecDeque` of nodes whose cost has just fallen, until none falls, a node already waiting not queued twice; a step that would carry or borrow into the next digit is no step, and the numbers that are not prime come from `take_while(..).any(..)` over divisors. O(10^d d) per pass |
| `digits_strings.kara` | Dijkstra again, each node's neighbours made from its text: written out to `n`'s width with leading zeros from `"0".repeat(..)`, one digit `char` moved by `to_digit` and `char.from_digit`, the text collected back and parsed; the costs in a `Map[i64, i64]`. O(10^d d log 10^d) |
| `digits_solution.kara` | a Rust solution as LeetCode's Rust users write it: a sieve as `vec![true; 10000]`, a `BinaryHeap<Reverse<(i32, usize)>>`, and the places as `10usize.pow(i)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (`n` already `m`, a single digit walled in by primes, and a
two-digit walk), on one line; then four digits, the constraints' most
(1000 to 9999, 9999 to 1000, and 4444 to 8888), on one line; then 2000
random pairs of 1 to 3 digits, folded into a sum and a checksum.
`digits.py` mirrors the ★ arm, and its output is byte-identical.

```
[85, -1, -1, 8, -1, 522]
[71141, 71141, 60900]
2000 random pairs: sum 2210669, checksum 918445749
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every number of `n`'s width written out digit by digit,
two joined when their digits differ in one place and by 1 there, a
prime counted by its divisors, and the costs from `n` relaxed over the
joins until nothing changes; -1 when `n` or `m` is prime or `m` is
never reached. It draws 2000 random pairs of 1 or 2 digits, with a
third number `w` of the same width for P4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -1 when `n` or `m` is prime; otherwise -1 or at least `n + m`, just `n` when `n` is `m` |
| P3 | `n` and `m` swapped: the same answer |
| P4 | a third number `w`: when both legs through it are found, an answer no more than their costs less `w` |
| P5 | `m` one digit step from `n`, neither prime: `n + m` |
| P6 | each arm agrees with at least three of the other four |

P3 holds because a walk taken backwards passes the same numbers. It
prints `2000 pairs, sum 306489: checksum 185827766, 60000 checks over 5
arms: 0 failures` under every lane in Verification. A Python reading of
the same pairs, the same joins written out as text, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M1 first left out the up-front check that `m`
is not prime, which changes nothing: every step refuses to enter a
prime, so a prime `m` is never reached and the search answers -1 for it
either way. It was replaced by the start pushed onto the queue with a
cost of 0, though `n` itself counts.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the start pushed with no cost | P1 848, P2 126, P3 784, P4 115, P5 824, P6 848 |
| M2 | ★: the sieve marking from 2p, so 4 is left prime | P1 231, P2 17, P5 212, P6 231 |
| M3 | ordered: the frontier taken from its dearest end | P1 670, P3 676, P4 27, P6 670 |
| M4 | ordered: the start not counted in the cost | P1 848, P2 126, P3 784, P4 115, P5 824, P6 848 |
| M5 | spfa: a step allowed to borrow or carry into the next digit | P1 166, P6 166 |
| M6 | spfa: 1 taken as a prime | P1 8, P2 8, P6 8 |
| M7 | strings: only raising a digit tried | P1 614, P3 379, P5 130, P6 614 |
| M8 | strings: entering a node costing nothing | P1 784, P2 784, P3 784, P5 824, P6 784 |
| M9 | solution: a digit's step down left out | P1 614, P3 379, P5 130, P6 614 |
| M10 | solution: the walk never stopping at m | P1 848, P2 64, P5 824, P6 848 |

## Benchmarks

The bench runs the ★ arm on four digits, the constraints' most: 600
rounds, the r-th walking between two numbers from 1000 to 9999 drawn
for it, in all five languages. Every implementation prints `600 rounds
over four digits: sum 20471955, checksum 726627331`. Each call sieves
afresh and walks from a binary heap: Kāra's `PriorityQueue`, Rust's
`BinaryHeap` of `Reverse` pairs, Go's `container/heap`, and in C a
binary heap of its own, grown by doubling; C mallocs and frees its
sieve, costs and heap each call.

BENCHTAB

## Verification

All five arms print the same output as `digits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

One arm of my own checked clean as written, the correcting one: its
`Vec.filled(limit, -1)` costs, `for v in [u - place, u + place]` with
`v / place / 10 != u / place / 10` for a carry, `(0..limit).map(|x| x <
2 or (2..x).take_while(|d| d * d <= x).any(|d| x % d == 0))`, and
`while let Some(u) = line.pop_front()`. The other three drew what Rust
habits bring. `PriorityQueue.min_first()`, written in two arms, drew
E0236: `PriorityQueue.new()` pops the smallest first, and `karac fix`
wrote it. `10.pow(width)` with an `i64` width drew E0200, `pow` taking
a `u32` exponent as in Rust, and `char.from_digit(d, 10)` the same for
its digit; `karac fix` wrote `as u32` in both. `near.push(word.parse()
.unwrap())` drew E0236, `parse` taking its target only from an expected
`Option[T]` and not from the `Vec[i64]` it is pushed into, which Rust
infers; `karac fix` wrote `i64.parse(word)`. Their `SortedSet[(i64,
i64)]` with `pop_first()` and `remove`, `"0".repeat(width - text.len())
+ text`, `digits[i].to_digit(10).unwrap() + step`, `let word: String =
changed.iter().collect();`, `cost[u]` on a `Map`, and
`cost.get(v).map_or(true, |old| through < old)` passed as written. In
the differential, a closure written `|x: i64| -> Vec[i64] { .. }` drew
E0001, and `karac fix` removed `-> Vec[i64]`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 22 fixes; a second run found nothing left. `use
std::cmp::Reverse;` and `use std::collections::BinaryHeap;` became
`struct Solution {}`; `vec![true; 10000]` and `vec![i32::MAX; 10000]`
became `Vec.filled(..)`; `(n as usize, m as usize)` became `as i64`;
`BinaryHeap::new()` became `PriorityQueue.new()`, and with it every
`Reverse(..)` around a pushed pair and in the `while let` pattern was
dropped, Kāra's queue already popping the smallest first; `10usize
.pow(i)` became `10.pow(i)`; `||` and `&&` became `or` and `and`, and
`!` `not`; and in the glue `Solution::` became `Solution.` and the
closing `as i64` was dropped. `n.to_string().len() as u32`, `d + (v as
i32) < dist[v]` and `return d` from inside the `while let` passed as
written.
