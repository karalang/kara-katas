# 3589. Count Prime-Gap Balanced Subarrays

You are given an integer array `nums` and an
integer `k`. A subarray is prime-gap balanced
if it contains at least two prime numbers and
the difference between the maximum and
minimum prime in it is at most `k`. Return
the number of prime-gap balanced subarrays.

```
nums = [1,2,3], k = 1 -> 2
nums = [2,3,5,7], k = 3 -> 4
```

In the first example the balanced subarrays
are `[2,3]` and `[1,2,3]`: the primes `2` and
`3` differ by `1`, and the leading `1` may be
included or not. In the second, the pairs
`[2,3]`, `[3,5]`, `[5,7]` and the triple
`[2,3,5]` (span `3`) count, while `[3,5,7]`
spans `4` and the whole array spans `5`.

**Constraints:** `1 <= n <= 5 * 10^4`,
`1 <= nums[i] <= 5 * 10^4`, and `0 <= k <=
5 * 10^4`. Each arm is `fn
count_prime_gap_balanced(nums: ref Vec[i64],
k: i64) -> i64` (the solution arm as
`Solution.count_prime_gap_balanced`; the
brute arm as
`count_prime_gap_balanced_brute`). The answer
counts subarrays, so it is at most
`n(n+1)/2`, about `1.25 * 10^9` at the
ceiling, and fits `i64` easily. Inputs below
the constraint floor (empty, or fewer than
two primes) answer `0` in every arm.

## Approaches

Only the primes matter, but the non-primes
around them multiply the count: a subarray
is determined by its first prime `l` and its
last prime `r`, the start may sit anywhere
after the previous prime up to `l`'s
position, and the end anywhere from `r`'s
position up to the next prime. For a fixed
last prime the balanced first primes form a
suffix window of the prime subsequence, since
extending the window leftwards can only widen
the prime span; the star arm slides that
window with two monotonic deques holding its
extreme prime values and reads the sum of
left-gap choices off a prefix sum. The
Solution arm instead slides a window over the
original indices with the primes inside kept
in an ordered multiset, counting valid starts
directly for each right end; the brute arm
enumerates subarrays literally, so the
differential can check all three against an
independent first/last-prime-pair oracle.

| file | mechanism |
|---|---|
| `count_prime_gap_balanced.kara` ★ | sieve to the largest value, extract prime positions and values, slide a window over the prime subsequence with two monotonic deques (Vec plus head index) for its minimum and maximum prime, and for each last prime `r` add `right_gap(r)` times the sum of left gaps over the balanced first primes from a prefix sum; `O(n + maxv log log maxv)` time |
| `count_prime_gap_balanced_solution.kara` | the Solution template's arm: a sliding window over the original indices whose primes live in an ordered multiset (a `SortedSet` of distinct values plus a `Map` of multiplicities), primality by trial division with no sieve; `left` is the smallest balanced start, and each right end adds `second_last_prime_pos - left + 1` valid starts; `O(n log n + n sqrt(maxv))` time |
| `count_prime_gap_balanced_brute.kara` | the statement literally: every subarray is enumerated and rescanned from scratch, counting its primes and tracking their minimum and maximum, with primality itself literal (exactly two divisors in `1..x`); no sieve, no window, no gaps; `O(n^3)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (fix each pair of prime positions as first and last prime, rescan between them for the extreme primes, and multiply the start choices after the previous prime by the end choices before the next prime, both found by fresh scans; no sieve, deques, window or subarray enumeration), eighteen properties in all, and an exhaustive sweep of every length-5 array over `1..5` plus the structured harness cases |

Idiomatic probing notes. Everything was
written idiomatically first and worked as
written, with no silent workarounds: the
Solution arm's multiset update, `let c =
counts.entry(v).or_insert(0); *c += 1; if *c
== 1 { vals.insert(v); }`, mutates the stored
count through the entry handle, and
`vals.min()` / `vals.max()` return options
read with `.unwrap()` while `vals.remove(v)`
returns the removed value. A deque is a plain
`Vec[i64]` with a head index: `pop()` drops
the back and the head only advances, which is
all the star arm needs. Harness cases are a
`Vec[(Vec[i64], i64)]` of `(nums, k)` pairs,
and the random-case generator returns the
same tuple type, destructured as `let (nums,
k) = random_case(mut seed);`.

All three arms print the same 3 lines. The
first line is the answers of the two examples
above (`2`, `4`) plus extras, in order: an
equal prime pair at `k = 0`; an unequal pair
at `k = 0` (`0`); no primes at all (`0`); a
single prime (`0`); the empty array (`0`,
below the constraint floor); composites
only, `9` included (`0`); two primes with a
composite between them; the same pair padded
with non-primes on both sides, two choices of
start times two of end; a large prime between
two small ones poisoning every subarray at
`k = 1` (`0`) and none of them at `k = 9`;
four primes whose triples just fit `k = 4`
but whose whole span does not; three equal
primes at `k = 0`, every subarray of length
at least `2`; the ceiling prime `49999`
against `2` at exactly `k = 49997` and one
less (`0`); the first six primes at `k = 2`;
descending primes spanning exactly `k = 5`,
every subarray with two primes; a composite
among three primes at `k = 3`; non-prime
padding around a close pair; equal primes
separated by a larger equal pair, only the
inner pair counting at `k = 0` and everything
counting at `k = 5`; and four primes whose
triples span exactly `k = 6`: `2 4 1 0 0 0 0
0 1 4 0 3 4 3 1 0 4 6 4 4 1 6 5`; a big case
folding the answer for every array of length
`5` over the values `1..5` (3125 arrays,
decoded base `5`, with `k = code % 7`) (`big
case: checksum 443911832`); and 1000 random
cases from the LCG (seed `3589`: `n` uniform
in `1..12`, values uniform in `1..30`, then
`k` uniform in `0..15`) (`1000 random cases:
checksum 23108016`). Every checksum folds
each answer as `check = (check * 131 + got)
% 1000000007`. `count_prime_gap_balanced.py`
mirrors the ★ arm and its output is byte-
identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it fixes
each pair of prime positions `(a, b)`, `a <
b`, as the first and last prime of a subarray,
rescans `[a, b]` from scratch for the
smallest and largest prime inside, and when
they differ by at most `k` adds the choices
of start after the previous prime times the
choices of end before the next prime, both
found by fresh scans. No sieve, no deques, no
sliding window, no ordered multiset, and no
subarray enumeration; its primality test
divides by every `d` in `2..x`. Cases are
1000 random cases from the LCG (seed `3589`,
the same generation as the harness), plus an
exhaustive sweep of every length-5 array over
`1..5` with `k = code % 7`, the structured
harness cases, and degenerate and ceiling
cases, each checked on all three arms where
applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `2` and `4`, on the star arm |
| P6 | bounds: the answer lies between `0` and `n(n+1)/2` |
| P7 | reversing the array preserves the answer |
| P8 | a larger `k` never counts fewer subarrays (`k + 5` against `k`) |
| P9 | at `k = 50000` every subarray with at least two primes counts, grouped by last prime |
| P10 | appending a non-prime never removes a counted subarray |
| P11 | replacing every prime by the composite `4` leaves nothing to count |
| P12 | splitting the array, the counted subarrays inside each half are disjoint counted subarrays of the whole |
| P13 | no arm mutates the caller's `nums` |
| P14 | each generated case is in the valid domain: `n` in `1..12`, values in `1..30`, `k` in `0..15` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every length-5 array over `1..5` with `k = code % 7`, plus the structured cases, all arms against the oracle |
| P17 | degenerate inputs -- empty, single prime, no primes, one prime among composites -- all answer `0` |
| P18 | at the ceiling, `49999` against `2` counts at exactly `k = 49997` and not one less, and an equal ceiling pair counts at `k = 0` |

All 22,454 checks pass: `1000 cases: checksum
23108016, 22454 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases of `n =
50000` (the constraint ceiling) with `k =
2000`, generated in the loop from the LCG
(seed `3589`, continuing across cases): each
value combines two draws as `(hi * 32768 +
lo) % 50000 + 1`, so about a tenth of the
values are prime and the `k = 2000` window
over their values keeps advancing.
Generation is inside the timed region for
every implementation, and so is the sieve
inside `count_prime_gap_balanced`, which runs
once per case. The sink folds every answer as
`check = (check * 131 + got) % 1000000007`.
Every implementation prints `20 cases:
checksum 537123009`; that sink was verified
on the Kara bench source (via `karac
__mir-run` and the `karac build --release`
binary), the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`clang
-O3`) and the Python mirror. The Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.7-2.8, sibling work on the same VM,
so medians are soft and the native runs were
bimodal), one warmup then medians of 5
whole-process runs (Python 3): Kara 22 ms,
Rust 24 ms (18 ms overflow-checks), C 17 ms,
Python 1281 ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go
toolchain.
