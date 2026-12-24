# 1891. Cutting Ribbons

Given ribbon lengths `ribbons` and an integer `k`, cut the ribbons
into pieces of one equal integer length (discarding leftovers) so
that at least `k` pieces result. Return the greatest such length,
or `0` when even length 1 cannot make `k` pieces.

```
ribbons = [9,7,5], k = 3   ->  5
ribbons = [7,5,9], k = 4   ->  4
ribbons = [5,7,9], k = 22  ->  0
```

**Constraints:** `1 <= ribbons.length <= 10^5`,
`1 <= ribbons[i] <= 10^5`, `1 <= k <= 10^9`. The harness big line
uses the full 100000 ribbons but lengths 1 to 100, so the brute
arm's descending scan stays short; the bench uses the full length
range.

Each arm is `fn max_length(ribbons: Vec[i64], k: i64) -> i64` (the
solution arm as `Solution.max_length`, taking `own Vec[i64]`; the
brute arm as `max_length_brute`). The piece count at length `len`
is the sum of `ribbons[i] / len`, non-increasing in `len`.

## Approaches

| file | mechanism |
|---|---|
| `cutting_ribbons.kara` ★ | binary search the length between 0 and the longest ribbon, counting pieces over every ribbon with an early stop at `k`. O(n log max) |
| `cutting_ribbons_solution.kara` | the Solution template's arm: ribbons sorted, prefix sums by `scan` giving the total, so the search starts at `min(longest, total / k)`; each count skips ribbons shorter than the candidate with `partition_point`. O(n log n + n log max) |
| `cutting_ribbons_brute.kara` | try every length from the longest ribbon down, counting over all ribbons, first length reaching `k` wins. O(n * max) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

All three arms print the same 3 lines: LeetCode's three examples, a
single ribbon that just makes it, one that cannot, one ribbon cut
three ways, and two ribbons cut four ways (`5 4 0 1 0 3 2`);
100000 ribbons of length 1 to 100 with `k = 100000`
(`100000 ribbons, k=100000: 34`); and 2000 random cases of 1 to 12
ribbons of length 1 to 20 with `k` from 1 to 30 (`2000 random
cases: 9465 in all, checksum 454072499`). `cutting_ribbons.py`
mirrors the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: the greatest length whose piece count reaches `k`,
checking every length from 1 up. 1500 random cases of 1 to 12
ribbons of length 1 to 20 with `k` from 1 to 30, each with one more
ribbon drawn for P5. Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the answer is feasible and one longer is not (or 0 when 1 fails) |
| P3 | the order of the ribbons is irrelevant |
| P4 | asking for one more piece never lengthens the answer |
| P5 | an extra ribbon never shortens the answer |
| P6 | the arms agree |

All 12,000 checks pass on every arm: `1500 cases: checksum
204427524, 12000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 rounds of 20000 ribbons of length 1
to 100000 with `k = 30000`. Every implementation prints `50 rounds
of 20000 ribbons: checksum 731193812`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 3.1
at the start and 3.9 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 91 ms, Rust 105 ms (161 ms with overflow checks on),
C 89 ms, and Python 3.00 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
