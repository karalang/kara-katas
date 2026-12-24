# 3452. Sum of Good Numbers

Given an array of integers `nums` and an integer `k`, an
element `nums[i]` is considered **good** if it is strictly
greater than the elements at indices `i - k` and `i + k` (if
those indices exist). If neither of these indices exists,
`nums[i]` is still considered good. Return the sum of all the
good elements in the array.

```
nums = [1,3,2,1,5,4], k = 2   ->  12
nums = [2,1], k = 1            ->  2
```

**Constraints:** `2 <= nums.length <= 100`;
`1 <= nums[i] <= 1000`; `1 <= k <= floor(nums.length / 2)`.
The last constraint means every element has at least one
distance-`k` neighbour, so the statement's neither-neighbour
clause is unreachable on legal inputs; the arms still honour
it for `k >= n` (every element good), which the harness and
the differential both exercise. Values are `i64` for
uniformity with the rest of the corpus: each arm is
`fn sum_of_good_numbers(nums: Vec[i64], k: i64) -> i64` (the
solution arm as `Solution.sum_of_good_numbers`; the brute arm
as `sum_of_good_numbers_brute`).

## Approaches

| file | mechanism |
|---|---|
| `sum_of_good_numbers.kara` ★ | mark the losers of each distance-`k` pair: the shifted slices `nums[0..n-k]` and `nums[k..n]` line up every pair `(nums[i], nums[i+k])` exactly once, so one `zip` pass over them (with `enumerate` for the marking indices) settles both directions of every comparison -- a tie marks both -- and a second `zip` pass sums the unmarked |
| `sum_of_good_numbers_solution.kara` | the Solution template's arm: a direct index scan, each element checked against the neighbour `k` places before and after it with the bounds guards spelled out per index, discarded on the first neighbour it does not strictly beat |
| `sum_of_good_numbers_brute.kara` | every element against every other: for each `i` the whole array is rescanned and any `j` exactly `k` places away (a subtraction test in both directions) whose value is not strictly smaller disqualifies `nums[i]`; O(n^2) where the other arms do O(n) |
| `differential.kara` | the three arms against a residue-chain oracle, eight more properties |

Idiomatic probing notes. The star arm's shifted-slice zip is
the surface here: `nums[0..n-k].iter().zip(nums[k..n].iter())`
yields the pairs in order, `.enumerate()` on the zip gives
the left index (the right is `i + k`), and the destructured
`(i, (a, b))` pattern binds all three in the `for` head as
written. The marking array is `(0..n).map(|_| false).collect()`
typed `Vec[bool]`, mutated by index inside the loop while the
slices it shadows are being iterated, and the summing pass
zips `nums.iter()` with `bad.iter()` and tests `not is_bad`.
`nums.iter().sum()` covers the `k >= n` early return. The
oracle's chain walk (`while i < n { chain.push(nums[i]); i += k; }`)
and the property helpers (`iter().rev().collect()`,
`map` for scale/shift) also work as written. No feature gap
found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples above
plus `[2, 1, 2]` at `k = 1`, `[5, 5, 5, 5]` at `k = 2`,
`[1, 2, 3, 4]` and `[4, 3, 2, 1]` at `k = 1`,
`[10, 1, 10, 1]` at `k = 2`, `[3, 1, 4, 1, 5]` at `k = 2`,
and `[7, 8]` at `k = 5` (the neither-neighbour case)
(`12 2 4 0 4 4 0 5 15`); a big case, 10000 values
`(i % 1000) + 1` for `i` in 1..10000 at `k = 7`
(`big case: sum 69790`); and 2000 random cases from the LCG
(2..101 values in 1..1000, `k` in `1..floor(n / 2)`)
(`2000 random cases: checksum 652615961`). The checksum folds
each answer in as `check = (check * 131 + got) % 1000000007`.
`sum_of_good_numbers.py` mirrors the ★ arm, shifted slices
and all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
residue-chain oracle: the array splits into its `k` chains
(indices `r, r+k, r+2k, ...`), inside which the distance-`k`
neighbours are simply the adjacent elements, and the answer
is the sum of each chain's strict local maxima -- a
decomposition no arm computes. 1500 random cases from the
same LCG generation as the harness.

| | property |
|---|---|
| P1 | the three arms equal the chain oracle |
| P2 | the answer is a sub-sum: `0 <= ans <= total` |
| P3 | reversing the array preserves the answer |
| P4 | scaling the values by 3 scales the answer |
| P5 | shifting every value by 10 grows the answer by `10 * (number of good elements)` |
| P6 | with `k >= n` every element is good: the answer is the total |
| P7 | a constant array answers 0 |
| P8 | on `1..n` exactly the last `k` elements are good; on `n..1`, the first `k` |
| P9 | the arms agree |

All 22,500 checks pass: `1500 cases: checksum 462163991,
22500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random arrays from the LCG
(8000..12000 values in 0..999, `k` in `1..floor(n / 2)`),
folding each case's answer into the checksum. Every
implementation prints `2000 random cases: checksum 357422833`;
that sink was verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed region for
every implementation, and at ~20 million LCG steps per run it
dominates: the marking pass itself is one sequential sweep
over each array, so the compiled implementations cluster
together and the numbers mostly price the generator.

BENCHTAB

Measured by hand under the build lock (load average about
3.2 at the start, sibling katas benching on the same VM, so
the medians are soft), one warmup run then medians of 5 runs:
Kara 321 ms, Rust 367 ms (465 ms with overflow checks on), C
313 ms, and Python 10.7 s (median of 3 -- its shifted slices
copy both views of every array before zipping them). The Go
mirror is written but untested -- no Go toolchain on this
machine.
