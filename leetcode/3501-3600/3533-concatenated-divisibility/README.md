# 3533. Concatenated Divisibility

You are given an array of positive
integers `nums` and a positive integer
`k`.

You need to find the
**lexicographically smallest
permutation** of `nums` such that the
decimal concatenation of its elements
is divisible by `k`. If no such
permutation exists, return an empty
array.

```
nums = [3,12,45], k = 5   -> [3,12,45]
nums = [10,5],    k = 10  -> [5,10]
nums = [1,2,3],   k = 5   -> []
```

In the first example `31245` is
divisible by `5`, and `[3,12,45]` is
already the smallest permutation. In
the second, `[10,5]` concatenates to
`105`, not divisible by `10`, but
`[5,10]` gives `510`, which is. In the
third, every concatenation ends in a
digit other than `0` or `5`, so none
is divisible by `5`. Lexicographic
order compares the permutations as
lists of integers, element by element
-- not as concatenated strings -- so
`[2,20]` is smaller than `[20,2]` even
though `"220"` and `"202"` compare the
other way at the second character.
Duplicate values are indistinguishable:
permutations that differ only by
swapping equal values are the same
permutation.

**Constraints:** `1 <= nums.length <=
13`; `1 <= nums[i] <= 10^5`; `1 <= k
<= 100`. Each arm is `fn
concatenated_divisibility(nums: ref
Vec[i64], k: i64) -> Vec[i64]` (the
solution arm as
`Solution.concatenated_divisibility`;
the brute arm as
`concatenated_divisibility_brute`),
keeping LeetCode's own method name
(`concatenatedDivisibility`) for the
question. The arms also handle the
out-of-constraint empty list (answer
`[]`).

## Approaches

Appending or prepending an element
changes a concatenation's remainder in
a way that depends only on the
element's value, its digit count, and
the other part's digit count, so every
arm works with remainders modulo `k`
and never builds the concatenated
number. The three arms find the
lexicographically smallest valid
permutation three different ways; only
the star arm stores remainder sets.

| file | mechanism |
|---|---|
| `concatenated_divisibility.kara` ★ | subset remainder sets as `u128` bitsets: `dp[mask]` holds every remainder the concatenation of exactly `mask`'s elements can take, built by prepending one element at a time -- prepending shifts every remainder of the rest by the same amount, so each transition is a rotation of the rest's bitset within `k` bits, OR-ed over the choice of first element -- then greedy lexicographic construction, keeping at each place the smallest remaining distinct value whose remainder leaves a completable suffix according to the same table; O(2^n * n) rotations, O(2^n) space |
| `concatenated_divisibility_solution.kara` | the Solution template's arm: depth-first search over the remaining multiset, extending a prefix one element at a time and always trying the remaining distinct values in ascending order, so the first complete prefix reached is the answer; a `(remaining mask, prefix remainder)` state whose continuations have all failed is memoised dead and never re-entered, bounding the search by the 2^n * k states; O(2^n * k * n) worst-case time, O(2^n * k) space |
| `concatenated_divisibility_brute.kara` | the statement literally: the distinct permutations of the sorted multiset are enumerated in lexicographic order by the classic next-permutation step (rightmost ascent, swap with the smallest larger element to its right, reverse the suffix), each permutation's concatenation remainder is folded element by element, and the first that folds to `0` is returned; no subset table, no memo, no pruning; O(n! * n) worst-case time, O(n) space |
| `differential.kara` | the three arms against an independent oracle (a forward dynamic program over masks storing the lexicographically smallest sequence for every `(used mask, remainder)` pair, extending by appending one unused element -- no bitset rotations, no backtracking, no permutation enumeration), fifteen more properties |

Idiomatic probing notes. The natural
first spelling of the brute arm --
iterating `nums.permutations()` -- does
not exist: `karac check` answers
`error[E0236]: no method 'permutations'
on type 'Vec'`, and
`nums.combinations(2)` likewise
`error[E0236]: no method 'combinations'
on type 'Vec'` (ledger row
B-2026-12-24-14). That is a stdlib gap,
not worked around silently: the brute
arm hand-rolls the next-permutation
step, which is also what makes it
enumerate each distinct arrangement of
a multiset with duplicates exactly
once. A `[false; 4]` literal for a
`Vec[bool]` table is rejected with
`error[E0200]: a '[v; n]' literal
builds an 'Array', not a 'Vec': write
'Vec.filled(4, false)'`, and
`Vec.filled` is what every table here
uses, including `Vec.filled(masks,
0u128)` for the star arm's bitsets and
`Vec.filled(masks * k, [])` for the
oracle's sequence table (each slot an
independent empty vector). Everything
else probed worked exactly as written:
`u128` remainder bitsets with shifts by
an `i64` amount (`1u128 << k`,
`(b << s) | (b >> (k - s))`), sorting a
cloned `Vec[i64]`, lexicographic
comparison of `Vec[i64]` values with
`<`, `<=` and `==` in the oracle and
the differential properties, recursion
carrying `mut ref` tables and path
(`search(..., mut dead, mut path)`,
with `path.pop()` on backtrack), a
tuple return `(Vec[i64], i64)` from the
harness's `random_case` destructured as
`let (nums, k) = ...`, nested
`Vec[Vec[i64]]` case literals, and
`answer.iter().map(|v| f"{*v}").collect()`
joined with `","` to print the answers.
No other diagnostic was hit in any arm,
the differential, or the bench, and no
silent workaround is hidden anywhere.

All three arms print the same 3 lines:
the three examples above plus `[5]`,
`k = 5` (divisible alone), `[4]`,
`k = 5` (not), `[1]`, `k = 1`,
`[12,3,45]`, `k = 5` (input order does
not matter), `[2,3]`, `k = 8` (only
`[3,2]` works), `[2,2]`, `k = 11` and
`[5,5,10]`, `k = 10` (duplicates),
`[100000]`, `k = 10` (the largest
value), `[20,2]`, `k = 11`
(lexicographic order is on the integer
list: `[2,20]`, not `[20,2]`), `[3,1,2]`,
`k = 1` (everything divisible, so the
sorted list), `[99,99,99]`, `k = 9`,
`[100,10,1]`, `k = 11` (mixed digit
lengths, no permutation works), `[]`,
`k = 5` (out of constraint),
`[7,7,7,7]`, `k = 7`, and `[10,10,5]`,
`k = 3` (duplicates, no permutation
works), in order: `[3,12,45] [5,10] []
[5] [] [1] [3,12,45] [3,2] [2,2]
[5,5,10] [100000] [2,20] [1,2,3]
[99,99,99] [] [] [7,7,7,7] []`; a big
case, 16 cases of `n = 8` with values
in `1..=100000` and `k` in `90..=100`
drawn from the LCG (seed `1234567`:
the 8 values, then `k`; 7 of the 16
have an answer) (`big case: checksum
802368293`); and 1000 random cases
from the LCG (seed `3533`: `n` in
`1..=7` drawn first, then each
element's magnitude class -- `1..=9`,
`1..=99`, or `1..=100000`, so
duplicates and mixed digit lengths are
common -- then `k` in `2..=100`; 312
of the 1000 have an answer) (`1000
random cases: checksum 671893754`).
The checksum folds in each answer as
`check = (check * 131 + len + 1) %
1000000007` followed by `check =
(check * 131 + v) % 1000000007` for
each element `v`, so `[]` and a
one-element answer fold differently.
`concatenated_divisibility.py` mirrors
the ★ arm (subset remainder bitsets
with greedy construction) with
identical generation, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: a forward dynamic program over
masks storing, for every `(used mask,
remainder)` pair, the lexicographically
smallest sequence realising it,
extended by appending one unused
element at a time. Keeping only the
smallest sequence per state is safe
because every completion of a state
appends the same suffixes. The input
is not sorted -- indices are distinct
even when values repeat, and comparing
candidate sequences lexicographically
handles duplicates. No bitset rotations
(the star arm), no backtracking search
(the solution arm), no permutation
enumeration (the brute arm). 1000
random cases from the LCG (seed
`3533`, the same generation as the
harness: `n` in `1..=7`, magnitude
classes `1..=9` / `1..=99` /
`1..=100000`, `k` in `2..=100`).

| | property |
|---|---|
| P1 | the three arms equal the forward-DP oracle |
| P2 | the answer is empty or a full permutation, never part of one |
| P3 | a non-empty answer's concatenation is divisible by `k` |
| P4 | a non-empty answer uses exactly the input multiset |
| P5 | reversing the input order changes nothing |
| P6 | rotating the input order changes nothing |
| P7 | with `k = 1` the answer is the sorted list |
| P8 | for the largest proper divisor `d` of `k`, an answer for `k` implies an answer for `d` no larger lexicographically |
| P9 | a valid sorted list is the answer; a valid reverse-sorted list bounds the answer above |
| P10 | a valid input order bounds the answer above |
| P11 | a single element answers itself exactly when `k` divides it |
| P12 | the empty list answers `[]` on every arm |
| P13 | all copies of one value answer the constant list exactly when it is divisible |
| P14 | the arms agree |
| P15 | a non-empty answer has the input's total digit count |
| P16 | doubling the multiset (checked for `n <= 5`): an answer implies a doubled answer no larger than the answer concatenated with itself |

All 23,000 checks pass: `1000 cases:
checksum 671893754, 23000 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 40 cases
of `n = 13` (the constraint maximum)
with values in `1..=100000` and `k`
in `90..=100`, drawn from the LCG
(seed `3533`: the 13 values, then
`k`, per case), folding each case's
answer into the checksum. Each case
builds the full 8192-entry subset
table -- about 53,000 bitset rotations
of `u128` remainder sets -- and then
constructs the answer greedily, so the
work per case is the table, not the
construction; with `k` near 100 the
remainder sets are wide and few
rotations collapse. Generation is
inside the timed region for every
implementation, but it is 14 LCG draws
against the table's 53,000 rotations,
so it does not move the numbers. Every
implementation prints `40 cases:
checksum 66642512`; that sink was
verified on the Kāra bench under
`__mir-run` and on the Rust, C and
Python mirrors, and `bench.sh` checks
the compiled Kara sink against the
Rust, C and Go mirrors before timing.
Go has no 128-bit integer, so its
mirror spells the remainder bitset as
a pair of `uint64` words with the
rotation written out over the pair;
the C mirror uses `unsigned __int128`
and the Rust mirror `u128`, matching
the Kāra arm's representation.

BENCHTAB

Measured by hand under the build lock (load about 3.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 46 ms, Rust 45 ms (51 ms overflow-checks), C 46 ms, Python 1.14 s. Sinks identical across Kara/Rust/C/Python.
Go mirror untested, no Go toolchain.
