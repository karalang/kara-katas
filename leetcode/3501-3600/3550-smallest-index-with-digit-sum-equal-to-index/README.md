# 3550. Smallest Index With Digit Sum Equal to Index

You are given an integer array `nums`.
Return the smallest index `i` such
that the sum of the digits of
`nums[i]` is equal to `i`. If no such
index exists, return `-1`.

```
nums = [1, 3, 2] -> 2
nums = [1, 10, 11] -> 1
nums = [1, 2, 3] -> -1
```

In the first example the digit sums
are 1, 3 and 2, so only index 2
matches. In the second the digit sums
are 1, 1 and 2, matching at indices 1
and 2, and the smallest is 1. In the
third the digit sums are 1, 2 and 3,
each one past its index, so nothing
matches.

**Constraints:** `1 <= nums.length <=
100`, `0 <= nums[i] <= 1000`. Each arm
is `fn smallest_index(nums: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.smallest_index`; the brute
arm as `smallest_index_brute`),
keeping LeetCode's own method name
(`smallestIndex`) for the question.
The answer is `-1` or an index in
`0..=27`: a value of at most 1000 has
digit sum at most 27 (for 999; 1000
itself sums to 1), so no index past 27
can ever match, and 0 sums to 0,
matching index 0.

## Approaches

Scanning the indices in increasing
order and stopping at the first match
gives the smallest matching index
directly; the only work is the digit
sum at each index, at most four digits
under the constraints. The three arms
differ in how that scan and digit sum
are expressed -- iterator search, a
plain index loop, and a
collect-everything pass over the
decimal string -- so the differential
can check them against a reverse-scan
oracle that shares none of those
mechanisms.

| file | mechanism |
|---|---|
| `smallest_index.kara` ★ | idiomatic iterator search: `nums.iter().enumerate().position(...)` finds the first pair whose value's digit sum (arithmetic peel-the-last-digit helper) equals its index, `unwrap_or(-1)` for no match; O(n) time, O(1) space, stops at the first match |
| `smallest_index_solution.kara` | the Solution template's arm: plain index scan from 0 upward, each digit sum computed arithmetically inline (`% 10` / `/ 10`), returning the first matching index or `-1`; no iterator adapters, no helper, no collected state, O(n) time and O(1) space |
| `smallest_index_brute.kara` | the statement literally, with no early exit: every index is tested, each digit sum is computed from the value's decimal string (summing `ch - '0'` over its characters), all matching indices are collected, and the answer is their minimum, or `-1` when the collection is empty; O(n) time and O(n) space in the worst case |
| `differential.kara` | the three arms against an independent reverse-scan oracle (digit sums by place value, overwriting the answer at every match so the smallest survives), fourteen more properties, and an exhaustive sweep of every array of length at most 3 over nine representative values |

Idiomatic probing notes. Everything
probed worked as written, and no
feature gap was found: the star arm's
enumerated `position` closure
destructures `(i, x)` and
`unwrap_or(-1)` covers the no-match
case; the brute arm formats each value
with an f-string, iterates its
`chars()`, and takes
`hits.iter().min()` matched against
`Some` / `None`.

All three arms print the same 3 lines:
the three examples above plus a lone 0
(0), a lone 1 and a lone 1000 (-1,
-1), `[5, 10, 999]` matching at 1,
`[9, 19, 29]` matching nowhere, `[2,
2, 2]` matching at 2, `[0, 10, 20]`
matching everywhere so 0 wins, three
999s matching nowhere, `[10, 10]`
matching at 1, `[100, 200, 2]`
matching at 2, `[100, 200, 300]`
matching nowhere, six 5s matching at
5, and a non-matching filler prefix
ending in 18, whose digit sum 9
matches index 9, in order: `2 1 -1 0
-1 -1 1 -1 2 0 -1 1 2 -1 5 9`; a big
case planting the only match at every
target index 0..27 in a length-100
filler array, every same-value array
for eleven values at lengths 5 and
100, and the non-matching filler at
lengths 1, 2, 28 and 100, folding
every answer (`big case: checksum
25521440`); and 1000 random cases from
the LCG (seed `3550`: length 1..100,
each value 0..1000) (`1000 random
cases: checksum 675178887`). Every
checksum folds as `check = (check *
131 + got + 2) % 1000000007` (the +2
keeps the -1 answer's contribution
positive). `smallest_index.py` mirrors
the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: the indices are scanned in
reverse, overwriting the answer at
every match so the smallest matching
index is what survives, and each digit
sum is computed by place value
(thousands + hundreds + tens + ones).
No enumerate/position (the star arm),
no forward early-exit scan with an
arithmetic peel loop (the Solution
arm), no string digit sum or
collect-then-min (the brute arm). 1000
random cases from the LCG (seed
`3550`, the same generation as the
harness), plus an exhaustive sweep of
every array of length at most 3 over
nine representative values, the
planted match-at-every-target arrays,
and the same-value arrays from the big
case, each checked against the oracle
on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the reverse-scan oracle |
| P2 | the answer is -1 or a valid index, and never past 27 |
| P3 | the answer is -1 exactly when no index matches |
| P4 | a non-negative answer really matches at its own index |
| P5 | no index before the answer matches (and none anywhere when the answer is -1) |
| P6 | the three examples, on every arm |
| P7 | truncating just past the answer keeps it; with no match, the half-length prefix still has none |
| P8 | appending ten non-matching filler values changes nothing |
| P9 | overwriting everything after the answer with 999s changes nothing |
| P10 | the answer is the minimum matching index, or -1 when there are none |
| P11 | every digit sum is at most 27, so no index past 27 matches |
| P12 | each generated case is in the constraint domain: length 1..100, values 0..1000 |
| P13 | the arms agree with each other |
| P14 | index 0 matches exactly when the first value is 0, and then it is the answer |
| P15 | every array of length at most 3 over nine representative values, the planted match at every target 0..27, and the same-value arrays, all arms against the oracle |

All 27,607 checks pass: `1000 cases:
checksum 675178887, 27607 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 60000
arrays of length 100 generated in the
loop from the LCG (seed `3550`). Each
case draws a kind first, then 100
values in 0..1000; a value in the
first 28 positions that would match
its index is bumped by one (mod 1001),
so the first 28 positions never match,
and indices past 27 never can (digit
sums are at most 27). When the kind
draw is 0 mod 10 a 999 is planted at
index 27, the latest possible match;
the other nine cases in ten scan the
whole array and answer -1. Generation
is inside the timed region for every
implementation: 6 million values per
run. Every implementation prints
`60000 cases: checksum 721200038`;
that sink was verified on the Rust
mirror (`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror,
and `bench.sh` checks the compiled
Kara sink against the Rust, C and Go
mirrors before timing.

BENCHTAB

Measured by hand under the build lock (load about 2.2-3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 79 ms, Rust 72 ms (73 ms overflow-checks), C 64 ms, Python 4708 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
