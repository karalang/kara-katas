# 2464. Minimum Subarrays in a Valid Split

You are given an integer array `nums`. Splitting it into
**subarrays** (contiguous parts, every element in exactly
one) is **valid** if the **greatest common divisor** of the
first and last elements of each subarray is greater than
`1`. Return the minimum number of subarrays in a valid
split, or `-1` if no valid split is possible. Constraints:
`1 <= nums.length <= 1000`, `1 <= nums[i] <= 10^5`.

```
nums = [2,6,3,4,3]  ->  2
nums = [3,5]        ->  2
nums = [1,2,1]      ->  -1
```

In the first, `[2,6] | [3,4,3]` works and the whole array
does not (gcd(2, 3) = 1). In the second the pair has
gcd(3, 5) = 1, so the two singletons are forced -- a
singleton `[x]` is valid exactly when `x > 1`, since
gcd(x, x) = x. In the third both ends are `1`, and a `1`
can never be an endpoint of a valid subarray. Only the
endpoints of each subarray matter; the interior is
unconstrained, so `[6,1,6]` is one subarray. But an
interior `1` can still make a split impossible by blocking
every cut around it: `[3,11,1,5]` has no valid split,
because every subarray covering the `1` either starts or
ends at it or at a coprime pair of ends. With no `1`s at
all a split always exists (the singletons). The empty
array, outside the stated constraints, answers `0` in all
arms so the harnesses can exercise it.

Cutting as late as possible is not optimal here, unlike
the whole-subarray-gcd variant (#2436): in `[2,6,5,3]` the
longest valid first subarray is `[2,6]`, leaving `[5,3]`
to split as two singletons for 3 in all, while
`[2] | [6,5,3]` (gcd(6, 3) = 3) does it in 2. Extending a
subarray changes which element starts the remainder, so
the remainder's price is not monotone in the cut position
and every cut has to be priced -- that is the DP. The
star arm prices them without the quadratic endpoint scan:
sweeping starts from the right, it keeps for each prime
the best remainder price over the ends already swept past
that the prime divides, so a start only looks up its own
distinct prime factors.

Each arm is `fn valid_subarray_split(nums: Vec[i64]) ->
i64` (the solution arm as `Solution.valid_subarray_split`;
the brute arm as `valid_subarray_split_brute`).

## Approaches

| file | mechanism |
|---|---|
| `valid_subarray_split.kara` ★ | DP from the right, `f[i]` the fewest subarrays covering the suffix at `i`, with a prime-factor last-occurrence table: for each prime, the smallest `f[j + 1]` over swept ends `j` divisible by it; a start looks up its distinct prime factors (plus its singleton) and then registers itself as an end. O(n sqrt V + V) |
| `valid_subarray_split_solution.kara` | the Solution template's arm: DP over prefixes, `dp[i]` the fewest subarrays covering the first `i` elements, every reachable start paired with every end by a direct gcd check. O(n^2 log V) |
| `valid_subarray_split_brute.kara` | the definition literally: try every end for the next subarray, valid exactly when some candidate divisor above 1 divides both endpoints, recurse on the remainder. Exponential, harness keeps n <= 9 |
| `differential.kara` | the three arms against a cut-mask oracle (every subset of cut positions, segment validity tabulated by candidate divisors), seven more properties |

Probing notes: the known gap is GCD itself -- Kara has no
standard-library `gcd`, so the solution arm hand-rolls
Euclid's algorithm (recursively, at top level above the
`impl` since Kara has no nested items), the brute arm and
the oracle avoid it by trying candidate divisors, and the
star arm avoids it by factoring. Everything else idiomatic
works as written: `Vec.filled(max_v + 1, inf)` for the
table indexed by prime, `Vec.filled(n + 1, n + 1)` for the
DP tables, a flat `Vec[bool]` for the oracle's
segment-validity table, `nums.clone()` then `push` for the
append property, a `Vec[i64]` literal passed straight
where one is expected, and recursion passing the same
`Vec[i64]` down in the brute arm. One trap is in the brute
arm's own design rather than the language: checking a
subarray by trying every candidate divisor up to its
smaller endpoint scans towards `10^5` on a large prime
pair (the shown `[99991,99991]` case), which is the price
of reading the definition literally and why the harness
keeps the brute arm's arrays short. No silent workaround
was needed anywhere; the only gap is the missing `gcd`.

The three arms print the same 3 lines: the examples above
plus a singleton, a lone `1`, a `1` inside a valid
subarray, the greedy trap `[2,6,5,3]`, an interior-`1`
case, three primes, a whole-array gcd above 1, a lone
maximum value, a large prime beside a `2`, the same large
prime twice, a `1` at each end in turn, the empty array,
and two longer cases
(`2 2 -1 1 -1 1 2 2 3 1 1 2 1 -1 -1 0 1 4`); every array
of length 0..6 over `{1, 2, 3, 6}` (`big sweep: 5461
combos, 1126 subarrays in all, checksum 434204732`); and
2000 random cases from the LCG (1..9 elements, values
1..12, so impossible cases and shared prime factors are
both frequent) (`2000 random cases: 2219 subarrays in
all, checksum 56865283`). Every checksum folds in the
answer via `(check * 131 + got + 2) % 1000000007`, the
`+ 2` keeping the fold non-negative when the answer is
`-1`. `valid_subarray_split.py` mirrors the ★ arm, and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
cut-mask oracle. 1500 random cases from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the cut-mask oracle |
| P2 | an end `1` forces `-1`; `-1` only when a `1` is present; otherwise the answer is between 1 and n |
| P3 | reversing the array changes nothing |
| P4 | squaring every element changes nothing (gcd of squares is the square of the gcd) |
| P5 | appending a copy of the last element changes nothing |
| P6 | prepending a copy of the first element changes nothing |
| P7 | multiplying every element by 6 gives 1 (the whole array is one subarray) |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 514401278,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 400 random cases from the LCG
(1..1000 elements each, values 1..32768). Every
implementation prints `400 random cases: checksum
158100183`.

BENCHTAB

Measured by hand under the build lock (load average about
3.9 from sibling kata work; mins in parentheses), medians
of 5 runs after warmup: Kara 38.4 ms (min 38.0 ms), Rust
40.3 ms (min 39.5 ms; 40.9 ms with overflow checks on), C
32.9 ms (min 32.6 ms; its arrays are fixed buffers where
the others allocate a vector per case), and Python 734 ms
(min 628 ms). Generation is inside the timed region for
every implementation, so these numbers are as much about
building a 200k-element workload, trial-dividing every
element and filling the prime table per case as about the
DP sweep itself. The Go mirror is written but untested --
no Go toolchain on this machine.
