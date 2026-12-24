# 3496. Maximize Score After Pair Deletions

You are given an array of integers `nums`. You
must repeatedly perform one of the following
operations while the array has more than two
elements:

- Remove the first two elements.
- Remove the last two elements.
- Remove the first and last element.

For each operation, add the sum of the removed
elements to your total score. Return the maximum
possible score you can achieve.

```
nums = [2,4,1]     ->  6
nums = [5,-1,4,2]  ->  7
```

**Constraints:** `1 <= nums.length <= 10^5`;
`-10^4 <= nums[i] <= 10^4`. Each arm is
`fn max_score(nums: Vec[i64]) -> i64` (the
solution arm as `Solution.max_score`; the brute
arm as `max_score_brute`), keeping LeetCode's own
method name (`maxScore`) for the question.

## Approaches

Every deleted element scores exactly once, so the
score is the total sum minus whatever survives.
Deletions only touch the ends, so the survivors
always form one contiguous block: one element
when `n` is odd, one adjacent pair when `n` is
even -- and every such block is reachable (delete
pairs from the longer side, and first-plus-last
while both sides remain). Maximizing the score is
therefore minimizing the surviving block. The
three arms differ in how they get there: iterator
terminals over a materialized pair-sum vector, a
hand-written scalar pass, and a literal interval
recursion that never uses the identity. `n = 1`
and `n = 2` score `0` in every arm: no operation
runs while at most two elements remain, and the
formula arms get that for free (`total` minus the
only element, or minus the only pair).

| file | mechanism |
|---|---|
| `pair_deletions.kara` ★ | reverse thinking with iterator terminals: `nums.iter().sum()` for the total, then total minus `*nums.iter().min().unwrap()` for odd `n`, or minus the minimum of the adjacent-pair sums materialized by `nums.windows(2).into_iter().map(\|w\| w[0] + w[1]).collect()` for even `n`; O(n) time, O(n) space for the pair sums on even `n` |
| `pair_deletions_solution.kara` | the Solution template's arm: the same total-minus-survivor identity computed by one explicit left-to-right loop carrying the previous element and tracking total, minimum single element and minimum adjacent-pair sum in three scalars -- no iterators, no pair-sum vector; O(n) time, O(1) space |
| `pair_deletions_brute.kara` | no identity at all: `best(l, r)` simulates the statement literally over the interval `nums[l..=r]` -- `0` while at most two elements remain, otherwise the best of deleting the first two, the last two, or the two ends, each scoring its pair plus the optimum of the interval left behind -- memoized over `(l, r)` in `Vec[Vec[i64]]` / `Vec[Vec[bool]]` tables with the array carried as `ref Vec[i64]`; O(n²) states, O(n²) space |
| `differential.kara` | the three arms against a literal oracle (the same three deletions recursed with no memo table and no identity), thirteen more properties |

Idiomatic probing notes. The star was probed
idiomatic first: `nums.iter().sum()` and
`nums.iter().min()` type-check as written, with
`min()` returning `Option[ref i64]`, so the
survivor is `*nums.iter().min().unwrap()` (using
it bare is `error[E0200]: expected 'i64', found
'Option[ref i64]' -- 'Option' wraps the 'ref i64';
unwrap it first`). Adjacent pairs come from
`windows(2)`, but `nums.windows(2).map(...)` does
not type-check -- exact diagnostic:
`error[E0236]: no method 'map' on type 'Vec':
iterator adaptors/terminals require an explicit
'.into_iter()' -- write
'nums.windows(2).into_iter().map(...)'` -- and
with `.into_iter()` inserted the chain works as
written, windows indexing `w[0]` / `w[1]` included.
Also probed working: `ref Vec[i64]` parameters
passed plain (`best_brute(nums, ...)`), nested
memo tables built with `Vec.filled(n, 0)` /
`Vec.filled(n, false)` and indexed `memo[l][r]`,
`nums.clone()` in the differential, and
`shown.iter().map(|x| f"{x}").collect()` joined
for the harness line. No feature gap found;
nothing here needs a ledger row.

All three arms print the same 3 lines: the two
examples above plus a singleton, a negative
singleton, a pair, a negative pair, ascending and
descending triples, an all-negative triple, a
deeply negative middle element the optimum leaves
behind (`[10,-100,10]`), odd and even arrays
whose minimum block is interior, all-zero arrays
of both parities, an all-negative even array
(negative answer), the constraint extremes
`[10000,10000,10000]` and four `-10000`s,
alternating signs, a minimum pair at the end, a
minimum element flanked by large values, six
equal elements, and alternating negatives
(flattened: `6 7 0 0 0 0 5 5 -3 20 15 19 0 0 -6
20000 -20000 5 11 205 24 6`); a big case,
`n = 500` (even, so an adjacent pair survives),
values in `-10000..=10000` from the LCG (seed
1234567, each `0..32767` draw scaled by
`* 20001 / 32768 - 10000` -- a bare `% 20001`
would double-weight the low residues and skew
every value negative), which answers `big case:
checksum 999996089` (the answer is `-3918`);
`n = 500` is as large as the brute arm's O(n²)
interval table comfortably allows in the harness,
while the linear arms run the constraint maximum
in the bench; and 1000 random cases from the LCG
(seed 3496: `n` in `1..=12` drawn first, then
values in `-10..=10`, so both parities,
singletons, pairs, all-negative arrays and
negative answers are all common) (`1000 random
cases: checksum 224614241`). The checksums fold
in each answer as `check = (check * 131 + got) %
1000000007`, with the residue folded back into
range (`((x % 1000000007) + 1000000007) %
1000000007`) because answers can be negative and
`%` keeps the dividend's sign. `pair_deletions.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: the three legal deletions
tried recursively on the interval `nums[l..=r]`
with no memo table and no total-minus-survivor
identity -- the statement transcribed. 1000 random
cases from the LCG (seed 3496: `n` in `1..=9`
drawn first, then values in `-5..=5`; `n` stays
small because the oracle is unmemoized).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | reversing the array keeps the answer |
| P3 | shifting every element by `+7` raises the answer by `7 * (n - keep)` |
| P4 | doubling every element doubles the answer |
| P5 | negating every element gives `-total + max_left` (largest surviving block) |
| P6 | the answer plus the smallest surviving block equals the total |
| P7 | an all-equal array scores the value once per deleted element |
| P8 | sorted ascending, the answer is the total minus the front block (minimum element, or two smallest) |
| P9 | each legal first deletion plus optimal play on the rest scores at most the optimum (no move, no score at `n <= 2`) |
| P10 | bumping one element by `+3` raises the answer by between `0` and `3` |
| P11 | one or two elements score `0` whatever the values |
| P12 | appending two zeros: total and parity kept, smallest surviving block can only shrink to include a zero |
| P13 | appending a huge pair `[100,100]` raises the answer by exactly `200` |
| P14 | the arms agree |

All 20,000 checks pass: `1000 cases: checksum
839759187, 20000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 50 random instances
of `n = 100000` (the constraint maximum, even, so
an adjacent pair survives), values in
`-10000..=10000` from the LCG (seed 3496, draws
scaled `* 20001 / 32768 - 10000` as in the big
case). The total is a random walk of standard
deviation ~1.8M against a minimum adjacent pair
near `-19000`, so answers are large and
sign-varying and the sink actually discriminates.
Every implementation prints `50 random cases:
checksum 578664012`; that sink was verified
identical across the Kara, Rust (including
overflow-checks), C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against
the mirrors before timing. Generation is inside
the timed region for every implementation; per
case it draws 100,000 values and then sums,
materializes 99,999 pair sums and reduces them,
so generation and the pair-sum pass are comparable
shares. The Go mirror is written but untested --
no Go toolchain run for this kata.

BENCHTAB

Measured by hand under the build lock (load about 2.4 falling, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 38 ms, Rust 34 ms (34 ms overflow-checks), C 29 ms, Python 4.00 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
