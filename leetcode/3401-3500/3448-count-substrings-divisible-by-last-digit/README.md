# 3448. Count Substrings Divisible By Last Digit

Given a string `s` consisting of digits, return
the number of substrings of `s` divisible by
their non-zero last digit. A substring may
contain leading zeros.

```
s = "12936"      -> 11
s = "5701283"    -> 18
s = "1010101010" -> 25
```

In the first example, of the 15 substrings only
`"29"`, `"129"`, `"293"` and `"2936"` are not
divisible by their last digit, so the answer is
15 - 4 = 11. In the third, only substrings ending
in `1` count, and there are 25 of those.

**Constraints:** `1 <= s.length <= 10^5`; `s`
consists of digits only. Each arm is
`fn count_substrings_divisible_by_last_digit(
s: String) -> i64` (the solution arm as
`Solution.count_substrings_divisible_by_last_digit`;
the brute arm as
`count_substrings_divisible_by_last_digit_brute`).
Outside the constraints, the empty string answers
0 on all three arms. The answer can reach about
`(10^5)^2 / 2`, which fits in `i64`.

Count by ending position: at index `i` with last
digit `d > 0`, how many substrings ending there
are divisible by `d`? The classical divisibility
rules settle most digits in O(1). Ending in 1, 2
or 5 always qualifies, so all `i + 1` substrings
count. Ending in 3 or 6 needs the digit sum
divisible by 3 (ending in 6 is already even), and
ending in 9 needs the digit sum divisible by 9;
prefix digit-sum residue frequencies count those,
since a substring's digit sum is the difference
of two prefix sums. Ending in 4 is decided by the
last two digits and ending in 8 by the last
three, because 100 is divisible by 4 and 1000 by
8: once the relevant suffix is divisible, every
longer substring ending here qualifies at once
(the length-2 case for 8 is checked separately,
since its last two digits are not covered by the
three-digit rule). Only 7 has no such rule, so
the star arm carries a 7-state DP of how many
substrings ending at the previous index have each
residue mod 7, rotated by appending the new
digit. One subtlety: the prefix frequencies are
queried before the current prefix sum is inserted,
so substrings counted at `i` start at or before
`i`, never after it.

## Approaches

| file | mechanism |
|---|---|
| `count_substrings_divisible_by_last_digit.kara` ★ | one pass, divisibility-rule casework on the last digit: 1/2/5 count all `i + 1` substrings ending here; 3/6 and 9 read prefix digit-sum residue frequencies (mod 3 / mod 9, empty prefix included, queried before inserting the current prefix); 4 and 8 check the last two / three digits and count every longer substring at once when the suffix is divisible; 7 uses a 7-state residue DP over substrings ending at the previous index. `O(n)` time, `O(1)` space |
| `count_substrings_divisible_by_last_digit_solution.kara` | the Solution template's arm: a uniform residue DP for every possible last digit at once, no casework. `dp[m][r]` counts substrings ending at the previous index with value `r mod m` for each `m` in 1..9; appending digit `d` rotates each class by `r -> (10r + d) mod m`, and the answer adds `dp[d][0]` when `d > 0`. 45 transitions per digit, `O(n)` time, `O(1)` space |
| `count_substrings_divisible_by_last_digit_brute.kara` | literal enumeration of every substring: from each start, extend one digit at a time carrying the value modulo 2520 = lcm(1, ..., 9). Every non-zero last digit divides 2520, so the residue determines divisibility by the last digit exactly, however long the substring grows. `O(n^2)` time, `O(1)` space; only feasible at the harness's sizes |
| `differential.kara` | the three arms against a literal oracle (below), nine more properties, and fixed example / rule-isolation / edge cases |

Idiomatic probing notes. `s.bytes()` gives a
`Vec[u8]`, and digits come out as
`bytes[i] as i64 - 48`. The more idiomatic-looking
`bytes[i] - '0'` is rejected with error E0200
("expected 'u8', found 'char'", probed here), so
the numeric 48 stays. Building a digit string
from computed digits goes through a `Vec[u8]` and
`String.from_utf8(...).unwrap()`; the direct
`(48 + d) as char` is rejected with error
E_INT_AS_CHAR ("cannot cast `i64` to `char`
directly because not every integer is a valid
Unicode scalar", probed here, with
`char.try_from(n)` suggested). Fixed-size arrays
work as written, including the solution arm's
nested `[[0; 9]; 10]` residue table and whole-array
assignment `dp = next`. `karac fmt` is applied to
all five `.kara` files. Ledger row B-2026-12-05-10
cites this kata.

All three arms print the same 3 lines: the three
examples above plus `"0"`, `"1"`, `"10"`, `"14"`
(the 4 rule failing), `"128"` (the 8 rule),
`"36"` (the 6 rule), `"999"` (the 9 rule),
`"2222"`, `"70"`, `"77"` (the 7 DP),
`"1001"`, `"123456789"` and the empty string; a
big case of 3000 digits, digit `i` equal to
`(i * 7 + 3) % 10`, so every last digit occurs
300 times and every rule is exercised at a size
the brute arm's `O(n^2)` enumeration still
handles; and 2000 random cases from the LCG
(1..16 digits, each 0..9, so leading zeros and
zero last digits occur). The checksum folds each
answer in as
`check = (check * 131 + got) % 1000000007`.

```
11 18 25 0 1 1 2 5 3 6 10 1 3 5 20 0
big case: 3000 digits, answer 2162900
2000 random cases: checksum 632499409
```

`count_substrings_divisible_by_last_digit.py`
mirrors the ★ arm (divisibility-rule casework,
prefix digit-sum frequencies, mod-7 DP) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle that shares no machinery
with them: it enumerates every substring, builds
its exact integer value digit by digit (at these
lengths it fits easily in `i64`), and tests
`value % last_digit == 0` directly -- no
divisibility rules, no residue DP, no mod-2520
shortcut. So the star arm's casework, the Solution
arm's uniform DP and the brute arm's lcm residue
are all checked against the definition, and
against each other. 1500 random cases from the
LCG (1..12 digits, each 0..9), plus fixed example,
rule-isolation (`"14"`, `"128"`, `"36"`, `"999"`,
`"2222"`, `"77"`), leading-zero (`"1001"`,
`"1111100000"`), all-ten-digits (`"9081726354"`)
and empty cases on all three arms and the oracle
before the loop.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | bounds: at least the non-zero single digits, at most the substrings ending in a non-zero digit |
| P3 | appending `"0"` changes nothing |
| P4 | prepending `"0"` can only add |
| P5 | appending `"1"` adds exactly `n + 1` |
| P6 | a string of `n` ones answers `n(n+1)/2` |
| P7 | a string of `n` zeros answers 0 |
| P8 | the first digit alone counts iff it is non-zero |
| P9 | the arms agree |
| P10 | splitting can only lose substrings: the whole answers at least the two halves together |

All 21,072 checks pass: `1500 cases: checksum
386257395, 21072 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, as in
the harness.

## Benchmarks

The bench runs the ★ arm on 40 cases from the
LCG, each a digit string of 40000..60000 digits
(each digit 0..9), folding each answer into the
checksum. Every implementation prints
`40 queries: checksum 429798891`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 1.8 with sibling katas running, so
the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
117 ms, Rust 116 ms, C 133 ms, Python 4.23 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
