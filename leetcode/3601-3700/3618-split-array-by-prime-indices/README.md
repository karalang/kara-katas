# 3618. Split Array by Prime Indices

You are given an integer array `nums`.
Split `nums` into two arrays `A` and
`B` using the following rule: elements
at prime indices in `nums` must go
into array `A`, and all other elements
must go into array `B`. Return the
absolute difference between the sums
of the two arrays, `|sum(A) -
sum(B)|`. Note: an empty array has a
sum of 0. Indices are 0-based, so
indices 0 and 1 are not prime and
index 2 is the first prime index.
(3617 is a SQL problem and is skipped
in this corpus.)

```
[2, 3, 4] = 1
[-1, 5, 7, 0] = 3
```

In the first example the only prime
index is 2, so `A = [4]` and `B = [2,
3]`, and the answer is `|4 - 5| = 1`.
In the second, indices 2 and 3 are
prime, so `A = [7, 0]` and `B = [-1,
5]`, and the answer is `|7 - 4| = 3`.

**Constraints:** `1 <= nums.length <=
10^5`, `-10^9 <= nums[i] <= 10^9`.
Each arm is `fn split_array(nums:
Vec[i64]) -> i64` (the solution arm as
`Solution.split_array`; the brute arm
as `split_array_brute`). The answer
can reach about `10^14`, so it needs
`i64` even though the elements would
fit in `i32`.

## Approaches

Primality here is a property of the
index, not the value, and the indices
are exactly `0..n-1`, so the star arm
settles every index with one sieve of
Eratosthenes over that range: mark
every index prime, unmark 0 and 1,
then for each prime `p` with `p * p <
n` unmark its multiples from `p * p`
upward, smaller multiples having
already fallen to a smaller factor.
Neither array is built: a single
signed accumulator adds `nums[i]` at
prime indices and subtracts it
elsewhere, ending at `sum(A) -
sum(B)`, and its absolute value is the
answer. The accumulator stays within
`+-10^14` under the constraints, far
inside `i64`. The Solution arm instead
tests each index on its own by trial
division -- `i < 2` is not prime, and
a composite `i` has a factor at most
`sqrt(i)`, so trying every `d` with `d
* d <= i` decides it -- accumulating
`sum_a` and `sum_b` separately; that
repeats work the sieve shares, `O(n
sqrt(n))` against the sieve's `O(n log
log n)`, but needs no table. The brute
arm assumes none of this: an index is
prime exactly when it has precisely
two divisors, counted by trying every
`d` in `1..=i`, elements are pushed
into materialized arrays `a` and `b`
exactly as the statement says, and the
answer is read off with
`iter().sum()`. Counting every divisor
of every index is `O(n^2)`, so the
brute arm runs only the harness's
small cases and the differential's
medium ones. The differential checks
all three against an independent
oracle that decides primality by
Wilson's theorem -- for `i >= 2`, `i`
is prime exactly when `(i - 1)! mod i
== i - 1` -- sharing no mechanism with
the sieve, the trial division or the
divisor count, including an exhaustive
sweep of every array of length at most
6 over `{{-1, 0, 2}}` and
length-`10^5` cases against hand-
computed prime counts.

| file | mechanism |
|---|---|
| `split_array.kara` ★ | sieve of Eratosthenes over the index range `0..n-1` (`Vec.filled(n, true)`, unmark 0 and 1, unmark multiples of each prime `p` from `p * p`), then one signed accumulator, `+nums[i]` at prime indices and `-nums[i]` elsewhere, answering its absolute value; `O(n log log n)` time, `O(n)` space, neither array built |
| `split_array_solution.kara` | the Solution template's arm: per-index trial division (every `d` with `d * d <= i`), separate `sum_a`/`sum_b` accumulators, answer `|sum_a - sum_b|`; `O(n sqrt(n))` time, `O(1)` extra space |
| `split_array_brute.kara` | the statement literally: an index is prime iff it has exactly two divisors (counted over `1..=i`), elements pushed into materialized `a`/`b`, answer from `a.iter().sum()` and `b.iter().sum()`; `O(n^2)`, small cases only |
| `differential.kara` | the three arms against an independent Wilson's-theorem oracle (`(i - 1)! mod i == i - 1`, sums over `nums.iter().enumerate()` -- no sieve, no trial division, no divisor counting), twenty-two properties in all, plus the structured harness cases, the 200 constructed big cases, an exhaustive sweep of all arrays of length at most 6 over `{-1, 0, 2}`, all-ones arrays of every length up to 50, and length-`10^5` cases at `pi(99999) = 9592` |

Idiomatic probing notes.
`Vec.filled(n, true)` for the sieve
table, `diff.abs()`, `a.iter().sum()`,
inclusive ranges `1..=i`,
`nums.iter().enumerate()`,
`iter().map(|x| -*x).collect()` for
negation and scaling, `Vec[Vec[i64]]`
harness cases cloned out by index, and
f-string answers joined with
`shown.join(" ")` were all probed with
`karac check` and runs and work as
written. One diagnostic was met and is
deliberate, not a gap: passing
`nums.clone()` to an arm whose bare
`Vec[i64]` parameter only borrows it
draws `warning[redundant_clone]` (a
bare parameter borrows), so the
differential passes `nums` itself and
clones only out of the case list by
index. No other gaps (classification:
none).

All three arms print the same 3 lines.
The first line is the answers of the
two examples above (`1`, `3`) plus
extras, in order: the empty array, a
single positive and a single negative
element, two elements (neither index
prime), three elements with the first
prime index, all zeros, `[10, 20, 30,
40, 50, 60]` (prime indices 2, 3, 5),
ten, eleven and twelve ones (4, 4 and
5 prime indices, the twelfth element
at prime index 11), all negatives,
three copies of `10^9`, a case
answering `3000000000` (past `i32`), a
mixed small array, a lone value at a
prime index against a lone value at
index 0, six copies of `-1` (three
prime and three non-prime indices),
alternating signs, `1..12`, lone
negative values at prime indices 2 and
5, and alternating copies of `+-10^9`:
`1 3 0 5 5 12 1 0 50 2 3 2 40
1000000000 3000000000 9 100 100 0 21
12 18 1000000000`; a big case folding
the answers of 200 arrays of 150..250
elements built by construction from
the LCG (seed `3618`, each value two
draws folded into `[-10^9, 10^9]`)
(`big case: checksum 32257318`); and
1000 random cases from the LCG (seed
`3618`: arrays of 0..30 elements with
values in `[-20, 20]`) (`1000 random
cases: checksum 872068189`). Every
checksum folds an answer as `check =
(check * 131 + ans % 1000000007) %
1000000007`. `split_array.py` mirrors
the ★ arm and its output is byte-
identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no mechanism
with any arm: primality of an index
`i` is decided by Wilson's theorem,
`(i - 1)! mod i == i - 1` for `i >=
2`, with no sieve, no trial division
and no divisor counting, and the sums
accumulate over
`nums.iter().enumerate()`. Wilson's
factorial is `O(i)` modular
multiplications per index, so the
oracle runs only on the small and
medium cases; the length-`10^5` cases
check the star and Solution arms
against hand-computed prime counts.
Cases are 1000 random cases from the
LCG (seed `3618`, the same generation
as the harness), the 200 constructed
big cases, the structured harness
cases, an exhaustive sweep of every
array of length at most 6 over `{{-1,
0, 2}}`, all-ones arrays of every
length up to 50, and the length-`10^5`
structured cases.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `1` and `3`, on the star arm |
| P6 | the answer is nonnegative |
| P7 | the answer is at most the sum of absolute values |
| P8 | parity: the answer and the total sum differ by an even number |
| P9 | negating every element changes nothing |
| P10 | scaling every element by 3 scales the answer by 3 |
| P11 | appending a zero element changes nothing |
| P12 | empty, singleton and pair formulas (indices 0 and 1 never prime) |
| P13 | all-ones arrays of length up to 50 answer `|2 * pi(n - 1) - n|` |
| P14 | each generated case is in the valid domain: length at most 30, values in `[-20, 20]` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | the 200 constructed big cases, all arms against the oracle, folding to the harness big checksum |
| P18 | exhaustive: every array of length at most 6 over `{-1, 0, 2}`, all three arms against the oracle |
| P19 | the star arm is deterministic |
| P20 | length `10^5`: all-ones answers 80816 (`pi(99999) = 9592`) on star and Solution, all-`10^9` and all-`-10^9` answer `80816000000000` on the star arm, and spikes at prime index 99991 and composite index 99999 answer 2 |
| P21 | length 1000 all-ones answers 664 (`pi(999) = 168`) on all three arms |
| P22 | zero and nonzero answers both actually occur among the random cases |

All 13,832 checks pass: `1000 cases:
checksum 872068189, 13832 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 50
queries, each an array of 100000
elements generated in the loop from
the LCG seeded `3618` (`state = (state
* 1103515245 + 12345) % 2147483648`,
draw `state / 65536`), continuing
across queries. Each element is two
draws folded as `((r1 * 32768 + r2) %
2000000001) - 1000000000`, uniform
over `[-10^9, 10^9]`. Generation is
inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + ans
% 1000000007) % 1000000007`. Every
implementation prints `50 cases:
checksum 598974080`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror,
each run once with no timing. The Kara
bench binary is built and measured by
the coordinator; the Go mirror is
untested.

BENCHTAB

Measured by hand under the build lock (load about 0.9-1.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 31 ms, Rust 27 ms (36 ms overflow-checks), C 21 ms, Python 3728 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
