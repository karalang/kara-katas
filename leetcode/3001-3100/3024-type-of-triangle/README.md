# 3024. Type of Triangle

You are given a **0-indexed** integer array `nums` of size `3` which can
form the sides of a triangle.

- A triangle is called **equilateral** if it has all sides of equal
  length.
- A triangle is called **isosceles** if it has exactly two sides of
  equal length.
- A triangle is called **scalene** if all its sides are of different
  lengths.

Return *a string representing the type of triangle that can be formed*
*or* `"none"` *if it **cannot** form a triangle.*

```
nums = [3, 3, 3]  ->  "equilateral"
nums = [3, 4, 5]  ->  "scalene"
```

**Constraints:** `nums.length == 3`; `1 <= nums[i] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `triangle.kara` ★ | the sides sorted, no triangle when the two shorter ones reach no further than the longest, then the kind read off the sorted sides: the shortest equal to the longest is all three equal, a neighbour pair equal is two. O(1) |
| `triangle_set.kara` | the kind as the number of distinct sides, counted in a `Set`: one is equilateral, two isosceles, three scalene; the triangle test as the longest side shorter than the perimeter less it. O(1) |
| `triangle_match.kara` | every side checked against the other two together, then a `match` on which of the three pairs are equal: all three, any one, or none. O(1) |
| `triangle_pairs.kara` | the equal pairs counted over the three ways to pick two sides, 3, 1 or 0, and the triangle test as every pair longer than the third side, both over one array of index pairs. O(1) |
| `triangle_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut nums: Vec<i32>` sorted in place with `sort_unstable`, and the kind as a `&str` turned `.to_string()` at the end, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; every
triple of sides from 1 to 40, each kind counted, equilateral,
isosceles, scalene and none; then the triangles counted and a checksum
over 20000 random triples up to 3, 10 or 100, LeetCode's most.
`triangle.py` mirrors the ★ arm and its output is byte-identical.

```
equilateral scalene
40 3480 28500 31980
20000 random triples: 10464 triangles, checksum 607591432
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a triangle when every side is shorter than the other
two together, and then the kind by how many sides have another of the
same length, all three, exactly two, or none. It draws 2000 random
triples of sides up to 3, 6 or 100, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the sides in each of the six orders: the same answer |
| P3 | every side doubled: the same answer |
| P4 | every side plus the longest: never `"none"`, and the same answer when it was a triangle |
| P5 | the answer is one of the four names, and `"equilateral"` only for three equal sides |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 triples, 1031 triangles: checksum
877052892, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same triples gives the
same count and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: two sides that reach just as far as the longest a triangle | P1 368, P6 368 |
| M2 | ★: only the shorter pair looked at for two equal | P1 342, P6 342 |
| M3 | set: the longest against the perimeter, not the other two | P1 969, P6 969 |
| M4 | set: two distinct sides called scalene | P1 933, P6 933 |
| M5 | match: the last side never checked | P1 351, P2 969, P6 351 |
| M6 | match: three equal sides taken for two | P1 98, P6 98 |
| M7 | pairs: a pair of sides that reaches as far as the third enough | P1 368, P6 368 |
| M8 | pairs: the last pair never counted | P1 621, P2 1446, P5 138, P6 621 |
| M9 | solution: the sides never sorted | P1 797, P2 1446, P5 254, P6 797 |
| M10 | solution: the shortest equal to the middle one called equilateral | P1 135, P5 135, P6 135 |

## Benchmarks

The bench draws 200000 triples of sides up to 3, 10 or 100, all first,
then answers each 10 times by the ★ arm in all five languages, the
length of each name folded into the checksum. The Kāra, Rust and C
twins build each name as a new heap string (C with `strdup`, freed by
the caller), as `String` is; Go's and Python's strings are immutable
and come back without a copy. Every implementation prints `200000
triples, 10 rounds: checksum 492981237`.

BENCHTAB

## Verification

All five arms print the same output as `triangle.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `"none".to_string()`
for a `String` return, `nums.iter().max().unwrap()` and a typed `sum`,
a `Set[i64]` collected from `iter().cloned()`, a `match` on a tuple of
three `bool`s with `_` in a slot, and a closure over an array of index
pairs taking `|(i, j)|` and indexing `nums[3 - i - j]`. The harness's
`match kind.as_str()` on string literals passed too. The differential's
P4 first added 7 to every side and asked for a triangle every time;
the first run failed it 1400 times, as 7 does not close the gap for a
long side, and it became the longest side added, which always does.

LeetCode's Rust template took 14 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `mut nums:
Vec<i32>` became `nums: own Vec[i32]` with a `let mut nums = nums`;
`sort_unstable` became `sort`; `||` became `or`; `Vec<..>` became
`Vec[..]`, the `&Vec<i64>` parameter `ref Vec[i64]`, the `|&x|` lost
its `&` and `Solution::` took `.`. The `let kind = if .. { "equilateral"
} else ..` with `kind.to_string()` passed as written.
