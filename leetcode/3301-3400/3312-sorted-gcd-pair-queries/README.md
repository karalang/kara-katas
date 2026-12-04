# 3312. Sorted GCD Pair Queries

You are given an integer array `nums` of length `n` and an integer array
`queries`. Let `gcdPairs` be the greatest common divisors of every pair
`nums[i], nums[j]` with `0 <= i < j < n`, sorted in ascending order.
For each query `queries[i]`, return `gcdPairs[queries[i]]`.

```
nums = [2,3,4],   queries = [0,2,2]    ->  [1,2,2]
nums = [4,4,2,1], queries = [5,3,1,0]  ->  [4,2,1,1]
nums = [2,2],     queries = [0,0]      ->  [2,2]
```

**Constraints:** `2 <= n <= 10^5`, `1 <= nums[i] <= 5 * 10^4`, `1 <=
queries.length <= 10^5`, `0 <= queries[i] < n * (n - 1) / 2`.

## Approaches

| file | mechanism |
|---|---|
| `gcd.kara` ★ | pairs counted by their gcd from the top down: `m(m - 1)/2` pairs among the `m` multiples of `g`, less those already counted at `2g`, `3g`, ..., both sums taken over `(g..top + 1).step_by(g)`; running totals, and each query a `partition_point`. O(V log V + q log V), V the largest number |
| `gcd_mobius.kara` | by Möbius inversion: the pairs of gcd exactly `g` are the sum over `k` of `mu(k)` times the pairs among the multiples of `kg`, `mu` from a linear sieve; each query by a binary search written out with `lo` and `hi`. O(V log V + q log V) |
| `gcd_sweep.kara` | each distinct number, counted in a `Map[i64, i64]`, hands its count to every divisor found by trial up to its square root; the exact counts from the top down; the queries sorted by value with their places kept and answered in one pass up the gcds. O(V sqrt V + q log q) |
| `gcd_memo.kara` | the exact counts by memoized recursion, `exact(g)` the pairs among the multiples of `g` less `exact(2g)`, `exact(3g)`, ...; each gcd that some pair has goes into a `SortedMap` keyed by the running total just past its pairs, and a query `q` is the gcd at `higher(q)`. O(V log V + q log V) |
| `gcd_solution.kara` | a Rust solution as LeetCode's Rust users write it: `cnt_gcd[i] -= cnt_gcd[j]` over `(i..=mx).step_by(i)`, prefix sums in place, and `partition_point(\|&c\| c <= q)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's three examples and one
more (every pair of 1 to 6, asked for in order), one per line; then
100000 numbers, the constraints' most, all 50000, the most a number can
be, random from 1 to 50000, and multiples of 6, each with 100000 random
queries over all its pairs, folded into a sum and a checksum; then 2000
random arrays of 2 to 12 numbers from 1 to 60, every pair asked for in a
random order, folded the same way. `gcd.py` mirrors the ★ arm, and its
output is byte-identical.

```
[1, 2, 2]
[4, 2, 1, 1]
[2, 2]
[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 3]
sum 5000000000 checksum 808288196; sum 709389 checksum 154666528; sum 3284532 checksum 482183102
2000 random arrays: sum 149380, checksum 292271806
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the gcd of every pair `i < j` by Euclid's algorithm,
the list sorted, and each query read off it. It draws 2000 random
arrays of 2 to 12 numbers from 1 to 60, every pair asked for in a
random order, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | each answer from 1 to the largest number, and dividing two of them |
| P3 | the numbers in reverse order: the same answers |
| P4 | the queries in ascending order: answers that never go down |
| P5 | every number doubled: every answer doubled |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 147390: checksum 244520738, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, `math.gcd` over every
`itertools.combinations` pair, sorted, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M6 first left the pairs of gcd 2g out of what
is taken off, which no property could judge: every lane stopped on an
index out of bounds. M10 first started the prefix sums at 2, which
changes nothing: no pair has a gcd of 0, so the sum through 1 is the
count at 1 either way. They were replaced by the running total started
one past the pairs of gcd 1, and each count of multiples started at 1.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the pairs of larger gcds not taken off | P1 1819, P5 2000, P6 1819 |
| M2 | ★: a running total equal to the query counted as past it | P1 2000, P2 2000, P6 2000 |
| M3 | mobius: mu kept, not negated, for each new prime factor | P1 1026, P2 938, P5 1556, P6 1026 |
| M4 | mobius: the search never reaches the largest number | P1 103, P2 101, P5 103, P6 103 |
| M5 | sweep: the queries answered in their given order | P1 1672, P6 1672 |
| M6 | sweep: the running total started one past the pairs of gcd 1 | P1 1819, P5 2000, P6 1819 |
| M7 | memo: the larger gcds' pairs added, not taken off | P1 1819, P5 2000, P6 1819 |
| M8 | memo: each gcd keyed one past its running total | P1 1728, P6 1728 |
| M9 | solution: c * c / 2 pairs among c multiples | P1 1646, P5 1, P6 1646 |
| M10 | solution: each count of multiples started at 1 | P1 1262, P2 418, P6 1262 |

## Benchmarks

The bench runs the ★ arm on 30 arrays of 100000 numbers from 1 to
50000, the constraints' most, each with 100000 queries over all its
pairs, all drawn before any is answered, in all five languages. Every
implementation prints `30 arrays of 100000 numbers: sum 19557778,
checksum 327894733`.

BENCHTAB

## Verification

All five arms print the same output as `gcd.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `(g..top +
1).step_by(g).map(..).sum()` into an annotated `i64`, a linear sieve
that `break`s out of a `for` over a `Vec`, a `Map[i64, i64]` counted
with `count[x] = count.get(x).unwrap_or(0) + 1` and walked as `(x, c)`,
`order.sort_by_key(|i| queries[i])`, a recursive function taking `mut
ref Vec[i64]` for its memo, an `if` expression with a `sum()` in its
`else` inside a `map` closure, and `*ends.higher(q).unwrap().1` on a
`SortedMap[i64, i64]`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 32 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<i32>` and `Vec<i64>` became `Vec[i32]` and
`Vec[i64]`; `*nums.iter().max().unwrap() as usize` became `as i64`;
`vec![0; mx + 1]` and `vec![0i64; mx + 1]` became `Vec.filled(mx + 1,
0)`; `for &x in &nums` became `for x in ref nums` and `cnt_x[x as
usize]` lost its cast; `0i64` lost its suffix and `cnt_x[j] as i64` its
cast; `|&q|` and `|&c|` lost their `&`; and in the glue `&Vec<i64>`
became `ref Vec[i64]`, `|&x|` lost its `&`, `Solution::` became
`Solution.` and `queries.clone()` became `queries`. `(1..=mx).rev()`,
`(i..=mx).step_by(i)`, `cnt_gcd[i] -= cnt_gcd[j]` with `j` starting at
`i`, and `partition_point(..) as i32` passed as written.
