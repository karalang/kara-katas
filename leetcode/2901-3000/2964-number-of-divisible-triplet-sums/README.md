# 2964. Number of Divisible Triplet Sums

Given a **0-indexed** integer array `nums` and an integer `d`, return
*the number of triplets* `(i, j, k)` *such that* `i < j < k` *and*
`(nums[i] + nums[j] + nums[k]) % d == 0`.

```
nums = [3, 3, 4, 7, 8], d = 5  ->  3
nums = [3, 3, 3, 3], d = 3     ->  4
nums = [3, 3, 3, 3], d = 6     ->  0
```

**Constraints:** `1 <= nums.length <= 1000`; `1 <= nums[i] <= 10^9`;
`1 <= d <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `triplets.kara` ★ | the middle index j fixed in turn, with the remainders of every number before it counted in a `Map`; each k after j looks up the remainder an i needs. O(n^2) |
| `triplets_pairs.kara` | the last index k fixed in turn, with the remainder of every pair before it counted in a `Map`; k looks up the pair remainder it needs, then joins every earlier index as a new pair. O(n^2) |
| `triplets_sorted.kara` | the remainders sorted, and for each pair i < j the copies of the completing remainder among the places after j counted by two `partition_point`s on that tail. O(n^2 log n) |
| `triplets_classes.kara` | how many numbers fall in each remainder, in a `SortedMap`, and every choice of remainders a <= b <= c adding to a multiple of d counted by how the classes supply it: C(m, 3), C(m, 2) times the other, or the product. O(m^2) over m distinct remainders |
| `triplets_solution.kara` | a Rust solution as LeetCode's Rust users write it: the remainders before j in a `HashMap<i32, i32>`, looked up with `get(&need).unwrap_or(&0)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000
numbers, LeetCode's most, up to 10^9 with d = 7 and d = 1; then a total
and a checksum over 5000 random cases of 3 to 60 numbers up to 10 or
10^9 with d up to 5, 50 or 10^9. `triplets.py` mirrors the ★ arm and
its output is byte-identical.

```
3 4 0
23740339 166167000
5000 random cases: 8374578 triplets, checksum 13529946
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every triplet i < j < k taken in turn, its whole sum
formed, and kept when d divides it. It draws 2000 random cases of 3 to
12 numbers up to 10 or 100 with d up to 3, 7 or 50, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same count |
| P3 | every number plus d: the same count |
| P4 | every number and d doubled: the same count |
| P5 | at most C(n, 3), and exactly C(n, 3) with d = 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 49267 triplets: checksum
13337964, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the needed remainder left at d for a sum already divisible | P1 1039, P2 717, P5 2000, P6 1039 |
| M2 | ★: the numbers before j counted whole, not by remainder | P1 1472, P2 535, P3 535, P5 2000, P6 1472 |
| M3 | pairs: k paired with itself too | P1 1623, P2 846, P5 2000, P6 1623 |
| M4 | pairs: k's own remainder not taken first | P1 1021, P2 905, P3 535, P6 1021 |
| M5 | sorted: the tail starting at j itself | P1 1622, P5 2000, P6 1622 |
| M6 | sorted: the remainders left unsorted | P1 882, P2 990, P6 882 |
| M7 | classes: the two-alike case b = c skipped | P1 1255, P5 2000, P6 1255 |
| M8 | classes: two from b's class counted as ordered pairs | P1 894, P5 233, P6 894 |
| M9 | solution: k allowed to be j | P1 1597, P2 846, P5 2000, P6 1597 |
| M10 | solution: a missing remainder counted as one | P1 2000, P2 737, P5 2000, P6 2000 |

## Benchmarks

The bench draws 20 arrays of 1000 numbers up to 10^9, LeetCode's most,
with d up to 100, all first, then answers each 3 times by the ★ arm in
all five languages, every count folded into the checksum. The work is
the O(n^2) lookups, 1.5 million per answer. The C mirror keeps the
remainders in an open-addressing table cleared per array. Every
implementation prints `20 arrays of 1000 numbers, 3 rounds: checksum
311500424`.

BENCHTAB

## Verification

All five arms print the same output as `triplets.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`before.get(need) ?? 0` for a missing remainder, the sorted arm's two
`partition_point`s on the slice `rest[j + 1..n]` held in a `let`, and
the classes arm's `let Some(mc) = classes.get(c) else { continue; };`.

LeetCode's Rust template took 20 `karac fix` edits in one run, the
wrapper included: the `use std::collections::HashMap;` line went, and
`HashMap<i32, i32>` with `HashMap::new()` became `Map[i32, i32]` with
`Map.new()`; `struct Solution {}` came for the `impl`; `Vec<i32>`
became `Vec[i32]`; `let mut ans = 0;` took a `: i32`, the literal
having kept its default `i64` up to the `i32` return (E0200);
`cnt.get(&need).unwrap_or(&0)` lost both `&`s; the `&Vec<i64>`
parameter became `ref Vec[i64]`; the widening `as i64` on the call
went; `Solution::` took `.`, and `|&x|` lost its `&`. The nested `% d`s
in i32 and `*cnt.entry(..).or_insert(0) += 1` passed as written.
