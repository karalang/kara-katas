# 3663. Find The Least Frequent Digit

Given an integer `n`, find the digit
that occurs least frequently in its
decimal representation. If multiple
digits have the same frequency, choose
the smallest digit. Return the chosen
digit as an integer. The frequency of a
digit is the number of times it appears
in the decimal representation of `n`;
only digits that actually appear are
considered, so a digit with frequency 0
is absent, not least frequent.

```
n = 1553322 -> 1
n = 723344511 -> 2
```

In the first example, 1 appears once and
5, 3 and 2 each appear twice, so the
least frequent digit is 1. In the
second, 7, 2 and 5 each appear once
while 3, 4 and 1 each appear twice, so
the tie among the least frequent digits
goes to the smallest, 2.

**Constraints:** `1 <= n <= 2^31 - 1`.
Each arm is `fn least_frequent_digit(n:
i64) -> i64` (the solution arm as
`Solution.least_frequent_digit`; the
brute arm as
`least_frequent_digit_brute`). The arms
also answer the degenerate cases outside
the constraints: 0 answers 0, its own
representation, and a negative `n`
answers for its absolute value, the sign
not being a digit.

There are only ten digits, so the whole
problem is one frequency count and one
careful scan. Counting must ignore
absent digits -- their zero count would
otherwise always win -- and the scan
must break ties toward the smaller
digit, which an ascending scan that
replaces the answer only on a strictly
smaller positive count does for free:
the first digit to reach the minimum
frequency is the smallest one with it,
and no later digit can displace it
without being strictly rarer. At most
ten digits in range, so every arm is
effectively constant time; they differ
in how the digits and counts are got.

## Approaches

The star arm peels digits arithmetically
with `% 10` and `/ 10` into a fixed ten-
slot frequency table, then scans the
slots in increasing digit order. The
Solution arm goes through the decimal
string instead: formatting `n` gives its
digits as characters, each character's
digit value is its code point minus 48,
and the counts accumulate in a `Map`
keyed by digit, read back digit by digit
in the answer scan so the Map's
iteration order cannot leak into the
answer. The brute arm is the statement
literally: the digits themselves are
listed, and every position is a
candidate whose digit's frequency is
found by scanning the whole list and
counting matches, with the tie rule --
equal count, smaller digit wins --
stated outright. It assumes nothing
about ten slots or scan order, which is
what lets it validate the other arms'
modelling. The differential checks all
three against an independent oracle that
recounts each digit 0..10 by peeling a
fresh copy of `n`, keeping no table at
all.

| file | mechanism |
|---|---|
| `least_frequent_digit.kara` ★ | peel digits with `% 10` / `/ 10` into a `Vec.filled(10, 0)` frequency table, ascending strict-`<` scan of the slots; `O(log n)` time, `O(1)` space |
| `least_frequent_digit_solution.kara` | the Solution template's arm: digits from `f"{n}".chars()`, counts in a `Map[i64, i64]` via `entry(d).or_insert(0)`, read back with `counts.get(d) ?? 0` in digit order; `O(log n)` time and space |
| `least_frequent_digit_brute.kara` | literal definition: list the digits, recount each candidate digit by scanning the whole list, explicit equal-count tie comparison; `O(d^2)` time for `d` digits, `O(d)` space |
| `differential.kara` | the three arms against an independent oracle (recount each digit 0..10 by peeling a fresh copy of `n` -- no table, no string, no digit list), twenty-three properties in all, plus the structured harness cases, degenerate inputs, numbers at the `2^31 - 1` ceiling, the 200 big-case numbers, and the 1000 random cases |

Idiomatic probing notes. `Vec.filled(10,
0)` for the star arm's table, indexing
it with the i64 digit `counts[x % 10] +=
1`, and the ascending strict-`<` scan;
`f"{n}".chars()`, `ch.is_digit(10)`,
counting with
`*counts.entry(d).or_insert(0) += 1` and
reading back with `counts.get(d) ?? 0`
in the Solution arm; and building the
digit list with `digits.push(x % 10)`
plus the nested candidate/recount scans
in the brute arm were all probed with
`karac check` and runs and work as
written. Two natural Rust-style forms
were also probed and are rejected with
guiding diagnostics: `[0; 10]` as a
`Vec` (the diagnostic names
`Vec.filled(10, 0)`) and
`counts.get(d).copied().unwrap_or(0)`
(the diagnostic names `.cloned()` and
the `??` default). Guided rejections,
not gaps (classification: none).

All three arms print the same 3 lines.
The first line is the two examples (1,
2) plus extras, in order: the single
digits 1 and 8; 10, whose digits tie, so
0; 1000, three zeros against one 1;
1002, where 1 and 2 tie below the two
zeros; 11111 and 4444, one digit only;
112233, three digits tied at two, so 1,
and the same with a lone 4 appended;
1023456789, every digit once, so 0; the
ceiling 2147483647, where 4 appears
three times, 7 twice and the rest once,
so 1; 1000000000, nine zeros against one
1; 999999999; 123456789 and 987654321,
every digit once, so 1 either way; 1122
and 2211, tied pairs; 555444333, tied at
three, so 3; 77778888, tied at four, so
7; 101010, three 1s and three 0s, so 0;
2024, where 0 and 4 tie below the two
2s; 9009, tied pairs, so 0; 123321, tied
at two, so 1; 1223334444, counts 1, 2,
3, 4 by digit, so 1; and 50005, two 5s
against three 0s, so 5: `1 2 1 8 0 1 1 1
1 4 4 0 1 1 9 1 1 1 1 3 7 0 0 0 1 1 5`;
a big case folding 200 deterministic
nine-digit numbers, `n = 100000000 +
(1234567 * t) % 900000000` for `t` in
`0..200` (`big case: checksum
598111628`); and 1000 random cases from
the LCG (seed `3663`: length uniform in
`1..7`, leading digit uniform in `1..9`,
each later digit uniform in `0..9`, so
ties and the digit 0 both occur often,
with 214 answers of 0 and 786 nonzero)
(`1000 random cases: checksum
940975143`). Every checksum folds an
answer digit as `check = (check * 131 +
answer) % 1000000007`.
`least_frequent_digit.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: for each digit 0..10 in turn it
recounts that digit by peeling a fresh
copy of `n` all the way down, keeping no
table -- no ten-slot frequency `Vec` as
in the star arm, no string and `Map` as
in the Solution arm, and no digit list
with candidate scans as in the brute
arm. Cases are 1000 random cases from
the LCG (seed `3663`, the same
generation as the harness), the 200
deterministic big-case numbers, the
structured harness cases, degenerate
inputs (0 and negatives), and numbers at
the constraint ceiling (2147483647,
2147483646, 1000000000, 1999999999 and
1023456789). The checksum folds in each
oracle answer digit as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples, `1` and `2` |
| P6 | the answer digit actually occurs in `n` |
| P7 | the answer is a digit, 0..9 |
| P8 | no present digit occurs fewer times than the answer |
| P9 | no smaller present digit ties or beats the answer's frequency |
| P10 | reversing the digits changes nothing, unless trailing zeros drop away |
| P11 | sorting the digits descending changes nothing |
| P12 | writing `n` twice, doubling every frequency, changes nothing |
| P13 | appending every present digit once changes nothing |
| P14 | a repdigit of the answer at `n`'s length answers itself |
| P15 | the answer as a one-digit number answers itself |
| P16 | the least frequency is at most the average frequency |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate inputs and ceiling numbers, all arms against the oracle |
| P21 | the 200 big-case numbers, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | zero and nonzero answers both actually occur among the random cases (214 and 786) |

All 17,721 checks pass: `1000 cases:
checksum 940975143, 17721 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer digit as in the
harness.

## Benchmarks

The bench runs the ★ arm on 300000 cases
generated in the loop. The LCG seeded
`3663` (`state = (state * 1103515245 +
12345) % 2147483648`) continues across
cases, and each case takes `n = 1 +
state % 2147483647`, so nearly every
case is a full ten digits spread over
the whole constraint range and every
digit is peeled and counted before the
ten slots are scanned; no case exits
early. The work is the per-digit peel,
the fixed ten-slot frequency count and
the answer scan, on top of the same
generation step every implementation
runs. Generation is inside the timed
region for every implementation. The
sink folds every answer digit as `check
= (check * 131 + answer) % 1000000007`.
Every implementation prints `300000
cases: checksum 544385241`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The
C mirror counts in a fixed array of ten
slots on the stack, where the other
mirrors allocate their table; the
counting itself is the same. The Kara
bench binary is built and measured by
the coordinator (`bench.sh`, generated
by `scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.6-1.5, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 28 ms |
| Rust (`rustc -O`) | 27 ms |
| Rust (`rustc -O`, overflow-checks) | 27 ms |
| C (`clang -O3`) | 20 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.81 s |
