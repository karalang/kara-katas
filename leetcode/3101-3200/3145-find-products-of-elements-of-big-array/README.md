# 3145. Find Products of Elements of Big Array

The powerful array of a non-negative integer `x` is defined as the
shortest sorted array of powers of two that sum up to `x`; for example
the powerful array of 11 is `[1, 2, 8]`. The array `big_nums` is created
by concatenating the powerful arrays for every positive integer `i` in
ascending order: 1, 2, 3, and so forth. Thus, `big_nums` begins as `[1,
2, 1, 2, 4, 1, 4, 2, 4, 1, 2, 4, 8, ...]`. You are given a 2D integer
matrix `queries`, where for `queries[i] = [from_i, to_i, mod_i]` you
should calculate `(big_nums[from_i] * big_nums[from_i + 1] * ... *
big_nums[to_i]) % mod_i`. Return an integer array `answer` such that
`answer[i]` is the answer to the `i`-th query.

```
queries = [[1, 3, 7]]             ->  [4]
queries = [[2, 5, 3], [7, 7, 4]]  ->  [2, 2]
```

**Constraints:** `1 <= queries.length <= 500`, `queries[i].length == 3`,
`0 <= queries[i][0] <= queries[i][1] <= 10^15`,
`1 <= queries[i][2] <= 10^5`.

## Approaches

The powerful array of `i` is its set bits, lowest first, so `big_nums`
lists the set bits of 1, 2, 3, ... and a product of its elements is 2 to
the sum of their bit positions. A query is then `2^(S(to + 1) - S(from))
mod m`, where `S(k)` sums the positions of the first `k` elements. Those
`k` elements are all the set bits of the numbers below some `n`, plus
the lowest few set bits of `n`; with `k` up to `10^15 + 1`, `n` stays
below `2^50`. The arms differ in how they count the set bits below `n`
and how they find `n`.

| file | mechanism |
|---|---|
| `big.kara` ★ | per bit `b`: below `n` it is set in `n >> (b + 1)` whole runs of `2^b`, plus the part of the last run past `2^b`; `n` by binary search over `[0, 2^50]`, and the power by square and multiply. O(q log^2 R) |
| `big_digits.kara` | the count from `n`'s own bits, high to low: at each set bit `b` the numbers sharing `n`'s higher bits with a 0 at `b` are one block of `2^b`, holding the ones above `b` in each and `b 2^(b-1)` among the low bits; `n` built greedily a bit at a time, high to low, keeping a bit while the count stays within `k`. O(q log^2 R) |
| `big_recursive.kara` | the count by recursion on `n`'s highest bit `b`: the closed form below `2^b`, and each number `2^b + x` past it is `x` with one bit more; `n` by binary search, its lowest bits peeled off with `rest & -rest` and `trailing_zeros`, and the power by recursive halving. O(q log^2 R) |
| `big_descent.kara` | a walk down the binary trie of 0 to `2^50 - 1` from the root: the left half's set bits in closed form (the ones fixed above it in every number, plus `h 2^(h-1)` of its own), taken whole when the first `k` elements reach past it; the walk ends at the number holding the `k`-th element, with no counting function and no search. O(q log R) |
| `big_solution.kara` | a Rust solution as LeetCode's Rust users write it: `count`, `f` and `pow` as functions nested inside the method, the set bits of `1..=n` counted per bit over cycles of `2^(i+1)` with `std::cmp::max`, `n` by binary search, an `i32` result; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; four batches
of 500 queries, the constraints' most, from anywhere up to `10^15`, the
constraints' farthest, over ranges of 1 to `10^15` indices with moduli
up to `10^5`; then four batches of 500 queries within the first 250
indices with moduli up to 1000; each set of answers folded into a
checksum. `big.py` mirrors the ★ arm, and its output is
byte-identical.

```
[4] [2, 2]
2000 far queries: checksum 139565062
2000 near queries: checksum 619006886
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: `big_nums` is built out to 400 elements, each `i` from 1
on adding its powers of two smallest first, and a query multiplies its
elements one by one under the modulus. It draws 1000 near queries
within the first 250 indices with moduli up to 1000, and 1000 far
queries reaching to `10^15` with moduli up to `10^5`, all before any arm
answers. P1 is asked of the near queries only, which the literal reading
can reach; the other properties hold anywhere.

| | property |
|---|---|
| P1 | the answer is the literal reading's (near queries) |
| P2 | the range split in two at a random point: the product of the halves' answers |
| P3 | the modulus tripled: the same answer under the modulus |
| P4 | each end alone under `2^31`: a power of two below it, or 0 |
| P5 | the answer lies below the modulus, and is not 0 when the modulus is odd and above 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 queries, near checksum 661988373, 53660
checks over 5 arms: 0 failures` under every lane in Verification (a
check is counted only where its property applies: P1 on the near
queries, P2 where the range has two or more indices). A Python reading
of the same near queries, `big_nums` built as a list and its slices
multiplied out in big integers before one reduction, gives the same
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. Three first mutants were swapped for the M1, M5
and M9 listed below. Two, the ★ arm's last run counted whole and the
solution arm's count taken over n, each drove a leftover-bit loop past
bit 63 and stopped the differential with a shift amount out of range
under both backends; the third, the recursive arm's remainder with its
bits left out, set the leftover loop to about 10^15 steps and was
stopped by hand.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every position below n counted one too high | P1 927, P6 1681 |
| M2 | ★: the leftover elements taken as the lowest positions, set in n or not | P1 612, P6 1592 |
| M3 | digits: the ones above a block not counted in it | P1 942, P6 1937 |
| M4 | digits: the n to stop at built low bit first | P1 959, P6 1953 |
| M5 | recursive: the high bit left out of the positions past it | P1 928, P2 370, P6 1680 |
| M6 | recursive: the half power not squared | P1 971, P2 1453, P6 1958 |
| M7 | descent: the fixed ones not counted in the left half | P1 949, P6 1944 |
| M8 | descent: the leaf's bits taken highest first | P1 790, P6 1782 |
| M9 | solution: the leftover bits' positions counted one too high | P1 733, P2 36, P6 1687 |
| M10 | solution: the exponent halved twice a step | P1 930, P2 1272, P6 1915 |

## Benchmarks

The bench runs the ★ arm on four batches of 500 queries, the
constraints' most, from anywhere up to `10^15` over ranges of up to
`10^15` indices with moduli up to `10^5`; all drawn before any is
answered, each answered 2 rounds over, in all five languages. Every
implementation prints `4 batches of 500 queries, 2 rounds: checksum
639177794`.

BENCHTAB

## Verification

All five arms print the same output as `big.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

`big.kara` was written with `let (bits, mut sum) = below(low)`;
`karac check` refused it with E0001 (`mut` inside a pattern is Rust's
form; Kāra puts it before the whole pattern), and `karac fix` made it
`let mut (bits, sum)`. The other arms and the differential checked
clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 32 fixes; a second run found nothing left. The three
functions nested in the method (`count`, `f`, `pow`) were hoisted to
the top level, in the order `f`, `count`, `pow`, ahead of a new
`struct Solution {}`; `pow`'s `mut b` and `mut e` parameters became
plain parameters rebound with `let mut b = b;` and `let mut e = e;`;
`let (mut lo, mut hi) = (1i64, 1i64 << 50)` became `let mut (lo, hi) =
(1, 1 << 50)` and `let (c, mut s)` became `let mut (c, s)`; the `1i64`
in `count` lost its suffix; `std::cmp::max` became `max`;
`Vec<Vec<i64>>` and `Vec<i32>` became `Vec[Vec[i64]]` and `Vec[i32]`;
and in the glue `Solution::` became `Solution.`, the
`queries.clone()` became `queries`, and `|&x|` became `|x|`. The `as
i32` and `as i64` casts were kept as written.
