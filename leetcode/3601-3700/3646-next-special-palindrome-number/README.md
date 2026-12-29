# 3646. Next Special Palindrome Number

Given an integer `n`, return the smallest
special number strictly greater than `n`. A
number is special when it is a palindrome
and every digit `k` in it appears exactly
`k` times. Digit 0 therefore never appears
in a special number, since it would have to
appear 0 times.

```
n = 2 -> 22
n = 33 -> 212
```

In the first example 1 is special but not
greater than 2, and 22 (the digit 2 twice)
is the next special. In the second, 212 has
the digit 2 twice and the digit 1 once, and
no special lies in `34..211` (the next
candidates by length are 212 and 333).

**Constraints:** `0 <= n <= 10^15`. The
answer always fits in an `i64`: at the
ceiling `n = 10^15` it is 2666888888886662,
and in general it has at most one more digit
than `n`, because every length up to 21 is
the sum of a digit subset with at most one
odd digit (see below), so a special of the
next length always exists. Each arm is
`fn special_palindrome(n: i64) -> i64` (the
solution arm as
`Solution.special_palindrome`; the brute arm
as `special_palindrome_brute`).

The key observation is that a special number
is determined by its set of digits. Digit
`k` appears `k` times, so the length is the
sum of the digit set; and since a palindrome
has at most one digit with an odd count, the
set contains at most one odd digit. The
first half then holds `floor(k / 2)` copies
of each digit `k`, the odd digit (if any)
sits in the middle, and the second half
mirrors the first. There are only 6986
specials of length at most 17, which covers
every answer for `n <= 10^15`, but the gaps
between consecutive specials are wide: 55555
to 244442 is a gap of 188887, and near
`10^15` the gaps run to about `10^15`, which
is what makes the brute arm infeasible at
constraint scale.

## Approaches

The star arm enumerates, for the length of
`n` and then the next length up, every digit
subset with that sum and at most one odd
digit (recursive include/exclude over the
digits 1..9, pruning branches whose sum
passes the length or that take a second odd
digit), generates every palindrome from every
permutation of each subset's half multiset by
recursive quota descent, sorts the list,
drops duplicates, and binary-searches for the
first entry strictly greater than `n`. The
Solution arm never builds that list: it tries
lengths in increasing order, and for each
digit subset of the length it searches
constructively for the lexicographically
smallest first half that can still beat `n`,
descending the half positions digit by digit
in increasing order, spending from the
subset's half quotas and staying tight
against `n`'s prefix until it goes above it;
the first complete half whose palindrome
exceeds `n` is that subset's candidate, and
the smallest candidate over the subsets wins.
The brute arm is the literal definition:
increment from `n + 1`, testing each candidate
by digit reversal for the palindrome half and
digit counting for the frequency half. The
differential checks all three against an
independent oracle that enumerates subsets by
mask, walks each half multiset's distinct
permutations with the iterative
next-permutation step, collects all 6986
specials of length at most 17, sorts them
once, and answers by linear scan.

| file | mechanism |
|---|---|
| `special_palindrome.kara` ★ | enumerate digit subsets of `n`'s length, then the next length (include/exclude recursion with sum and odd-count pruning), generate all palindromes from the half multisets by quota descent, sort, dedup, binary-search the first entry `> n`; a few thousand generated palindromes per call at the ceiling (4690 specials of length 17) |
| `special_palindrome_solution.kara` | the Solution template's arm: lengths in increasing order, and per digit subset a constructive lexicographic DFS over the first half with half-quota pruning and a tight bound against `n`'s prefix, taking the smallest candidate over subsets; no full enumeration, no sort |
| `special_palindrome_brute.kara` | literal definition: increment from `n + 1`, checking palindrome by digit reversal and digit counts by a count table; cost is the gap to the next special, so it does not run at constraint scale |
| `differential.kara` | the three arms against an independent oracle (subsets by mask, iterative next-permutation of each half multiset, all 6986 specials of length at most 17 sorted once, linear scan -- no quota-descent generation, no lexicographic search, no incrementing), twenty-two properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive ranges (every `n` in 0..333 with all arms; ranges crossing 4444, 23332, 55555 and 244442 with the star and Solution arms), large structured cases up to the `10^15` ceiling, every `n` from `10^15 - 10` to `10^15`, and 50 large random cases with `n` in `0..10^15` (star and Solution arms; the brute gap there is infeasible) |

Idiomatic probing notes. Recursion with
quotas and the output list passed as
`mut ref Vec[i64]`, `Vec.filled` for the
quota and count tables, `out.sort()` followed
by a dedup pass, a recursive descent returning
-1 for "no candidate in this branch" with the
bound digit `Vec` indexed only while tight,
mask bit tests with `(mask >> (d - 1)) % 2`
in the oracle, and an iterative
next-permutation over a `mut ref Vec[i64]`
half (including the empty-half guard for
single-odd-digit subsets) were all probed
with `karac check` and runs and work as
written. No gaps (classification: none).

All three arms print the same 3 lines. The
first line is the two examples (22, 212) plus
extras, in order: 0 and 1 (the smallest
special is 1, so 1 itself steps to 22); 10
and 21, still below 22; 22 itself, stepping
to 212; 100; 212 itself, stepping to 333; 333
itself, stepping over the gap to 4444; 1000;
4443 and 4444, the latter stepping to 23332;
10000; 23331 and 23332, the latter stepping
to 32323; 55555, the largest five-digit
special, stepping over the widest gap in the
harness to 244442; 200000, inside that gap;
and 244441, one below 244442:
`22 212 1 22 22 22 212 212 333 4444 4444 4444
23332 23332 23332 32323 244442 244442 244442`;
a big case folding the 125 constructed cases
with `x`, `y` and `z` each in 0..4 (`n` is
the `x`-th of the specials [212, 333, 4444,
23332, 32323] minus `1 + 29y + 7z`, so `n`
sits just below a special -- or, for the two
smallest, sometimes below the previous one
too -- and the brute arm's gap stays under
150) (`big case: checksum 469379782`); and
1000 random cases from the LCG (seed `3646`:
each case first draws a kind in 0..3, then
`n` uniform in a range just below a special
-- kind 0 in 0..332, kind 1 in 4000..4443,
kind 2 in 23000..23331, kind 3 in
243500..244441 -- so every arm, including the
incrementing brute arm, stays feasible, the
widest random gap being 942, while `n` still
reaches about `2.4 * 10^5`; 78 of the 1000
answers have more digits than `n`) (`1000
random cases: checksum 635965726`). Every
checksum folds an answer as `check = (check *
131 + ans % 1000000007) % 1000000007`, since
an answer can exceed the modulus.
`special_palindrome.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it
enumerates digit subsets by mask, builds each
subset's sorted half multiset, walks its
distinct permutations with the iterative
next-permutation step, collects every special
of length at most 17 (6986 of them, covering
every answer for `n <= 10^15`), sorts the
list once, and answers each query by linear
scan for the first entry strictly greater
than `n` -- no recursive quota-descent
generation with sort and binary search per
length, no lexicographic half descent, and no
incrementing. Cases are 1000 random cases
from the LCG (seed `3646`, the same
generation as the harness), the 125
constructed cases, the structured harness
cases, exhaustive ranges (every `n` in 0..333
with all three arms; 4000..4444, 23000..23332,
55500..55600 and 244000..244442 with the star
and Solution arms, the brute arm joining only
on the subranges just below a special where
its gap is under 50), large structured cases
up to the `10^15` ceiling including powers of
ten, specials and one below a special, every
`n` from `10^15 - 10` to `10^15`, and 50
large random cases continuing the same LCG
past the harness draws (four draws combine
base-32768 and reduce modulo `10^15 + 1`, so
`n` ranges over `0..10^15`), where the brute
arm does not run because its gaps there are
infeasible. The checksum folds in each oracle
answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (where its gap is feasible) |
| P4 | the arms agree with each other |
| P5 | the examples and boundary, 2 -> 22, 33 -> 212, 0 -> 1, 1 -> 22 |
| P6 | the answer is strictly greater than `n` |
| P7 | the answer is special, by an independent digit-vector palindrome and count check |
| P8 | minimality against the oracle list: no oracle special lies in `(n, ans)` |
| P9 | monotonicity: `f(n + 1) >= f(n)`, keeping the answer when it was already past `n + 1` |
| P10 | one below the answer, the answer is still next: `f(ans - 1) = ans` |
| P11 | the answer has at most one more digit than `n` |
| P12 | the answer has no zero digit |
| P13 | the star arm is deterministic |
| P14 | each generated case is in the valid domain |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P17 | exhaustive ranges: 0..333 with all arms, and ranges crossing 4444, 23332, 55555 and 244442 with the star and Solution arms (brute on the subranges just below a special) |
| P18 | large structured cases up to `10^15` against the oracle, three answers pinned to known values (`10^15 -> 2666888888886662` among them), and every `n` from `10^15 - 10` to `10^15` |
| P19 | 50 large random cases with `n` in `0..10^15`, star and Solution arms against the oracle, folding to a pinned checksum |
| P20 | the oracle list itself: 6986 entries, strictly increasing, every entry special, starting 1, 22, 212, 333, 4444 |
| P21 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P22 | same-length and longer answers both actually occur among the random cases (922 and 78) |

All 23,195 checks pass: `1000 cases:
checksum 635965726, 23195 checks over 3
arms: 0 failures`. The checksum folds in each
oracle answer as in the harness.

## Benchmarks

The bench precomputes the star arm's
enumeration once -- all 6986 special
palindromes of length at most 17, generated
from every digit subset of 1..9 with at most
one odd digit, sorted and deduped -- then
answers 800000 queries by binary search for
the first special strictly greater than `n`.
Queries come from the LCG seeded `3646`
(`state = (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`): four
draws combine base-32768 into a value below
`2^60`, reduced modulo `10^15 + 1`, so `n`
ranges over the full constraint interval
`0..10^15` and the binary search over the
6986-entry list does real work on every
query. Generation is inside the timed region
for every implementation. The sink folds
every answer as `check = (check * 131 + ans %
1000000007) % 1000000007`. Every
implementation prints `800000 cases: checksum
79436526`; that sink was verified on the Kara
bench source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc -O`),
the C mirror (`clang -O2`) and the Python
mirror. The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds
with `karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.3-2.6, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 50 ms |
| Rust (`rustc -O`) | 49 ms |
| Rust (`rustc -O`, overflow-checks) | 53 ms |
| C (`clang -O3`) | 53 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.51 s |
