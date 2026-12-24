# 2417. Closest Fair Integer

You are given a **positive** integer `n`. We call an integer
`k` fair if the number of **even** digits in `k` is equal to
the number of **odd** digits in it. Return the **smallest**
fair integer that is **greater than or equal** to `n`.
Constraints: `1 <= n <= 10^9`.

```
n = 2    ->  10
n = 403  ->  1001
```

In the first, no one-digit integer is fair -- one digit is
either one even or one odd, never equal counts -- and `10`
has one of each. In the second, `403` has three digits, and
equal even and odd counts add up to an even digit count, so
no three-digit integer is fair either; the answer jumps to
four digits, and `1001` (two odd `1`s, two even `0`s) is the
smallest fair integer there: `1000` has three even digits to
one odd, and nothing between `403` and `1001` has an even
digit count at all.

That parity of the digit count drives everything. An odd
digit count is settled at once: the answer is the smallest
fair integer of the next length, `1` then half zeros then
half-minus-one ones (`10`, `1001`, `100011`, `10000111`,
`1000001111`). An even digit count usually has its answer in
the same length, but not always: `99` and `9999` have no fair
integer left at their length and jump two lengths, to `1001`
and `100011`. The jump can be enormous -- from `99999999`
the next fair integer is `1000001111`, nine hundred million
steps away -- so counting up from `n` is not a viable
mechanism at the top of the constraints, however short the
gap looks elsewhere. Both constructive arms below build the
answer digit by digit instead; the brute arm counts up
literally and the harness keeps it away from the cliff.

Each arm is `fn closest_fair(n: i64) -> i64` (the solution
arm as `Solution.closest_fair`; the brute arm as
`closest_fair_brute`).

## Approaches

| file | mechanism |
|---|---|
| `closest_fair.kara` ★ | constructive digit search: build the answer digit by digit, smallest first, never below `n` (`tight` prefix), pruning when a parity count passes half the length; odd length or an empty search falls to the smallest fair integer of the next even length. O(d) digit steps |
| `closest_fair_solution.kara` | the Solution template's arm: keep a prefix of `n`, bump one digit, fill the rest with the needed zeros then ones; bump positions tried rightmost first, so the first completion that can still balance is the answer. O(d^2), recounting each prefix |
| `closest_fair_brute.kara` | count up from `n` one integer at a time, testing each literally by counting its even and odd digits; no digit-count jump, no construction |
| `differential.kara` | the three arms against a literal oracle (count up, digits extracted into a vector and counted there), seven more properties, plus fixed boundary cases |

Probing notes: the idiomatic forms all work as written --
recursion returning `Option[i64]` with the digits passed as
`ref Vec[i64]` and matched for the first `Some`, `continue`
inside the digit loop, `digits.reverse()` after extracting
least-significant first, a helper method beside the main one
in `impl Solution`, and `while not is_fair(k)` in the brute
arm. No language gap had to be worked around in any arm.

The three arms print the same 3 lines: the examples above
plus `1`, already-fair `10`, `11`, `21`, `98`, the two-length
jump at `99`, `100`, `1000`, `1001`, `1234`, `2221`, and the
top of the constraints `999999999` and `1000000000`, both
answering `1000001111` (`10 10 10 12 21 98 1001 1001 1001
1001 1001 1234 2231 1000001111 1000001111`); every `n` from
1 to 2000 (`big sweep: 2000 values, 2410541 in all, checksum
335263297`); and 2000 random cases from the LCG, an even
digit count (2, 4, 6 or 8 digits) with leading digit 1..8 so
the brute arm's literal walk stays short (`2000 random
cases: 5258042411 in all, checksum 571139823`). Every
checksum folds in the answer via
`(check * 131 + got) % 1000000007`.
`closest_fair.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
literal oracle. 1500 random cases from the harness recipe,
then nine fixed boundary cases (odd lengths, the all-nines
jumps `9999 -> 100011`, `999999 -> 10000111` and
`99999999 -> 1000001111`, `88888888`, `89999999`, and the top
of the constraints) checked against their known answers for
the star and Solution arms only -- the brute walk is the
thing being avoided there.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is at least `n` and is itself fair |
| P3 | minimality at the edge: `n` is fair, or the integer just below the answer is not |
| P4 | a fair integer is its own closest fair integer |
| P5 | stepping `n` up by one keeps the answer while it is ahead, moves past it once reached |
| P6 | the answer has an even digit count and never passes the smallest fair integer two lengths up |
| P7 | dropping the last digit leaves an odd digit count, answered by the smallest fair integer of `n`'s length |
| P8 | the arms agree |

All 16,518 checks pass: `1500 cases: checksum 600286477,
16518 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200000 random cases from the LCG
(`n` in 1..1000000000, the full constraint range, odd digit
counts and all-nines boundaries included -- the search never
scans the gap). Every implementation prints `200000 random
cases: checksum 546807007`.

BENCHTAB

Measured by hand under the build lock, interleaved
round-robin so sibling-kata contention (load average about
6.9-7.2 during the run) spreads across implementations;
medians of 21 runs after warmup, mins in parentheses: Kāra
13.9 ms (min 12.6 ms), Rust 21.3 ms (min 16.4 ms; 37.0 ms
median with overflow checks on, though its min, 16.8 ms,
matches plain Rust -- the median gap is contention, not
checks), C 9.9 ms (min 7.6 ms; its digits live in a fixed
stack buffer where the others allocate a vector per case),
and Python 889 ms (min 809 ms, median of 5 after warmup).
Generation is inside the timed region for every
implementation. The Go mirror is written but untested -- no
Go toolchain on this machine.
