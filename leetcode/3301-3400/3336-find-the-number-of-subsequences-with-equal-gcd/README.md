# 3336. Find the Number of Subsequences With Equal GCD

You are given an integer array `nums`. Count the pairs of non-empty
subsequences `(seq1, seq2)` that share no index of `nums` and whose
gcds are the same, modulo `10^9 + 7`.

```
nums = [1,2,3,4]    ->  10
nums = [10,20,30]   ->  2
nums = [1,1,1,1]    ->  50
```

**Constraints:** `1 <= nums.length <= 200`, `1 <= nums[i] <= 200`.

## Approaches

| file | mechanism |
|---|---|
| `gcd.kara` ★ | a table by the gcd of the first subsequence and the gcd of the second, 0 standing for one still empty, cloned per number: each number is left out, joins the first, or joins the second, moving its count to the new pair of gcds; the answer the diagonal past 0. O(n m^2), `m` the largest number |
| `gcd_memo.kara` | recursion with a memo: the pairs from the number at `i` on, given the two gcds so far, are those that leave it out, put it in the first and put it in the second; the memo a flat `Vec` indexed by `i` and both gcds, passed down as `mut ref`. O(n m^2) |
| `gcd_mobius.kara` | by counting multiples: the pairs whose gcds are multiples of `d1` and `d2` are 3^(both) 2^(only one) 2^(only the other), less the ways with a side empty, the numbers both divide being the multiples of the lcm; Möbius inversion over both multiples, the Möbius values from a sieve, leaves the pairs with both gcds exactly `g`. O(m^2 log m + n m) |
| `gcd_sparse.kara` | the table kept sparse: a `SortedMap[(i64, i64), i64]` from each pair of gcds some choice reaches to how many reach it, a new map per number, the answer a `filter` and `fold` over the entries. O(n p log p), `p` the pairs reached |
| `gcd_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![vec![0i64; 201]; 201]` by the two gcds, a `clone` per number with `continue` past the empty cells, and a nested `fn gcd` on `usize`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (one number, two whose gcds differ, and two the same), on one
line; then 200 numbers, the constraints' most (every one 200, the
largest; 6, 10 and 15 in turn, any two of which share a factor that
the third does not; and random from 1 to 60); then 2000 random arrays
of 1 to 10 numbers, each a base of 1 to 4 times 1 to a top of 1 to 12,
folded into a sum and a checksum. `gcd.py` mirrors the ★ arm, and its
output is byte-identical.

```
[10, 2, 50, 0, 0, 2]
[137428029, 622174870, 169836901]
2000 random arrays: sum 10905716, checksum 141245827
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to give each number to neither subsequence,
the first or the second, counted through like an odometer in base 3;
kept when both are non-empty and the greatest number, from the smallest
down, that divides all of one is the same as for the other. It draws
2000 random arrays of 1 to 7 numbers, each a base of 1 to 4 times 1 to
a top of 1 to 8, all before any arm answers. The counts there stay
below the modulus.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | even, since the two subsequences can trade places, and no more than 3^n |
| P3 | the array reversed: the same count |
| P4 | every number times 3: the same count |
| P5 | every number divided by the gcd of them all: the same count |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 414454: checksum 984530278, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, every `itertools.product` of the three sides, gives
the same sum and checksum. On a failure it prints the first ten and
then the count by property. The solution arm's table is 201 by 201
whatever the numbers, which makes this differential slow under `karac
__mir-run`: about three and a half minutes.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a number joining the second side leaving its gcd as it was | P1 1450, P6 1450 |
| M2 | ★: no number left out | P1 1302, P6 1302 |
| M3 | memo: two empty subsequences counted as a pair | P1 2000, P2 2000, P6 2000 |
| M4 | memo: the first side's gcd taken with the second's | P1 1166, P2 437, P3 1187, P6 1166 |
| M5 | mobius: every multiple of a prime given Möbius value 0 | P1 1655, P2 995, P4 1716, P5 1298, P6 1655 |
| M6 | mobius: the numbers both divide lost when their lcm is the largest | P1 835, P2 406, P4 534, P5 1048, P6 835 |
| M7 | sparse: the choice that leaves a number out dropped | P1 1302, P6 1302 |
| M8 | sparse: the pair of empty subsequences counted | P1 2000, P2 2000, P6 2000 |
| M9 | solution: the pairs whose gcd is 1 not counted | P1 291, P4 291, P5 925, P6 291 |
| M10 | solution: the second side's gcd taken with the first's | P1 1166, P2 437, P3 1187, P6 1166 |

## Benchmarks

The bench runs the ★ arm on 4 arrays of 200 numbers, the constraints'
most, from 1 to 200, the largest, all drawn before any is answered, in
all five languages. Every implementation prints `4 arrays of 200
numbers: sum 1034514412, checksum 256459703`. C keeps each table in one
flat allocation and swaps two of them rather than cloning.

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

All four arms of my own checked clean as written: `ways.clone()` of a
`Vec[Vec[i64]]` updated while the old one is read, `nums.iter().max().unwrap()`,
a recursive function whose early `return` is an `if` expression, a
flat memo indexed `(i * side + g1) * side + g2`, a Möbius sieve over
`Vec[bool]` and `Vec[i64]`, `nums.iter().filter(|x| x % d == 0).count()`
stored into a `Vec[i64]`, a `SortedMap` with tuple keys read with
`get(key).unwrap_or(0)`, a `for ((g1, g2), w) in ways.iter()` loop, and
a `filter(|((g1, g2), _)| ..)` followed by a `fold` over the map.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 21 fixes; a second run found nothing left. The nested `fn
gcd` was lifted to the top level with its `usize`s made `i64`; `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`;
`vec![vec![0i64; 201]; 201]` became `Vec.filled(201, Vec.filled(201,
0))`; `for &x in &nums` became `for x in ref nums`, and `let x = x as
usize;` became `as i64`; `0i64` lost its suffix; and in the glue
`&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`, `Solution::`
became `Solution.` and the closing `as i64` was dropped. The ranges
`0..=200` and `1..=200`, `continue`, and `dp.clone()` passed as
written.
