# 3091. Apply Operations to Make Sum of Array Greater Than or Equal to k

You are given a **positive** integer `k`. Initially, you have an array
`nums = [1]`.

You can perform **any** of the following operations on the array **any**
number of times (**possibly zero**):

- Choose any element in the array and **increase** its value by `1`.
- Duplicate any element in the array and add it to the end of the
  array.

Return *the **minimum** number of operations required to make the
**sum** of elements of the final array greater than or equal to* `k`.

```
k = 11  ->  5
k = 1   ->  0
```

**Constraints:** `1 <= k <= 10^5`.

## Approaches

An increase made before a duplicate is copied along with it, so every
increase is best made first, to the one element there is, and the array
ends as copies of one value x: x - 1 increases, then ceil(k / x) - 1
duplicates. The total is least for x about the square root of k.

| file | mechanism |
|---|---|
| `operations.kara` ★ | every x from 1 to k tried as the value the copies end at, by `map` and `min`. O(k) |
| `operations_sqrt.kara` | the integer square root r by Newton's method, and only r and r + 1 tried. O(log k) |
| `operations_search.kara` | a binary search over the count t: t operations reach at best (1 + a)(1 + t - a) with a = t / 2, which grows with t, so the least t that reaches k is searched for. O(log k) |
| `operations_walk.kara` | the count raised one at a time, each count's splits into increases and duplicates tried by `any`, until one reaches k. O(k): about 2 sqrt(k) counts of up to 2 sqrt(k) splits each |
| `operations_solution.kara` | a Rust solution as LeetCode's Rust users write it: `x = (k as f64).sqrt().ceil() as i32` and `x - 1 + (k - 1) / x`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; the largest
k, the square 99856 = 316^2 and one past it; then every k from 1 to
2000 and 200 random k up to 100000, the operations summed and a
checksum. `operations.py` mirrors the ★ arm, and its output is
byte-identical.

```
5 0
631 630 631
2200 values of k: operations sum 164301, checksum 836578072
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, in two parts. For k up to 40, the arrays reachable from
`[1]` are searched breadth first, each a sorted `Vec` in a `Set` and
every operation tried on every element, and the answer is the first
level holding an array whose sum reaches k. Past 40, where that search
grows too large, every count a of increases is tried with the fewest
duplicates d, counted up one at a time, that make (1 + a)(1 + d) reach
k. It takes every k from 1 to 40 and 1960 random k up to 1000, all
drawn before any arm answers.

| | property |
|---|---|
| P1 | the operations are the literal reading's |
| P2 | k + 1: the same or one more |
| P3 | at most k - 1 (increases alone), and 0 exactly when k is 1 |
| P4 | with t the answer: t operations can reach k, and t - 1 cannot |
| P5 | s * s for s = 1 + k % 300: exactly 2s - 2 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 values of k, operations sum 79701:
checksum 492382177, 60000 checks over 5 arms: 0 failures` under every
lane in Verification, and a Python reading of the same values, by the
same search over tuples and the same plans, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: k / x rounded down, not up | P1 1832, P4 1832, P6 1832 |
| M2 | ★: one increase too many counted | P1 2000, P3 13, P4 2000, P5 2000, P6 2000 |
| M3 | sqrt: the square root itself never tried | P1 72, P4 72, P5 1992, P6 72 |
| M4 | sqrt: k / x rounded down, not up | P1 1832, P4 1832, P6 1832 |
| M5 | search: a count that reaches k exactly not enough | P1 158, P4 158, P5 1992, P6 158 |
| M6 | search: every operation a duplicate | P1 1987, P4 1987, P5 1992, P6 1987 |
| M7 | walk: the duplicates counted one short | P1 2000, P3 13, P4 2000, P5 2000, P6 2000 |
| M8 | walk: the count starting at 1 | P1 6, P3 6, P4 6, P5 8, P6 6 |
| M9 | solution: the value one past the root's ceiling | P1 241, P3 10, P4 241, P5 2000, P6 241 |
| M10 | solution: k / x rounded up one too often | P1 168, P3 10, P4 168, P5 2000, P6 168 |

## Benchmarks

The bench answers every k from 1 to 10000 by the ★ arm in all five
languages, every answer folded into the checksum. Every implementation
prints `every k from 1 to 10000: checksum 901880007`.

BENCHTAB

## Verification

All five arms print the same output as `operations.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of our own checked clean as written. The differential's
search first pushed each new array straight from `for made in [raised,
doubled]`; a bare `for` lends its elements, so `karac check` refused the
move (borrow_projection_copy, naming `.into_iter()` or `.clone()`), and
`karac fix` wrote `next.push(made.clone())`.

LeetCode's Rust template took 3 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added, `Solution::` became
`Solution.`, and the glue's `as i64` on the `i32` answer was dropped.
The `f64` square root, `ceil` and the casts carried over unchanged.
