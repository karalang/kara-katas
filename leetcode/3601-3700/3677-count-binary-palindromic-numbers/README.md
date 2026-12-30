# 3677. Count Binary Palindromic Numbers


You are given a non-negative integer `n`.
Return the number of integers `k` with
`0 <= k <= n` whose binary representation,
written without leading zeros, is a
palindrome.

```
n = 9 -> 6
n = 0 -> 1
```

In the first example the palindromes are
`0` (`0`), `1` (`1`), `3` (`11`), `5`
(`101`), `7` (`111`) and `9` (`1001`). In
the second, `0` itself counts.

This is a public (Hard) problem; the
statement, examples and constraints above
were verified against mirrored statement
pages, which agree on both examples. The
constraint is `0 <= n <= 10^15`. Each arm is
`fn count_binary_palindromes(n: i64) -> i64`
(the solution arm as
`Solution.count_binary_palindromes`; the
brute arm as
`count_binary_palindromes_brute`).

The whole problem is noticing that a binary
palindrome is fixed by its first half, so
there are only about `2 * sqrt(n)` of them
however large `n` is, and counting them is a
question about halves, not about `k`. Length
`l` contributes `2^(ceil(l / 2) - 1)`
palindromes -- the leading bit is forced to
1, the rest of the half is free -- and at
`n`'s own length every half below `n`'s top
half mirrors to a palindrome below `n`,
because a smaller top half already decides
the comparison. The trap is the boundary
half itself: its mirror may overshoot `n`
even though the half matches, and counting
it unconditionally overcounts exactly then.
Zero is the other trap: it has no leading
bit, so no length count includes it, and it
must be added by hand. At the ceiling
`n = 10^15` (50 bits) the answer is
`63356754`.

## Approaches


The star arm is the prefix-mirror closed
form. Shorter lengths are summed in closed
form -- lengths `1..2t` contribute
`2^(t + 1) - 2` and lengths `1..2t + 1`
contribute `3 * 2^t - 2` -- halves below
`n`'s prefix are counted by subtraction, and
the prefix's own mirror is constructed bit
by bit and counted exactly when it does not
exceed `n`, in `O(bits)` time. The Solution
arm walks the lengths instead: shorter
lengths contribute all their halves, added
length by length, and at `n`'s own length it
enumerates the halves upward, constructing
each palindrome with `reverse_bits` and
counting until one exceeds `n` -- at the
ceiling that is 13025107 constructions,
which is what the closed form avoids. The
brute arm is the statement literally: every
`k` from 0 to `n`, its bits reversed, counted
when the reversal equals `k`. The
differential checks all three against an
independent oracle that generates every
binary palindrome from its half's bit list,
and large `n` against a second oracle that
works on `n`'s own bit list.

| file | mechanism |
|---|---|
| `count_binary_palindromes.kara` ★ | prefix-mirror closed form: shorter lengths summed in closed form, halves below the prefix counted by subtraction, the prefix's mirror constructed and compared with `n`; `O(bits)` time, `O(1)` space |
| `count_binary_palindromes_solution.kara` | the Solution template's arm: enumerate halves by length -- shorter lengths contribute all their halves, then halves at `n`'s length are constructed upward with `reverse_bits` until one exceeds `n`; `O(bits)` lengths plus one construction per palindrome of `n`'s length |
| `count_binary_palindromes_brute.kara` | literal definition: every `k` in `0..=n`, bits reversed by repeated doubling, counted when the reversal equals `k`; `O(n log n)` time, `O(1)` extra space |
| `differential.kara` | the three arms against independent oracles (palindromes generated from half bit lists for small `n`; `n`'s own bit list for large `n`, the two oracles cross-checked), twenty-three properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, the 1000 random cases, powers of two to `2^49`, full lengths to 50, and the `10^15` ceiling |

Idiomatic probing notes.
`n.bit_length()` for the bit length, `>>`
and `<<` for the prefix and the mirror
placement, `(x >> i) & 1` for single bits,
`|` for joining the halves,
`prefix.reverse_bits()` shifted down and
masked for the Solution arm's mirrored low
bits, `0..=n` for the brute arm's inclusive
walk, `% 2` with `/ 2` for peeling bits, a
`Vec[i64]` of bits reversed in place, and
`(0..half).rev()` for reading a half from
its top bit were all probed with `karac
check` and runs and work as written.
Shifting by 64 -- the `reverse_bits` shift
at length 1, where there are no low bits to
mirror -- traps at run time with `shift
amount out of range`, so the Solution arm
guards that case explicitly; that is checked
arithmetic behaving as designed, not a gap.
No gaps (classification: none).

All three arms print the same 3 lines. The
first line is the two examples plus extras,
space-separated: the examples `9` and `0`;
`1` through `8`, crossing the first
palindromes `1`, `3`, `5` and `7`; `10`,
just past the example; the all-ones `15`,
`31`, `63`, `127`, `255` and `511`, each
followed by the next power of two `16`,
`32`, `64`, `128`, `256` and `512`, which
adds nothing; `17` and `21` (`10001` and
`10101`), palindromes just above a power of
two; `100`; and `1000`: `6 1 2 2 3 3 4 4 5
5 6 7 7 8 9 11 11 15 15 20 23 23 31 31 47
47 62`. The harness `n` stay at most 1000
because the brute arm runs the same harness
literally over `0..n`; correctness at the
ceiling is the differential's job, where the
brute arm is excluded. Then a big case of
200 deterministic cases, case `t` with `n =
(37 * t + 11) % 2001`, 200 distinct values
between 2 and 1972 (`big case: checksum
913494618`); and 1000 random cases from the
LCG (seed `3677`: `n = next % 5000`, so the
brute arm walks at most 5000 values a case
-- 510 cases are even and 490 odd, 35 are
palindromes themselves, 136 are at least
4096, at bit length 13, and 23 are below
100) (`1000 random cases: checksum
875242010`). Every checksum folds each
answer as `check = (check * 131 + ans) %
1000000007`. `count_binary_palindromes.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential


`differential.kara` holds copies of the
three arms and two independent oracles. The
small-`n` oracle shares no mechanism with
any arm: no prefix closed form as in the
star arm, no upward half walk with
`reverse_bits` as in the Solution arm, and
no walk over `k` as in the brute arm. It
generates every binary palindrome up to
`n`'s bit length by building each half as a
list of bits, appending the mirrored bits,
folding the bit list back to a value, and
counting those not exceeding `n`, plus zero.
Generation is only feasible for small `n` --
at the ceiling the answer itself is in the
tens of millions -- so large `n` use a
second oracle that works on `n`'s own bit
list: shorter lengths counted one by one,
the prefix read off the leading bits, and
the mirrored candidate built bit by bit.
The two oracles are checked against each
other on every random case, and the bit-list
oracle then carries the ceiling checks.
Cases are 1000 random cases from the LCG
(seed `3677`, the same generation as the
harness), the 200 deterministic big cases,
the structured harness cases, degenerate
and boundary inputs, powers of two to
`2^49`, full lengths to 50, and large
structured `n` including `10^15`, where the
Solution arm's enumeration constructs
13025107 palindromes of length 50. The
checksum folds each oracle answer as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples and `n = 1` |
| P6 | the answer is between 1 and `n + 1` |
| P7 | one more `k` adds at most one palindrome |
| P8 | the step from `n - 1` to `n` is 1 exactly when `n` itself is a binary palindrome |
| P9 | an even `n` adds nothing over `n - 1`, since a positive palindrome is odd |
| P10 | the answer is sandwiched between the full counts below and at `n`'s bit length |
| P11 | palindromes of `n`'s own length contribute between 0 (at a power of two) and all `2^(half - 1)` halves |
| P12 | the large-`n` bit-list oracle agrees with the generating oracle |
| P13 | the star arm is deterministic |
| P14 | each generated case is in the harness domain (`0 <= n < 5000`) |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | degenerate and boundary inputs (0, 1, 2, 4095, 4096, 5000), all arms against the oracle |
| P17 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P18 | powers of two to `2^49`: `f(2^k) = f(2^k - 1)`, `f(2^k + 1) = f(2^k) + 1`, star and Solution arms against the bit-list oracle |
| P19 | large structured `n` including `10^15` at its exact answer 63356754, star arm against the bit-list oracle (brute arm excluded) |
| P20 | selected large `n` including `10^15`, Solution arm against the bit-list oracle |
| P21 | full lengths to 50: at `n = 2^len - 1` every half of every length counts, summed length by length |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | even and odd `n`, palindromic `n`, `n` at bit length 13 and `n` below 100 all actually occur among the random cases (510, 490, 35, 136 and 23) |

All 14,071 checks pass: `1000 cases:
checksum 875242010, 14071 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 200000 cases
generated in the loop. Each case takes two
steps of the LCG seeded `3677` (`state =
(state * 1103515245 + 12345) % 2147483648`),
giving `a` and `b`, and combines them as
`n = (a % 1000000) * 1000000000 + (b %
1000000000)`, so `n` ranges over `0..10^15`,
touching the constraint ceiling's scale.
Each case runs the full star arm, the
prefix-mirror closed form; generation is
inside the timed region for every
implementation. The sink folds every answer
as `check = (check * 131 + ans) %
1000000007`. Every implementation prints
`200000 cases: checksum 87728175`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`clang
-O3`) and the Python mirror. The Kara bench
binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.9-2.1, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 11 ms |
| Rust (`rustc -O`) | 11 ms |
| Rust (`rustc -O`, overflow-checks) | 11 ms |
| C (`clang -O3`) | 10 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.98 s |
