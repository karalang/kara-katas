# 2998. Minimum Number of Operations to Make X and Y Equal

You are given two positive integers `x` and `y`.

In one operation, you can do one of the four following operations:

1. Divide `x` by `11` if `x` is a multiple of `11`.
2. Divide `x` by `5` if `x` is a multiple of `5`.
3. Decrement `x` by `1`.
4. Increment `x` by `1`.

Return *the **minimum** number of operations required to make* `x`
*and* `y` *equal.*

```
x = 26, y = 1   ->  3
x = 54, y = 2   ->  4
x = 25, y = 30  ->  5
```

**Constraints:** `1 <= x, y <= 10^4`.

## Approaches

| file | mechanism |
|---|---|
| `steps.kara` ★ | at or below y only steps up help, y - x of them; above y, the walk down against bringing x to a multiple of 5 or of 11, down by the remainder or up to the next one, and dividing; each of the four recursed on and memoized in a `Map[i64, i64]`. O(log x) values |
| `steps_plain.kara` | ★'s recursion with nothing remembered, the four ways and the walk down taken with a chain of `min`. O(4^log5(x)) |
| `steps_bfs.kara` | a breadth-first search from x over the four operations, kept to 1 to max(x, y) + 11, with a `VecDeque` queue drained by `while let Some(v) = queue.pop_front()` and a `Vec` of distances. O(max(x, y)) |
| `steps_relax.kara` | distances to y rather than from x: every value from 1 to max(x, y) + 11 starts at \|v - y\|, and sweeps relax each through v - 1, v + 1, v / 5 and v / 11 until one changes nothing. O(max(x, y) * sweeps) |
| `steps_solution.kara` | a Rust solution as LeetCode's Rust users write it: a breadth-first search with `std::collections::VecDeque` of (value, steps) pairs and `vec![false; 20001]` of values seen, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^4,
LeetCode's most, to 1, 1 to 10^4, and 9999 to 1; then the steps' sum
and a checksum over 1000 random pairs up to 10^4, x a multiple of 5, of
11 or neither. 1000 pairs rather than more because the search and the
sweeps cover up to 10^4 values for every pair. `steps.py` mirrors the
★ arm and its output is byte-identical.

```
3 4 5
8 9999 9
1000 random pairs: steps 2055641, checksum 435478841
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every value one operation away, then two, and so on,
with no bound on how high a value may go, kept in a `Set[i64]` of
values seen, until y is among them. It draws 2000 random pairs up to
120, x a multiple of 5, of 11 or neither, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | x at or below y: y - x; and x == y: 0 |
| P3 | the answer is at most \|x - y\| |
| P4 | x one more or one less, when at least 1: an answer within one |
| P5 | x a multiple of 5 or of 11: at most one more than the answer from the quotient |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, steps 52365: checksum 639145333,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same pairs gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the walk down priced as x + y | P1 473, P3 405, P4 40, P6 473 |
| M2 | ★: the climb to the next multiple counted one short | P1 234, P6 234 |
| M3 | plain: dividing by 11 never tried | P1 65, P5 34, P6 65 |
| M4 | plain: the climb to a multiple of 5 counted one short | P1 218, P6 218 |
| M5 | bfs: no value above max(x, y) visited | P1 139, P4 343, P6 139 |
| M6 | bfs: each step counted as two | P1 1977, P2 995, P3 1517, P4 1999, P5 303, P6 1977 |
| M7 | relax: the step down never relaxed | P1 83, P4 335, P6 83 |
| M8 | relax: a division by 5 counted as two | P1 494, P5 240, P6 494 |
| M9 | solution: values past 100 never visited | P1 136, P3 49, P4 190, P6 136 |
| M10 | solution: the steps counted from 1 | P1 982, P3 405, P4 34, P5 222, P6 982 |

## Benchmarks

The bench draws 10^6 random pairs up to 10^4, LeetCode's most, all
first, then answers each 20 times by the ★ arm in all five languages,
every answer folded into the checksum. Rust and Go memoize in their
standard hash maps; C, which has none, in a 256-slot open-addressing
table emptied after each pair. Every implementation prints `1000000
pairs up to 10000, 20 rounds: checksum 977511246`.

BENCHTAB

## Verification

All five arms print the same output as `steps.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`for d in [5, 11]` over an array literal, `if let Some(known) =
memo.get(x) { return *known; }`, `VecDeque.new()` with `push_back`
and `while let Some(v) = queue.pop_front()`, `(0..top + 1).map(|v| (v -
y).abs()).collect()`, and `seen.insert(w)` as the test that a value is
new.

LeetCode's Rust template took 10 `karac fix` edits in one run, the
wrapper included: `use std::collections::VecDeque` went and `struct
Solution {}` came for the `impl`; `vec![false; 20001]` became
`Vec.filled(20001, false)` and `VecDeque::new()` `VecDeque.new()`;
`vec![v - 1, v + 1]` became the list literal `[v - 1, v + 1]`, which
`next.push(..)` then grows as a `Vec`; `&&` became `and` and `!`
`not`; `Solution::` took `.`, and the final `as i64` went. The `(x,
0)` tuples in the queue, `while let Some((v, d))`, `for w in next`
and `seen[w as usize]` passed as written.
