# 3732. Maximum Product of Three Elements After One Replacement

Given an integer array `nums`, you must replace
exactly one element with any integer in the range
`[-100000, 100000]`. After the replacement, choose
three elements at distinct indices from the
modified array and return the maximum possible
product.

```
nums = [-5, 7, 0] -> 3500000
  (replace 0 with -100000: (-5) * 7 * (-100000))
nums = [-4, -2, -1, -3] -> 1200000
  (replace -1 with 100000: (-4) * (-3) * 100000)
nums = [0, 10, 0] -> 0
  (at most one nonzero element can survive)
```

This is a public problem. The statement, examples
and constraints were verified by web search on
2027-01-01: LeetCode solution pages for this
problem and secondary mirrors agree on the three
examples above and on the constraints `3 <=
nums.length <= 10^5`, `-10^5 <= nums[i] <= 10^5`
(difficulty Medium per the secondary sources). The
official statement page itself was not read
directly here, so nothing beyond those
corroborated facts is claimed; in particular no
other examples are asserted. Each arm takes `nums:
ref Vec[i64]` and returns `i64` (the Solution arm
as `Solution.max_product`, the brute arm as
`max_product_brute`); the answer reaches `100000^3
= 10^15`, so `i64` is load-bearing. Outside the
constraints, an array of length under 3 answers 0
in every arm.

The key point is that the replacement is never a
burden: use it at full magnitude, as one of the
three chosen elements, with its sign picked to
match the product of the other two. The answer is
then `|a| * |b| * 100000` for the two kept
elements, so signs of the original elements are
irrelevant and only the two largest absolute
values matter; a third index to replace always
exists because `n >= 3`. The traps are keeping the
two largest signed values instead of magnitudes
(`[-100000, -99999, 1]` answers 999990000000000),
replacing one of the two largest magnitudes
instead of a third element, forgetting that at
most one nonzero survivor means 0 (`[0, 10, 0]`,
`[0, 0, 100000]`), and 32-bit overflow at `10^15`.

## Approaches

The star arm makes one pass keeping the two
largest absolute values seen (`top` and `second`,
a new maximum demoting the old one) and returns
`top * second * 100000`. The Solution arm
materializes every absolute value into a fresh
`Vec`, sorts it, and multiplies the last two
entries by 100000 -- the same optimum reached by
sorting all magnitudes rather than tracking the
top two, so duplicates and zeros need no case
analysis. The brute arm transcribes the definition
literally: for every replacement index and every
candidate replacement value in `[-100000, 0,
100000]` (endpoints suffice, since for fixed other
factors the product is linear in the replacement
value), it builds the modified array and
enumerates every triple of distinct indices,
including triples that do not use the replaced
index. The differential oracle enumerates every
pair of distinct indices and takes the largest
`|nums[i] * nums[j]| * 100000`: any feasible
triple either includes the replaced element,
bounding it by that pair bound, or it does not,
bounding it by the same expression for any two of
its elements (the third original element has
magnitude at most 100000), and the bound is
attained by keeping the best pair and replacing a
third index with a sign-matched `100000`.

| file | mechanism |
|---|---|
| `maximum_product_of_three_elements_after_one_replacement.kara` ★ | one pass tracking the two largest absolute values, times 100000; `O(n)` time, `O(1)` space |
| `maximum_product_of_three_elements_after_one_replacement_solution.kara` | materialize all absolute values, sort, last two times 100000; `O(n log n)` time, `O(n)` space |
| `maximum_product_of_three_elements_after_one_replacement_brute.kara` | literal: every replacement index and candidate value in `[-100000, 0, 100000]`, every distinct-index triple of the modified array; `O(n^4)` |
| `differential.kara` | three arms against a pair-enumeration oracle; structured cases, every array of length 3..5 over {-2, -1, 0, 1, 3}, every array of length 3..7 over {-1, 0, 2}, 200 big cases, 1000 random cases, scale cases |

Idiomatic probing notes. `nums[i].abs()`, `else
if` chains, `struct Solution {}` with `impl
Solution`, `mags.sort()`, `nums.clone()` with
indexed assignment `modified[r] = repls[t]`,
nested ranges `i + 1..n`, and `(nums[i] *
nums[j]).abs()` in the oracle were probed with
`karac check` and runs and work as written. The
kata needed no workaround (classification: none).

Mend probing notes. There is no `karac mend`
subcommand in this karac (kara-wt-kata, checked
`--help` 2027-01-01); the mend loop here is `karac
check --output=json` plus `karac fix` on copies of
the star arm in `/tmp` with likely user mistakes
introduced. Three probes were run. (1) Python-
style `abs(nums[i])` for `nums[i].abs()`:
`error[E0100]: undefined name 'abs': 'abs' is a
method, called on its first argument, as
'x.abs()'` -- the diagnostic names the exact
checking spelling, but carries no machine-
applicable fix, and `karac fix` reports no fixable
diagnostics and leaves the copy failing. (2)
Python `elif x > second`: `error[E0001]: 'elif' is
Python: Kara writes 'else if'`, with a machine-
applicable fix; `karac fix` applies it and the
fixed copy checks and runs byte-identical. (3)
Python power, `top * second * 10 ** 5`:
`error[E0001]: '**' is Python's power operator:
Kara has none, and raises a number to a power with
'x.pow(n)'`, with a machine-applicable fix to `top
* second * (10).pow(5)`; `karac fix` applies it
and the fixed copy checks and runs byte-identical.
So two of three mistakes are diagnosed with a fix
that lands the checking spelling; probe (1) is a
minor mend gap candidate -- the `abs(x)`
diagnostic could carry the same kind of rewrite to
`x.abs()` that `len(x)`-style diagnostics carry.
Gaps filed: none (coordinator files); duplicate:
none found by searching kata READMEs for this mend
outcome (checked 2027-01-01); unfiled: the
`abs(x)` no-fix candidate above.

All three arms print the same 3 lines: the
structured cases `3500000 1200000 0 0 600000
600000 1000000000000000 1000000000000000
999990000000000 2500000 0 100000 3500000 900000 0
999970000200000 999990000000000 200000000 3600000
0`, a big case of 200 generated arrays (n = 20,
values in -100000..100000 from two LCG draws per
value; LCG seed 3732; answers range
339060981000000..984600825000000) (`big case:
checksum 347091307`), and 1000 random cases (n in
3..10, values in -10..10, seed fresh; 375 cases
have n >= 8) (`1000 random cases: checksum
940283361`). The checksum fold is `((check * 131 +
ans) % 1000000007 + 1000000007) % 1000000007`, so
every language agrees. `maximum_product_of_three_e
lements_after_one_replacement.py` mirrors the ★
arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the pair-enumeration oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | `0 <= answer <= 10^15`, the answer is a multiple of 100000, and it is invariant under reversing the input |
| P6 | the verified examples and structured cases: 3500000, 1200000, 0, 0, 600000, 600000, 1000000000000000, 1000000000000000, 999990000000000, 2500000, 0, 100000, 3500000, 900000, 0, 999970000200000, 999990000000000, 200000000, 3600000, 0 |
| P7 | every array of length 3..5 over {-2, -1, 0, 1, 3} and every array of length 3..7 over {-1, 0, 2}, against the oracle |
| P8 | the 200 big cases fold to 347091307, answers ranging 339060981000000..984600825000000 (oracle-checked) |
| P9 | the 1000 random cases fold to 940283361 |
| P10 | 375 of the random cases have n >= 8 |
| P11 | the star arm is deterministic |
| P12-P15 | scale: 99998 zeros plus -100000 and 99999 (n = 100000) answer 999990000000000 (star and Solution), 38 zeros plus the same pair answer the same (brute), and the oracle on `[-100000, -99999, 1]` answers 999990000000000 |

All 67,924 checks pass: `1000 cases: checksum
940283361, 67924 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 5000 cases generated
in the loop, each 512 values in -100000..100000
(two LCG draws per value), LCG seeded 3732
continuing across cases; generation is inside the
timed region. Every implementation prints `5000
cases: checksum 650428983`, verified on Kara
(`karac check` and `karac __mir-run`), Rust (with
and without overflow checks), C and Python.
`bench.sh` is generated by `scripts/new-bench.sh`;
Go untested, no Go toolchain here. Coordinator
benches and ships; medians are placeholders until
then.

BENCHTAB

Measured whole-process medians 2027-01-01 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.7-2.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 19 ms |
| Rust (`rustc -O`) | 18 ms |
| Rust (`rustc -O`, overflow-checks) | 32 ms |
| C (`clang -O3`) | 18 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.08 s |

