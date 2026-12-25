# 3411. Maximum Subarray With Equal Products

Given an array `nums` of positive integers, call a
subarray *product equivalent* when
`prod(arr) == lcm(arr) * gcd(arr)`, and return the
length of the longest product equivalent subarray.

```
nums = [1, 2, 1, 2, 1, 1, 1] ->  5
nums = [2, 3, 4, 5, 6]       ->  3
nums = [1, 2, 3, 1, 4, 5, 1] ->  5
```

**Constraints:** `2 <= nums.length <= 100`;
`1 <= nums[i] <= 10`.
Each arm is `fn max_length(nums: Vec[i64]) -> i64`
(the solution arm as `Solution.max_length`; the brute
arm as `max_length_brute`). The arms also handle the
out-of-constraint empty and singleton arrays,
returning 0 and 1 by convention.

The load-bearing observation is per prime: in a
subarray of length at least three, the exponents of
any prime sum to `min + max` only when at most one
exponent is nonzero, so `prod == gcd * lcm` holds
exactly when the elements are pairwise coprime (and
then `gcd` is 1 and `lcm` is the product). Length two
is the exception — any pair obeys
`a * b == gcd(a, b) * lcm(a, b)`, coprime or not —
so every arm floors its answer at `min(n, 2)`. The
value bound matters too: the only primes are 2, 3, 5
and 7, 1s are coprime to everything and never force
a window to shrink, the lcm of any subarray divides
`lcm(1..10) = 2520`, and the gcd is at most 10, so
`gcd * lcm <= 25200` caps the product the literal
arms have to represent.

## Approaches

| file | mechanism |
|---|---|
| `maximum_subarray_with_equal_products.kara` ★ | sliding window over the pairwise-coprime subarrays, tracked by prime-factor counts: `counts[p]` is how many window elements prime `p` (in 2, 3, 5, 7) divides, and `bad` counts the primes dividing two or more window elements. Adding `nums[right]` updates the counts, the left edge advances until `bad` is 0 again, and the window is then the longest pairwise-coprime subarray ending at `right`; the answer is floored at `min(n, 2)` for the pair identity. O(n) time, O(1) space |
| `maximum_subarray_with_equal_products_solution.kara` | the Solution template's arm: fix the left edge and extend the right edge one element at a time, folding each new element into the running product, gcd and lcm and testing `prod == gcd * lcm` literally. The product is capped at the sentinel 25201 once it would pass 25200 (`gcd * lcm` can never exceed that), so the true product — up to 10^100 — is never represented. O(n²) time, O(1) space |
| `maximum_subarray_with_equal_products_brute.kara` | every subarray recomputed literally from scratch — product, gcd and lcm folded over its elements afresh, nothing carried between subarrays — stopping the scan once the product would pass the 25200 cap, since further elements (all ≥ 1) cannot restore equality. O(n³) in general (an array of 1s never trips the cap), so the random cases stay small |
| `differential.kara` | the three arms against a pairwise-gcd oracle (for each left edge, extend the right edge counting conflicting pairs with `gcd > 1`; a subarray of length at least three qualifies exactly when it contains none), nine more properties |

Idiomatic probing notes. The gaps: there is no
standard gcd or lcm — `a.gcd(18)` draws
`error[E0236]: no method 'gcd' on type 'i64'`, a free
`gcd(12, 18)` draws `error[E0100]: undefined name
'gcd'`, and `a.lcm(18)` likewise draws
`error[E0236]: no method 'lcm' on type 'i64'` — so
Euclid's algorithm is written out in the arms that
need it. There is also no index-built vector
constructor: `Vec.filled_with` does not exist
(probed: `error[E0236]: no associated function
'filled_with' on type 'Vec'`), so the big case and
the random arrays are built as
`(0..n).map(|i| ...).collect()` (ledger row
B-2026-12-24-12). Everything else
probed is there: iterating a literal prime list
`for p in [2, 3, 5, 7]`, indexing a literal pattern
`[1, 2, 1, 3, 1, 5, 1, 7][i % 8]`, bit operations
(`(m >> 1) & 1`, `1 << 3`), `xs.iter().product()`,
`n.min(2)` and `ans.max(...)`, indexed compound
assignment `counts[p] += 1`, `nums.clone()` with
`push`, slices `nums[1..].to_vec()` and
`nums[0..n - 1].to_vec()`, and closures capturing
`nums` to build the prepended-1 and reversed arrays
in the differential. `karac fmt --check` would
collapse the harness's shown-case list onto one
line, exactly as it would for the neighbouring
katas; the list stays in the pattern's
one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `[]`, `[7]`, `[6, 6]`, `[10, 10, 10]`,
`[1, 1, 1, 1]`, `[2, 3, 4]`, `[4, 9, 5, 7]`,
`[6, 10, 15]`, `[8, 9, 5, 7, 1, 1]`, `[2, 4, 3, 5]`,
`[1, 10, 1]`, `[9, 10, 7]`, `[2, 2, 3, 5, 7]`,
`[1, 2, 1, 2, 1]` and `[6, 6, 6]`
(`5 3 5 0 1 2 2 4 2 4 2 6 3 3 3 4 3 2`); a big case
of 400 elements repeating `[1, 2, 1, 3, 1, 5, 1, 7]`,
where a pairwise-coprime window holds each prime
once plus the 1s around them (`big case: 9`) —
chosen so all three arms can run it: the star slides
once over the array, the solution arm folds all
400 · 401 / 2 left/right pairs, and the brute arm's
literal scans trip the product cap within a few
prime factors; and 2000 random cases from the LCG
(length 2..13, values from `1..=m` for `m` in 1..10,
so 1-heavy arrays and arrays using the full value
range both occur)
(`2000 random cases: checksum 886097075`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`maximum_subarray_with_equal_products.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a pairwise-gcd oracle: for each left edge it
extends the right edge, counting the conflicting
pairs `(k, right)` with `gcd(nums[k], nums[right]) >
1`; a subarray of length at least three is product
equivalent exactly when it contains no conflicting
pair, and the `min(n, 2)` floor covers the pairs.
No arm counts conflicting pairs. 1500 random cases
from the LCG (length 2..10, values from `1..=m` for
`m` in 1..10).

| | property |
|---|---|
| P1 | the three arms equal the pairwise-gcd oracle |
| P2 | bounds: at least 2 (any pair qualifies), at most `n` |
| P3 | appending a 1 adds at most one and never hurts |
| P4 | prepending a 1 likewise |
| P5 | an all-ones array of length `n` answers `n` |
| P6 | a constant array above 1 answers exactly 2 |
| P7 | reversal invariance |
| P8 | dropping the last element loses at most one and never gains |
| P9 | dropping the first element likewise |
| P10 | the arms agree |

All 19,500 checks pass: `1500 cases: checksum
762219068, 19500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 400 queries from the
LCG, each of length 10000 with values in 1..10,
folding each answer into the checksum. Every
implementation prints
`400 queries: checksum 848461542`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 1.2 at the start and 1.6 at the end, so the
medians are soft), one warmup run then medians of 5
runs: Kara 153 ms, Rust 115 ms, C 357 ms
(`cc -O2`; the generated `bench.sh` builds its C
lane with `clang -O3`), and Python 5.4 s (median of
3). The Go mirror is written but untested -- no Go
toolchain on this machine.
