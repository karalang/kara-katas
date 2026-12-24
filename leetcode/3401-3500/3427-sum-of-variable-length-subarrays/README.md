# 3427. Sum of Variable Length Subarrays

Given an array `nums`, for each index `i` take the
subarray `nums[max(0, i - nums[i])..=i]` -- it ends
at `i` and reaches `nums[i]` places back, clamped
at the left edge -- and return the sum of all
these subarrays' sums.

```
nums = [2,3,1]   ->  11
nums = [3,1,1,2] ->  13
```

In the first example the subarrays are `[2]`,
`[2,3]` and `[3,1]`, summing to 2, 5 and 4. In
the second they are `[3]`, `[3,1]`, `[1,1]` and
`[1,1,2]`, summing to 3, 4, 2 and 4. Note the
value at `i` does double duty: it is both an
element of the subarray and the length control
that decides how far back the subarray reaches.

**Constraints:** `n <= 100`;
`1 <= nums[i] <= 1000`. Each arm is
`fn subarray_sum(nums: Vec[i64]) -> i64` (the
solution arm as `Solution.subarray_sum`; the brute
arm as `subarray_sum_brute`). The arms also handle
arrays beyond the constraints, under one defined
extension: `nums[i] = 0` gives the one-element
subarray `[0]`, and a negative `nums[i]` would
start its subarray at `i - nums[i] > i`, past its
own end, so that subarray is empty and contributes
0 -- though a negative element can still be
covered by other subarrays and then contributes
its negative value that many times (in
`[2,-1,2]` the subarrays are `[2]`, empty and
`[2,-1,2]`, total 5). The empty array answers 0,
and larger values are fine in i64 -- the
differential checks `[1000000,1000000] -> 3000000`.
Under the constraints each subarray sums to at
most `100 * 1000`, so the answer is at most
10,000,000.

The three arms are three ways of accounting for
the same repeated elements: read each subarray
off a prefix-sum array in one subtraction, count
how many subarrays cover each position and weight
the values by the counts, or just walk every
subarray and add its elements again each time.

## Approaches

| file | mechanism |
|---|---|
| `sum_of_variable_length_subarrays.kara` ★ | prefix sums built with `scan`: `prefix[k]` is the sum of `nums[0..k]`, so the subarray ending at `i` sums to `prefix[i + 1] - prefix[max(0, i - nums[i])]`, mapped over all `i` and summed, with negative `nums[i]` mapped to 0 (empty subarray). O(n) time, O(n) space |
| `sum_of_variable_length_subarrays_solution.kara` | the Solution template's arm: a difference array of coverage counts. Each subarray `nums[start..=i]` range-adds 1 over `[start, i]` (`diff[start] += 1`, `diff[i + 1] -= 1`; negative `nums[i]` adds no range), then one sweep carries the running coverage and accumulates `cover * nums[j]`. O(n) time, O(n) space |
| `sum_of_variable_length_subarrays_brute.kara` | the definition literally: for each `i` with `nums[i] >= 0`, walk `j` from `max(0, i - nums[i])` to `i` and add `nums[j]`, so an element covered by k subarrays is added k separate times. O(n * L) time for average subarray length L (up to O(n^2)), O(1) extra space |
| `differential.kara` | the three arms against a literal all-pairs oracle (every ordered pair `(i, j)` examined, `nums[j]` added exactly when `j` lies in the subarray ending at `i`), twelve more properties, and fixed empty / zero / negative / large-value cases |

Idiomatic probing notes. The prefix sums have no
`accumulate` spelling: `nums.iter().accumulate(0,
|sum, x| sum + x)` is `error[E0236]`, no method
`accumulate` on type `VecIter` (probed) -- the
Python mirror uses `itertools.accumulate` for
exactly the step the star arm spells with `scan`.
Kara's `scan` is also not Rust's: the in-place
form `.scan(0, |acc, x| { *acc += *x; Some(*acc) })`
is `error[E0200]`, with the compiler explaining
that the closure takes the state by value and
returns `Some((next_state, item))` and suggesting
`|acc, x| { let acc = acc + *x; Some((acc, acc)) }`
(probed). That tuple form works both ways of
seeding the leading zero: extending a `[0]` vec
(the star arm) and `once(0).chain(...).collect()`
(probed). Summing the terms as
`(0..n).map(|i| ...).sum()` checks and runs, as
does the `nums.iter().enumerate().fold(0, ...)`
spelling of the same accumulation (probed; the
star arm keeps the range map, since the prefix
array is indexed by position anyway). The solution
arm's `Vec.filled(n + 1, 0)` difference array with
indexed `diff[start] += 1` / `diff[i + 1] -= 1`
updates checks as written. `karac fmt --check`
would collapse the harness's shown-case list onto
one line and expand the star arm's one-line
`if`/`else` map closure, exactly as it would for
the neighbouring katas; they stay in the pattern's
shape.

All three arms print the same 3 lines: the examples
above plus `[]`, `[1]`, `[5]`, `[0]`, `[-3]`,
`[1,1,1,1]`, `[3,2,1]`, `[1,2,3]`, `[2,-1,2]`,
`[0,0,0]`, `[4,1,1,1]` and `[10,1]`
(`11 13 0 1 5 0 0 7 11 10 5 0 13 21`); a big case
beyond the length constraint, 10000 values
`((i * i) % 1000) + 1` ranging over 1..1000 so the
subarray lengths vary with the quadratic steps and
their modulo wraps (`big case: 2070971817`); and
2000 random cases from the LCG (`n` in 1..100,
values in 1..1000, the constraint box exactly)
(`2000 random cases: checksum 122762166`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`; answers
are positive in the constraint box, so no range
fix-up is needed.
`sum_of_variable_length_subarrays.py` mirrors the
★ arm (prefix sums from `itertools.accumulate`,
each subarray a prefix difference) and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal all-pairs oracle: every ordered pair
`(i, j)` is examined and `nums[j]` is added exactly
when `j <= i` and `j >= i - nums[i]` (the loop
itself supplies `j >= 0`, the `max(0, ..)` clamp).
When `nums[i]` is negative the two conditions
cannot both hold, so the empty-subarray extension
falls out of the oracle with no special case. No
arm searches the pair space this way: the star
reads prefix differences, the solution counts
coverage, and the brute walks each subarray from
its start. 1500 random cases from the LCG (`n` in
0..12, values in -2..10, so the empty array, zeros,
negatives and left-edge clamping all occur), plus
fixed empty, `[0]`, `[-3]`, `[2,-1,2] -> 5` and
`[1000000,1000000] -> 3000000` cases on all three
arms and the oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the all-pairs oracle |
| P2 | bounds on absolute values: at least the sum (own-subarray coverage), at most `sum_j (n - j) * pos[j]` |
| P3 | appending a zero changes nothing (its subarray is `[0]`) |
| P4 | appending a negative changes nothing (its subarray is empty) |
| P5 | prepending a zero changes nothing (subarrays shift; the clamp may pick up the zero) |
| P6 | appending 1000 grows the answer by exactly `total + 1000` (whole-array subarray) |
| P7 | appending a 1 grows the answer by the last element plus 1 |
| P8 | all ones answer `2n - 1` (lengths 1, 2, 2, ...) |
| P9 | a constant array of 3s answers `sum_i 3 * (min(i, 3) + 1)` |
| P10 | scaling in the full-prefix regime: tripling `b[i] = pos[i] + n` triples the answer (in general scaling changes the lengths too, so it does not hold) |
| P11 | an all-negative array answers 0 (nothing is ever covered) |
| P12 | a single element answers `max(x, 0)` |
| P13 | the arms agree |

All 24,020 checks pass: `1500 cases: checksum
159947356, 24020 checks over 3 arms: 0 failures`.
The checksum folds each answer in with a +100000
offset, since answers can be negative on these
signed cases.

## Benchmarks

The bench runs the ★ arm on 200 arrays from the
LCG, each 50000 values in 1..1000 -- far beyond
the constraint box (`n <= 100`), where a single
scan would be unmeasurable -- folding each answer
into the checksum. Every implementation prints
`200 queries: checksum 898391175`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 3.0-3.6 with sibling katas running, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 67 ms, Rust 63 ms, C 51 ms, Python 9.12 s. The Go mirror is written but untested -- no Go toolchain on this machine.
