# 2436. Minimum Split Into Subarrays With GCD Greater Than One

You are given an array `nums` consisting of **positive**
integers. Split it into one or more disjoint **subarrays**
(contiguous parts, every element in exactly one) such that
the **GCD** of each subarray is strictly greater than `1`.
Return the minimum number of subarrays. Constraints:
`1 <= nums.length <= 2000`, `2 <= nums[i] <= 10^9`.

```
nums = [12,6,3,14,8]  ->  2
nums = [4,12,6,14]    ->  1
```

In the first, `[12,6,3]` has GCD 3 and `[14,8]` has GCD 2,
while the whole array has GCD 1, so one subarray cannot
work and two can. In the second the whole array already has
GCD 2. Note there is no impossible case under the stated
constraints: every value is at least 2, so each singleton
subarray has GCD equal to itself, above 1, and splitting
into singletons always works. The `-1` answer some variants
of this problem ask for can only arise if a `1` is allowed
(no subarray containing it has GCD above 1); the arms here
return `-1` for that out-of-constraints extension, and `0`
for the empty array, so they agree there too and the
harnesses can exercise it.

Cutting as late as possible is optimal. Extending a segment
can only divide its GCD down, never raise it, and any part
of a valid segment is itself valid, since its GCD is a
multiple of the whole segment's. So take the longest valid
first segment: in any optimal split the first segment ends
no later, replacing it with the longest one leaves a
remainder that is a suffix of the optimal remainder, and
truncating the optimal remainder's first segment to match
keeps it valid -- the count does not rise. The same argument
applies to what is left, so the greedy scan that keeps the
current segment's GCD and cuts exactly when the next element
would drop it to 1 uses the fewest segments.

Each arm is `fn minimum_splits(nums: Vec[i64]) -> i64` (the
solution arm as `Solution.minimum_splits`; the brute arm as
`minimum_splits_brute`).

## Approaches

| file | mechanism |
|---|---|
| `minimum_splits.kara` ★ | greedy scan: keep the current segment's GCD, cut before an element that would drop it to 1 and start a fresh segment there. O(n log V) |
| `minimum_splits_solution.kara` | the Solution template's arm: DP over prefixes, `dp[i]` the fewest segments covering the first `i` elements, the last segment grown leftwards from each right end and the walk stopped once its GCD reaches 1. O(n^2 log V) at worst |
| `minimum_splits_brute.kara` | the definition literally: try every end for the next segment, valid exactly when a prime factor of its smallest element divides every element in it, recurse on the remainder. Exponential, harness keeps n <= 9 |
| `differential.kara` | the three arms against a cut-mask oracle (every subset of cut positions, segment validity tabulated by candidate divisors), seven more properties |

Probing notes: the known gap is GCD itself -- Kāra has no
standard-library `gcd`, so each arm hand-rolls Euclid's
algorithm (a loop in the ★ arm, recursion in the solution
arm, where it sits at top level above the `impl` since Kāra
has no nested items). Everything else idiomatic works as
written: `Vec.filled(n + 1, n + 1)` for the DP table, a flat
`Vec[bool]` for the oracle's segment-validity table,
`nums.clone()` then `push` for the append property, a
`Vec[i64]` literal passed straight where one is expected,
and recursion passing the same `Vec[i64]` down in the brute
arm. One trap is in the brute arm's own design rather than
the language: checking a segment by trying every candidate
divisor up to its smallest element scans towards `10^9` on a
large prime singleton (the shown `[999999937,2]` case), so
the candidates are the prime factors of the smallest
element, found by trial division -- a common divisor above
1 always has such a prime factor.

The three arms print the same 3 lines: the examples above
plus a singleton, a coprime pair, a triple whose whole GCD
is 1, four primes, a cut-then-join case, a late cut, a lone
`1` and a `1` between valid values (both `-1`, the
extension), the empty array, a lone maximum value, a large
prime beside a `2`, the maximum beside its predecessor, and
two longer cases (`2 1 1 2 2 4 3 2 -1 -1 0 1 2 2 2 2`);
every array of length 0..6 over `{1, 2, 3, 6}` (`big sweep:
5461 combos, -1814 splits in all, checksum 504091502` -- the
total is negative because the many arrays containing a `1`
contribute `-1` each); and 2000 random cases from the LCG
(1..9 elements, values 1..12, so `1`s and shared factors are
both frequent) (`2000 random cases: 3365 splits in all,
checksum 941129405`). Every checksum folds in the answer
via `(check * 131 + got + 2) % 1000000007`, the `+ 2`
keeping the fold non-negative when the answer is `-1`.
`minimum_splits.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
cut-mask oracle. 1500 random cases from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the cut-mask oracle |
| P2 | `-1` exactly when a `1` is present, else between 1 and n |
| P3 | reversing the array changes nothing |
| P4 | squaring every element changes nothing (gcd of squares is the square of the gcd) |
| P5 | appending a copy of the last element changes nothing |
| P6 | prepending a copy of the first element changes nothing |
| P7 | multiplying every element by 6 gives 1 (the whole array is one segment) |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 774065985,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random cases from the LCG
(1..1000 elements each, values 2..32769). Every
implementation prints `2000 random cases: checksum
70412942`.

BENCHTAB

Measured by hand under the build lock (load average about
2.3 from sibling kata work; mins in parentheses), medians
of 15 runs after warmup: Kāra 61.2 ms (min 60.3 ms), Rust
61.0 ms (min 60.2 ms; 61.5 ms with overflow checks on), C
62.4 ms (min 61.5 ms; its array is a fixed stack buffer
where the others allocate a vector per case), and Python
781 ms (min 770 ms, median of 5 after warmup). The compiled
implementations are indistinguishable at this load:
generation is inside the timed region for every
implementation, so these numbers are as much about building
a million-element workload and folding a GCD per element as
about the greedy scan itself. The Go mirror is written but
untested -- no Go toolchain on this machine.
