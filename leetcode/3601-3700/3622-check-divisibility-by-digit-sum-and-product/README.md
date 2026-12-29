# 3622. Check Divisibility by Digit Sum and Product

You are given a positive integer `n`.
Determine whether `n` is divisible by
the sum of the following two values: the
digit sum of `n` (the sum of its digits)
and the digit product of `n` (the
product of its digits). Return `true` if
`n` is divisible by this sum; otherwise,
return `false`.

```
n = 99 -> true
n = 23 -> false
```

In the first example the digit sum is `9
+ 9 = 18` and the digit product is `9 *
9 = 81`, and `18 + 81 = 99` divides 99.
In the second the digit sum is `2 + 3 =
5` and the digit product is `2 * 3 = 6`,
and `5 + 6 = 11` does not divide 23. A
zero digit makes the product 0, so the
test reduces to divisibility by the
digit sum alone; every single digit is
false, because its divisor is twice
itself.

**Constraints:** `1 <= n <= 10^6`. Each
arm is `fn check_divisibility(n: i64) ->
bool` (the solution arm as
`Solution.check_divisibility`; the brute
arm as `check_divisibility_brute`). The
digit sum is at most 54 (`n = 999999`)
and the digit product at most `9^6 =
531441`, so the divisor is between 1 and
531495 and never zero for positive `n`.
The arms also handle the
out-of-constraint `n <= 0`, answering
`false`.

## Approaches

All three arms compute the same divisor,
`digit sum + digit product`, by three
genuinely different mechanisms. The star
arm peels digits off the least
significant end -- `x % 10`, then `x /
10` -- accumulating the sum (from 0) and
the product (from 1) side by side in one
pass, then tests `n % (sum + product) ==
0`. The Solution arm never peels: it
formats `n` as a decimal string and
walks its characters most significant
first, taking each digit as `ch as i64 -
48`, so no division or modulo extracts a
digit. The brute arm materialises the
digits into a `Vec`, takes the iterator
sum and product of that Vec as two
separate folds, and then checks
divisibility literally by repeated
subtraction -- subtract the divisor
until what remains is at most 0, and `n`
is divisible exactly when it lands on 0
-- at the cost of up to `n / (sum +
product)` subtractions (about 8700 on
average over the full range, 1000000 at
`n = 1000000` whose divisor is 1). The
differential checks all three against an
independent oracle that walks fixed
place values `10^6` down to `10^0` from
the most significant place, rebuilds `n`
from the place digits, and tests
divisibility by quotient reconstruction,
`(n / divisor) * divisor == n`.

| file | mechanism |
|---|---|
| `digit_divisibility.kara` ★ | one pass peeling digits least-significant-first (`x % 10`, `x / 10`), digit sum and product accumulated side by side, then `n % (sum + product) == 0`; `O(log n)` time, `O(1)` space |
| `digit_divisibility_solution.kara` | the Solution template's arm: format `n` as a decimal string, walk `f"{n}".chars()` most-significant-first with digit `ch as i64 - 48`, accumulate sum and product, then the same modulo test; `O(log n)` time and space, no digit extraction by division |
| `digit_divisibility_brute.kara` | the definition literally: collect the digits into a `Vec[i64]`, divisor is `digits.iter().sum() + digits.iter().product()`, divisibility by repeated subtraction of the divisor until the remainder is at most 0; `O(n / divisor)` subtractions, `O(log n)` space |
| `differential.kara` | the three arms against an independent oracle (fixed place values `10^6..10^0` descending, `n` rebuilt from place digits, quotient-reconstruction divisibility -- no peeling, no string, no digit Vec, no repeated subtraction), twenty-three properties in all, plus the structured harness cases, an exhaustive sweep of `1..=2000`, and the harness big sweep folded to its checksum |

Idiomatic probing notes. Everything
probed worked exactly as written; no
diagnostics and no gaps were found
(classification: none). In particular
formatting the digits as
`f"{n}".chars()` and recovering each
digit with `ch as i64 - 48`, the
iterator folds `digits.iter().sum()` and
`digits.iter().product()` over a
`Vec[i64]`, printing a `bool` answer
with `f"{check_divisibility(*n)}"` and
joining the shown answers with
`shown.join(" ")`, returning a `Parts`
struct from the differential oracle, and
threading the LCG state as `mut ref i64`
all type-check and run as spelled. No
silent workaround is hidden anywhere.

All three arms print the same 3 lines:
the two examples above plus `n = 1, 9,
10, 11, 19, 20, 42, 100, 101, 102, 120,
999, 999999, 1000000`, in order (`true
false false false true false true true
true true false true true false false
true`); a big case, every `n` in
`1..=20000` folded in order (`big case:
checksum 959468141`); and 1000 random
cases from the LCG (seed 3622: `seed =
(seed * 1103515245 + 12345) %
2147483648`, draw `seed / 65536`, two
draws per case combined as `n = (hi *
32768 + lo) % 1000000 + 1` because one
draw is below 32768, covering the full
constraint range) (`1000 random cases:
checksum 451957291`). The checksum folds
each answer as `check = (check * 131 +
got) % 1000000007` with `got` 1 for
`true` and 0 for `false`, identically in
every arm, the differential and every
bench mirror. `digit_divisibility.py`
mirrors the ★ arm (one-pass digit peel)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and the place-value oracle
described above. 1000 random cases from
the LCG (seed 3622, the same two-draw
generation as the harness), the 16
structured harness cases, an exhaustive
sweep of every `n` in `1..=2000`, and
the harness big sweep `1..=20000` folded
from both the star arm and the oracle.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the worked examples: 99 is `true`, 23 is `false` |
| P6 | the divisor is between 1 and 531495, never zero |
| P7 | digit sum in `1..=54`, digit product in `0..=531441` |
| P8 | a `true` answer needs divisor `<= n` |
| P9 | every single digit is `false` (its divisor is twice itself) |
| P10 | powers of ten are `true` (sum 1, product 0, divisor 1), including the maximum 1000000 |
| P11 | the oracle's place digits rebuild `n` exactly |
| P12 | digit count in `1..=7` |
| P13 | casting out nines: `n % 9` equals digit sum `% 9` |
| P14 | appending a zero digit zeroes the product and keeps the sum, so `10m` is decided by divisibility by the digit sum of `m` |
| P15 | a constructed trailing-zero case has product 0 and is decided by its digit sum |
| P16 | a trailing zero digit in `n` itself forces product 0 |
| P17 | `true` answers reconstruct by quotient, `false` answers leave a nonzero remainder |
| P18 | each generated case is in `1..=1000000` and the star arm is deterministic |
| P19 | the 16 structured harness cases, all three arms against the oracle |
| P20 | exhaustive: every `n` in `1..=2000`, all three arms against the oracle |
| P21 | the harness big sweep `1..=20000` folds to the harness big checksum 959468141, from the star arm and from the oracle |
| P22 | out of constraint (`n <= 0`) every arm answers `false` |
| P23 | both outcomes actually occur among the random cases |

All 32,054 checks pass: `1000 cases:
checksum 451957291, 32054 checks over 3
arms: 0 failures`. The checksum folds in
each star-arm answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 5000000
random `n` in `1..=1000000` from the LCG
(seed 3622, two draws per case combined
as `(hi * 32768 + lo) % 1000000 + 1`).
Each case draws `n`, runs the one-pass
digit sum/product check, and folds the
answer (1 for `true`, 0 for `false`)
into the checksum. Generation is inside
the timed region for every
implementation. Every implementation
prints `5000000 random cases: checksum
699614658`; that sink was verified
identical across the Kara (`karac check`
+ `karac __mir-run`), Rust (`rustc -O`,
plus the overflow-checks-on twin), C
(`cc -O2`) and Python mirrors, and
`bench.sh` (generated by
`scripts/new-bench.sh`, Kara built with
`karac build --release`) checks the
compiled Kara sink against the mirrors
before timing. The Go mirror is written
but untested -- no Go toolchain on this
machine.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.6-1.8, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`) | 114 ms |
| Rust (`rustc -O`) | 100 ms |
| Rust (`rustc -O -C overflow-checks=on`) | 106 ms |
| C (`clang -O3`) | 95 ms |
| Go | untested (no Go toolchain) |
| Python 3 | 7.69 s |
