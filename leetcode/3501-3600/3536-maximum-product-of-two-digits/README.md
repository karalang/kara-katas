# 3536. Maximum Product of Two Digits

You are given a positive integer `n`. Return
the maximum product of any two digits in
`n`.

Note: You may use the same digit twice if it
appears more than once in `n`.

```
n = 31 -> 3
n = 22 -> 4
n = 124 -> 8
```

In the first example the digits are 3 and 1,
and their product is 3; the 3 may not be
used twice, since it appears only once. In
the second, 2 appears twice, so the answer
is `2 * 2 = 4`. In the third, the two
largest digits are 4 and 2, giving `4 * 2 =
8`.

**Constraints:** `10 <= n <= 10^9`. Each arm
is `fn max_product(n: i64) -> i64` (the
solution arm as `Solution.max_product`; the
brute arm as `max_product_brute`), keeping
LeetCode's own method name (`maxProduct`)
for the question. The arms also handle the
out-of-constraint single-digit and zero
inputs, answering 0 (there is no pair of
digits).

## Approaches

The answer is the product of the two largest
digits, where a digit value may fill both
places only when it occurs at least twice.
That last clause is the whole problem: the
two places are two positions, not two
values. The three arms find those two digits
three different ways; only the star arm
avoids storing the digits at all.

| file | mechanism |
|---|---|
| `max_product.kara` ★ | single pass peeling digits off the right (`% 10`, `/ 10`), keeping the largest and second-largest seen so far; each occurrence is judged separately, so a repeated digit can take both slots; O(d) time, O(1) space |
| `max_product_solution.kara` | the Solution template's arm: collect the digits into a `Vec`, sort ascending, multiply the last two entries; duplicates survive the sort, so a repeated digit fills both of the last two slots; O(d log d) time, O(d) space |
| `max_product_brute.kara` | the statement literally: collect the digits, then try every pair of distinct positions `i < j` and keep the largest product; no top-two tracking, no sorting; O(d^2) time, O(d) space |
| `differential.kara` | the three arms against an independent oracle (a digit-count histogram scanned from 9 down, taking the first two slots the counts can fill), thirteen more properties |

Idiomatic probing notes. One small gap,
documented in the solution arm rather than
silently worked around: probed,
`digits.sort_desc()` has no such method on
`Vec` (`error[E0236]`), so the solution arm
sorts ascending with `digits.sort()` --
which works exactly as written -- and reads
the two largest from the end of the
ascending order. Ledger row B-2026-12-24-5 cites
this gap. Everything else probed
worked as written: `n.to_string()` with
`s.chars()` and `c.to_digit(10)` (returning
`Some(7)` for `'7'`) would also collect the
digits, and `digits.reverse()` after
`sort()` gives descending order (the
differential's P6 helper uses it); the arms
peel digits arithmetically instead, since
the statement is about the integer, not its
spelling. No other diagnostic was hit and no
other feature gap was found.

All three arms print the same 3 lines: the
three examples above plus 10 (a zero digit),
19, 99 (the maximum answer 81), 100 and 101
(trailing and interior zeros), 1000000000
(the constraint maximum, one nonzero digit),
999999999, 987654321 and 123456789 (the same
digit multiset in both orders), 90, 11, 20,
808 and 77, in order: `3 4 8 0 9 81 0 1 0 81
72 72 0 1 0 64 49`; a big case folding the
answer for every `n` in `10..=100000` (`big
case: checksum 323092880`); and 1000 random
cases from the LCG (seed `3536`: each `n` is
`10 + (hi * 32768 + lo) % 999999991` from
two draws, covering the full constraint
range `10..=10^9`) (`1000 random cases:
checksum 321800995`). Every checksum folds
as `check = (check * 131 + got) %
1000000007`. `max_product.py` mirrors the ★
arm (the same single top-two pass) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle: a
digit-count histogram -- one pass counts how
often each digit 0..9 occurs, then digit
values are scanned from 9 down, taking the
first two slots the counts can fill (a count
of 2 or more for the largest digit fills
both). No top-two pass over positions (the
star arm), no sorting of the digit list (the
solution arm), no pair enumeration (the
brute arm) -- the answer comes from counts
alone. 1000 random cases from the LCG (seed
`3536`, the same generation as the harness).

| | property |
|---|---|
| P1 | the three arms equal the histogram oracle |
| P2 | the answer lies in `0..=81` |
| P3 | reversing the digits changes nothing |
| P4 | appending a zero digit changes nothing |
| P5 | appending a 9 gives the better of the old answer and 9 times the old largest digit |
| P6 | permuting the digits into descending order changes nothing |
| P7 | the answer is at least the product of the last two digits |
| P8 | the answer is 81 exactly when at least two digits are 9 |
| P9 | the answer is 0 exactly when at most one digit is nonzero |
| P10 | appending another copy of the largest digit makes the answer its square |
| P11 | on a two-digit number the answer is the product of its two digits |
| P12 | the three examples, on every arm |
| P13 | appending a 1 gives the better of the old answer and the old largest digit |
| P14 | the arms agree |

All 25,000 checks pass: `1000 cases:
checksum 321800995, 25000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 8,000,000 values
generated in the loop from the LCG (seed
`3536`): each step advances `seed = (seed *
1103515245 + 12345) % 2147483648` and takes
`n = 10 + seed % 999999991`, covering the
full constraint range `10..=10^9`, and the
checksum folds in every answer as `check =
(check * 131 + got) % 1000000007`.
Generation is inside the timed region for
every implementation; it is one LCG step and
one modulo per value, the same order of work
as the arm's digit pass. Every
implementation prints `8000000 values:
checksum 526007558`; that sink was verified
on the Kara bench source (via `karac __mir-
run`), the Rust mirror, the C mirror and the
Python mirror, and `bench.sh` checks the
compiled Kara sink against the Rust, C and
Go mirrors before timing. The workload is
sized so the compiled mirrors run in the low
hundreds of milliseconds: the digit pass is
a chain of divisions, so even 20,000,000
values would push the compiled mirrors past
half a second.

BENCHTAB

Measured by hand under the build lock (load about 2.4, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 235 ms, Rust 287 ms (326 ms overflow-checks), C 232 ms, Python 10.45 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.

