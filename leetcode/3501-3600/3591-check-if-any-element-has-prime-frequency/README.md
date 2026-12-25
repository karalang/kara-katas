# 3591. Check if Any Element Has Prime Frequency

You are given an integer array `nums`.
Return `true` if any element of `nums`
occurs a prime number of times, and
`false` otherwise. A frequency of `0` or
`1` is not prime, and neither is a
composite frequency such as `4`, `6` or
`9`; `2`, `3`, `5`, `7`, `11`, ... are.

```
nums = [1,2,3,4,5,4] -> true
nums = [1,2,3,4,5] -> false
nums = [2,2,2,4,4] -> true
```

In the first example `4` occurs twice and
every other element once, and `2` is
prime. In the second every element occurs
once, and `1` is not prime. In the third
`2` occurs three times and `4` twice, and
both `3` and `2` are prime.

**Constraints:** `1 <= n <= 100` and
`0 <= nums[i] <= 100`. Each arm is `fn
has_prime_frequency(nums: ref Vec[i64])
-> bool` (the solution arm as
`Solution.has_prime_frequency`; the brute
arm as `has_prime_frequency_brute`). The
star arm relies on the value bound for its
101-slot frequency array; the other arms
and the differential's oracle do not. The
empty array (below the constraint floor)
answers `false` in every arm.

## Approaches

Count first, judge second. A frequency
that is prime partway through the input
can still grow into a composite -- two
copies of a value are prime, four are not
-- so no arm may answer `true` from a
partial count. Each arm therefore obtains
finished frequencies by a different
mechanism and only then tests them for
primality, also by a different mechanism,
so the differential can check all three
against a fourth. The star arm counts into
a frequency array indexed by the value
itself and sieves primality up to `n`; the
Solution arm sorts a copy so equal values
form runs whose lengths are the
frequencies, judged by trial division; the
brute arm recounts every position from
scratch and counts divisors literally.

| file | mechanism |
|---|---|
| `has_prime_frequency.kara` ★ | one pass into a `Vec[i64]` of 101 slots indexed by the value itself (`counts[*x] += 1`, the value bound making hashing unnecessary), plus a sieve `Vec[bool]` up to `n` (0 and 1 marked non-prime, multiples of each surviving `p` crossed out from `p * p`); the finished table is then scanned for a count of at least 2 that the sieve kept; `O(n + 101)` time |
| `has_prime_frequency_solution.kara` | the Solution template's arm: the input is cloned and sorted, equal values form one run, and each finished run's length is judged by trial division with divisors `d` while `d * d <= count`; no frequency table, no sieve, no use of the value bound; `O(n log n)` time |
| `has_prime_frequency_brute.kara` | the statement literally: for every position, recount from scratch how many positions hold the same value (each value recounted once per occurrence), and count that count's divisors over the whole range `1..count`, prime meaning exactly two; no table, no sorting, no sieve, no square-root shortcut; `O(n^2)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (frequencies counted in a `Map[i64, i64]` keyed by value, each count judged by looking for a divisor over the whole range `2..count`; no frequency array, no sort runs, no per-position recount, no sieve), nineteen properties in all, and an exhaustive sweep of every array over `{0, 1, 2}` of length `0..7` plus the structured harness cases |

Idiomatic probing notes. `Vec.filled(101,
0)` and `Vec.filled(n + 1, true)` build
both of the star arm's tables, and
`counts[*x] += 1` increments through an
index taken from iterating the input, as
written. A `bool` interpolates in an
f-string as `true`/`false`, which is how
the harness prints its first line. The
Solution arm's `nums.clone()` then
`.sort()` and the oracle's
`freq.entry(*x).or_insert(0)` with
`*e += 1` through the entry handle also
work as written. No silent workarounds
were needed.

All three arms print the same 3 lines. The
first line is the answers of the three
examples above (`true`, `false`, `true`)
plus extras, in order: a single element
(`false`); a pair (`true`); four `0`s
(`false` -- `4` is composite, and `0` is
the value floor); five `100`s (`true` --
`5` is prime, and `100` is the value
ceiling); six `0`s (`false`); two values
four times each (`false`); four of one
value and three of another (`true` -- one
prime frequency among composites is
enough); seven of a value (`true`) and
nine of a value (`false`); four values
twice each (`true`); three values four
times each (`false`); the two extreme
values once each (`false`); `0` twice with
`100` four times (`true`); ten of a value
(`false`) and eleven of a value (`true`);
frequencies `2`, `4` and `6` together
(`true`); and the empty array (`false`,
below the constraint floor): `true false
true false true false true false false
true true false true false false true
false true true false`; a big case folding
the answer for one value repeated `f`
times for every `f` in `0..100` (the whole
frequency range at the constraint ceiling)
followed by two values repeated `f` and
`g` times for every `f` and `g` in
`0..20` (542 cases in all) (`big case:
checksum 848003858`); and 1000 random
cases from the LCG (seed `3591`: `n`
uniform in `1..20`, values uniform in
`0..9`, dense enough in repeats that both
answers occur often) (`1000 random cases:
checksum 799552863`). Every checksum folds
each answer as `check = (check * 131 +
bit) % 1000000007`, where `bit` is `1` for
`true` and `0` for `false`.
`has_prime_frequency.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it counts frequencies in a `Map` keyed by
value -- not the star arm's 101-slot
array, not the Solution arm's sort runs,
not the brute arm's per-position recount
-- and judges each count by looking for a
divisor over the whole range `2..count`,
not by sieve, square-root trial division
or divisor counting. Cases are 1000 random
cases from the LCG (seed `3591`, the same
generation as the harness), plus an
exhaustive sweep of every array over
`{0, 1, 2}` of length `0..7`, the
structured harness cases, and degenerate
and ceiling inputs, each checked on all
three arms where applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `true`, `false` and `true`, on the star arm |
| P6 | a `true` answer needs a repeated value (a prime frequency is at least 2; an all-distinct array answers `false`) |
| P7 | reversing the order preserves the answer |
| P8 | relabelling each value `x` to `100 - x` preserves the answer (a bijection on `0..100`) |
| P9 | relabelling each value `x` to `(x + 37) % 101` preserves the answer (likewise a bijection) |
| P10 | appending one copy of an absent value (a frequency of 1) preserves the answer |
| P11 | appending four copies of an absent value (a composite frequency of 4) preserves the answer |
| P12 | appending two copies of an absent value (a prime frequency of 2) makes the answer `true` |
| P13 | duplicating every element doubles every frequency `f` to `2f`, prime exactly when `f` is 1, so the doubled array answers `true` exactly when the original has a singleton value |
| P14 | deleting every copy of the first value removes one frequency and leaves the rest, so a `false` answer stays `false` |
| P15 | no arm mutates the caller's `nums` |
| P16 | each generated case is in the valid domain: `n` in `1..20`, values in `0..9` |
| P17 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P18 | every array over `{0, 1, 2}` of length `0..7`, plus the structured cases, all arms against the oracle |
| P19 | degenerate and ceiling inputs: the empty array and a single element answer `false`; 97 copies of `100` answer `true` while 99 and 100 copies answer `false`; the 100 distinct values `0..99` answer `false`, and replacing the last with a second `0` answers `true`; two `0`s answer `true` |

All 24,912 checks pass: `1000 cases:
checksum 799552863, 24912 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

One case is capped at `n = 100` by the
constraints, so the bench scales by many
in-constraint cases instead: the ★ arm on
30000 cases of `n = 100`, generated in the
loop. In case `c` the base value at index
`i` is `((i % 25) * 37 + c * 17) % 101`:
each residue `i % 25` occurs exactly four
times and `r -> (37r + 17c) % 101` is
injective for `r` in `0..24`, so the base
case has 25 values with frequency 4 each
-- composite, so the answer is `false` and
the scan of the frequency table runs to
the end. In every third case (`c % 3 ==
0`) the first two slots are stolen to the
value `100`, leaving their base values
with frequency 3 (prime) and giving `100`
two extra occurrences, so exactly those
cases answer `true`. Generation is inside
the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + bit) %
1000000007`. Every implementation prints
`30000 cases: checksum 645180253`; that
sink was verified on the Kara bench source
(via `karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks
twin), the C mirror (`clang -O3`) and the
Python mirror. The Go mirror is untested,
no Go toolchain. The C mirror keeps the
input and both tables in stack arrays
reused across cases, where the other
mirrors allocate a fresh list per case, so
its time is not like-for-like on
allocation.

BENCHTAB

Measured by hand under the build lock
(load about 1.1-1.5, sibling work on the
same VM, so medians are soft and
individual compiled runs spiked to roughly
double their median), one warmup then
medians of 5 whole-process runs (Python
3): Kara 25 ms, Rust 30 ms (55 ms
overflow-checks), C 24 ms, Python
1543 ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no
Go toolchain.
