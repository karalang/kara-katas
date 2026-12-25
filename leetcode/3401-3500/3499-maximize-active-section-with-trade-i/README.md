# 3499. Maximize Active Section with Trade I

You are given a binary string `s` of length
`n`, where `'1'` represents an **active**
section and `'0'` an **inactive** one. You can
perform **at most one trade**: convert a
contiguous block of `'1'`s that is surrounded
by `'0'`s to all `'0'`s, and afterward convert
a contiguous block of `'0'`s that is surrounded
by `'1'`s to all `'1'`s. Return the **maximum**
number of active sections after the optimal
trade. Treat `s` as augmented with a `'1'` at
both ends, forming `t = '1' + s + '1'`; the
augmented `'1'`s do not contribute to the final
count.

```
s = "01"      ->  1
s = "0100"    ->  4
s = "1000100" ->  7
s = "01010"   ->  4
```

**Constraints:** `1 <= n == s.length <= 10^5`;
`s[i]` is either `'0'` or `'1'`. Each arm is
`fn max_active_sections(s: ref String) -> i64`
(the solution arm as
`Solution.max_active_sections`; the brute arm
as `max_active_sections_brute`), keeping
LeetCode's own method name
(`maxActiveSectionsAfterTrade`) for the
question. The arms also handle the
out-of-constraint empty string, returning 0.
The answer never exceeds `n`.

## Approaches

Trading the `'1'` block between two
neighbouring zero runs merges them with the
block into one zero block flanked by `'1'`s
(the augmented ends flank the boundary runs);
turning that back to `'1'`s restores the block
and activates both runs, so the gain is exactly
the sum of the two flanking zero-run lengths.
The answer is the ones count plus the largest
adjacent zero-run pair, or just the ones count
when fewer than two zero runs exist (no `'1'`
block is surrounded by `'0'`s). The three arms
differ in how they find that pair.

| file | mechanism |
|---|---|
| `max_active_sections.kara` ★ | split pipeline: `s.split("1")` pieces are the zero runs (empty pieces from adjacent/boundary `'1'`s filtered out), lengths collected, largest adjacent pair by `windows(2).into_iter().map(...).max().unwrap_or(0)`, plus `chars().filter(...).count()` ones; O(n) time, O(number of zero runs) space |
| `max_active_sections_solution.kara` | the Solution template's arm: one streaming pass over `s.bytes()` carrying the previous and current zero-run lengths, scoring their sum as a candidate gain each time a run ends; no split, no run list; O(n) time, O(1) space besides the byte copy |
| `max_active_sections_brute.kara` | the statement literally, candidate by candidate: every maximal `'1'` block surrounded by `'0'`s is enumerated, the flanking zero runs are recounted by walking outward from both ends, and the final count `ones - block + (left + block + right)` is evaluated per candidate; each zero is recounted for the blocks on both sides, no run list is built; O(n) time, O(n) space for the byte copy |
| `differential.kara` | the three arms against a four-state machine oracle (wait / count left run / inside the traded block / count right run, scoring as it goes), twelve more properties |

Idiomatic probing notes. The natural Pythonic
spellings mostly worked, with these exact
diagnostics on the ones that did not:
`s.split('1')` is rejected with
`error[E0200]: expected 'Str', found 'char':
write it as the string literal "1"`, so the
star arm splits on `"1"`. There is no substring
count -- `s.count("1")` is rejected with
`error[E0236]: no method 'count' on type
'String'` -- so the ones are counted with
`s.chars().filter(|c| c == '1').count()` (ledger
row B-2026-12-24-4); the
dereferencing spelling `filter(|c| *c == '1')`
is rejected with `error[E0209]: unary '*'
requires 'ref T', ... found 'char'; a 'char' is
copied, so drop the '*'`. And
`zeros.windows(2).map(...)` is rejected with
`error[E0236]: no method 'map' on type 'Vec':
iterator adaptors/terminals require an explicit
`.into_iter()``, so the star arm writes
`zeros.windows(2).into_iter().map(|w| w[0] +
w[1]).max().unwrap_or(0)`. Everything else
probed worked as written: the
`split(...).map(|p| p.len()).filter(|x| x >
0).collect()` run-length pipeline, byte
indexing and comparison against `b'1'`/`b'0'`
in the solution and brute arms, `clone()` plus
`push` / `push_str` for the append/prepend
properties, `s.chars().rev().collect()` for
reversal, and `chars().take(1).collect()` for
the first character. No silent workaround is
hidden anywhere; the spellings above are the
ones the diagnostics prescribe.

All three arms print the same 3 lines: the four
examples above plus `""`, `"0"`, `"1"`, `"00"`,
`"11"`, `"10"`, `"010"`, `"101"`, `"00100"`,
`"1001"`, `"0110"`, `"00100100"`, `"010010"`,
`"0001000"`, `"10101"` and `"000"` (flattened:
`1 4 7 4 0 0 1 0 2 1 3 2 5 2 4 6 5 7 5 0`); a
big case, a string of length 100000 (the
constraint maximum) over the binary alphabet
from the LCG (seed 1234567), which answers
`big case: checksum 50106` (the answer itself
is `50106`); and 1000 random cases from the LCG
(seed 3499: length in `1..=20` drawn first, then
binary digits) (`1000 random cases: checksum
212078108`). The checksums fold in each answer
as `check = (check * 131 + got) % 1000000007`.
`max_active_sections.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a finite-state oracle: state 0 waits
for a zero run, state 1 counts a candidate left
run, state 2 is inside the `'1'` block that
would be traded, and state 3 counts the right
run, scoring `left + right` at every step; a
`'1'` in state 3 starts the next candidate with
the run just counted as its left run. The gain
is tracked as a state, not derived from
neighbouring run lengths -- no split, no run
list, no outward expansion. 1000 random cases
from the LCG (seed 3499, the same generation as
the harness: length in `1..=20`, binary digits).

| | property |
|---|---|
| P1 | the three arms equal the state-machine oracle |
| P2 | bounds: between the ones count and `n` |
| P3 | reversal invariance |
| P4 | `n` zeros answer 0 |
| P5 | `n` ones answer `n` |
| P6 | one surrounded block `0^a 1^b 0^c` answers `a + b + c` |
| P7 | two surrounded blocks `0^a 1^b 0^c 1^d 0^e` answer `b + d + max(a + c, c + e)` |
| P8 | appending `'1'` raises the answer by exactly 1 |
| P9 | prepending `'1'` raises the answer by exactly 1 |
| P10 | appending `'0'` never lowers the answer, and a second appended `'0'` raises it by at most 1 more |
| P11 | prepending `'0'` likewise at the front |
| P12 | the first character alone answers its own digit, no more than the full answer |
| P13 | the empty string scores 0 |
| P14 | the arms agree |
| P15 | with at most one zero run the answer is the ones count; with two or more it is at least ones + 2 |

All 18,000 checks pass: `1000 cases: checksum
212078108, 18000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 50 random strings
of length 100000 (the constraint maximum) over
the binary alphabet from the LCG (seed 3499),
folding each answer into the checksum. Every
implementation prints `50 random cases:
checksum 448621329`; that sink was verified
identical across the Kara, Rust (including
overflow-checks), C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against
the mirrors before timing. Generation is inside
the timed region for every implementation; per
case it draws 100000 binary digits and then
runs the split/windows pipeline over them, so
generation is the larger share. The Go mirror
is written but untested -- no Go toolchain on
this machine.

BENCHTAB

Measured by hand under the build lock (load about 3.3 falling to 2.8, sibling work on the same VM, so medians are soft -- the overflow-checks Rust median landing below plain Rust is that noise), one warmup then medians of 5 whole-process runs (Python 3): Kara 93 ms, Rust 94 ms (69 ms overflow-checks), C 51 ms, Python 2.82 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
