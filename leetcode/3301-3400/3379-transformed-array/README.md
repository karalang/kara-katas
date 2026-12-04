# 3379. Transformed Array

You are given an integer array `nums` that wraps around at its ends.
Build `result`: for each place `i`, move `nums[i]` places from `i`, to
the right for a positive value and to the left for a negative one, and
set `result[i]` to the value there; a 0 stays put. Return `result`.

```
nums = [3,-2,1,1]  ->  [1,1,1,3]
nums = [-1,4,-1]   ->  [-1,-1,4]
```

**Constraints:** `1 <= nums.length <= 100`, `-100 <= nums[i] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `transform.kara` ★ | the place a move lands on is `i` plus the value taken modulo `n` into `0..n`, which `rem_euclid` gives; one `map` over `0..n`. O(n) |
| `transform_walk.kara` | the moves made one place at a time, as the statement tells them: a step of 1 or -1 for each unit of the value, wrapping at either end through an `if .. else if`. O(n * abs(value)) |
| `transform_remainder.kara` | the same place from the remainder that keeps the sign of `i` plus the value, `n` added and the remainder taken again, over `enumerate`. O(n) |
| `transform_copies.kara` | no remainder at all: enough copies of the array laid end to end with `cycle().take(..)` that a move of up to 100 either way stays inside, the middle copy's place read at `i` plus its value. O(n + 100) |
| `transform_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums.len() as i32`, `Vec::with_capacity`, and `nums[(((i as i32 + nums[i]) % n + n) % n) as usize]` pushed in a loop; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one value, a move of exactly `n`, and moves of -100 and 100 around
three values), on one line; then 100 values, the constraints' most
(random from -100 to 100, every value -100, and 0 to 99 each less 50),
each folded into a sum and a checksum, on one line; then 2000 random
arrays of 1 to 30 values from `-top` to `top`, a top of 0 to 100,
folded into a sum and a checksum. `transform.py` mirrors the ★ arm, and
its output is byte-identical.

```
[[1, 1, 1, 3], [-1, -1, 4], [-5], [-2, 0, 2, 4], [7, 7, -100]]
[(158, 608722079), (-10000, 30287656), (-100, 955787784)]
2000 random arrays: sum -15805, checksum 279651666
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each place, the place `j` it lands on searched among
all `n`, the one whose distance from `i` less the value is a whole
number of turns around the array. It draws 2000 random arrays of 1 to
12 values from `-top` to `top`, a top of 0 to 30, all before any arm
answers.

| | property |
|---|---|
| P1 | the result is the literal reading's |
| P2 | `n` values, each one of the array's; a 0 at place `i` gives 0 |
| P3 | the array turned one place, its first value moved to the end: the result turned the same way |
| P4 | every value negated and the array reversed: the result negated and reversed |
| P5 | every value cut to its remainder by `n`, keeping its sign: the result cut the same way |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 1325: checksum 987307008, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, each move walked one place at a time, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the remainder taken by Rust's sign rule, not into 0..n | P1 1296, P3 1448, P4 1499, P5 675, P6 1296 |
| M2 | ★: the move taken from 0, not from i | P1 1758, P2 377, P3 1758, P4 1751, P6 1758 |
| M3 | walk: a negative value walked to the right | P1 1439, P4 1566, P6 1439 |
| M4 | walk: the left end wrapping to the second last place | P1 1434, P3 1180, P4 1634, P5 1020, P6 1434 |
| M5 | remainder: n not added before the second remainder | P1 1296, P3 1448, P4 1499, P5 675, P6 1296 |
| M6 | remainder: the value subtracted, not added | P1 1566, P6 1566 |
| M7 | copies: the copies laid from the array reversed | P1 1738, P2 443, P3 1592, P6 1738 |
| M8 | copies: the place read without its value | P1 1725, P6 1725 |
| M9 | solution: the index without n added | P1 1296, P3 1448, P4 1499, P5 675, P6 1296 |
| M10 | solution: each place reading its own value | P1 1725, P6 1725 |

## Benchmarks

The bench runs the ★ arm on 100 values from -100 to 100, the
constraints' most, drawn once; then 800000 rounds, the r-th drawing one
value anew and transforming the array again, its values summed, in all
five languages. Every implementation prints `800000 rounds over 100
values: sum -2943493, checksum 280535018`. Each round builds a fresh
result; C mallocs and frees it.

BENCHTAB

## Verification

All five arms print the same output as `transform.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `(i +
nums[i]).rem_euclid(n)` as an index, `nums[i].abs()` as a range bound,
`nums.iter().enumerate().map(|(i, x)| nums[((i + x) % n + n) % n])`,
and `nums.iter().cycle().take(copies * n).collect()` into a `Vec[i64]`.
In the differential, `turned.rotate_left(1)` and `nums.contains(v)`
passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 14 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<i32>` became `Vec[i32]`; `Vec::with_capacity(..)`
became `Vec.with_capacity(..)`; `nums[j as usize]` became `nums[j]`;
and in the glue `&Vec<i64>` became `ref`, `|&x|` lost its `&` and
`Solution::` became `Solution.`. `nums.len() as i32`, `((i as i32 +
nums[i]) % n + n) % n`, and the glue's closing
`.into_iter().map(|x| x as i64).collect()` passed as written.
