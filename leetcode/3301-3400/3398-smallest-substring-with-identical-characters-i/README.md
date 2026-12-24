# 3398. Smallest Substring With Identical Characters I

Given a binary string `s` of length `n` and an integer
`numOps`, flip any character (`'0'` to `'1'` or vice
versa) at most `numOps` times. Return the minimum
possible length of the longest substring of identical
characters after the flips.

```
s = "000001", numOps = 1   ->  2
s = "0000",   numOps = 2   ->  1
s = "0101",   numOps = 0   ->  1
```

**Constraints:** `1 <= n == s.length <= 1000`; `s`
consists only of `'0'` and `'1'`; `0 <= numOps <= n`.
The arms also honour the empty string (longest run
`0`), which the harness exercises. Each arm is
`fn min_length(s: ref String, num_ops: i64) -> i64`
(the solution arm as `Solution.min_length`; the brute
arm as `min_length_brute`).

## Approaches

| file | mechanism |
|---|---|
| `smallest_substring_with_identical_characters_i.kara` ★ | binary-search the answer `k` in `1..=n` (feasibility is monotone) with a greedy run check: for `k > 1` a run of length `L` needs `L / (k + 1)` flips, one after every `k` characters, summed over the runs with an early stop once the count passes `numOps`; `k = 1` is the alternating special case, costing the smaller mismatch count against `0101...` and `1010...` (the run formula would double-count flips shared between neighbouring runs) |
| `smallest_substring_with_identical_characters_i_solution.kara` | the Solution template's arm: one `enumerate().for_each(...)` pass collects the run lengths and the alternating mismatch count, then candidate lengths are scanned directly from `1` upward -- no binary search -- and the first whose flip count (`sum` of `len / (k + 1)` over the runs, alternating cost at `k = 1`) fits in `numOps` is the answer |
| `smallest_substring_with_identical_characters_i_brute.kara` | every candidate `k` from `1` upward gets a literal DP that decides each output character afresh: state (last output bit, current run length, plus a sentinel before the first character) in a flat `Vec.filled` table holding the fewest flips used with no run longer than `k`; the first `k` finishing within `numOps` wins, and `k = 1` falls out of the transitions with no special case |
| `differential.kara` | the three arms against a DP oracle over (flips used, last bit, current run) holding the smallest longest-run so far, eight more properties |

Idiomatic probing notes. `s.bytes().iter().enumerate()`
with `b - b'0'` widening implicitly in arithmetic and
comparisons, `String.push(char)` building generated
strings bit by bit, `"0".repeat(1000)`, the solution
arm's `enumerate().for_each(...)` closure mutating a
captured `Vec` of run lengths plus `run`/`prev`/
`mismatches`, `runs.iter().map(|len| len / (k + 1)).sum()`,
the brute arm's flat `Vec.filled(3 * width, inf)` DP
table with `dp = next;` reassignment each step, and
`bytes().iter().rev()` in the differential all work as
written; taking `s: ref String` lets one string be
handed to all three arms and the oracle, and string
literals pass directly. One surface surfaced while
probing: collecting `s.bytes().iter().map(|b| b - b'0')`
into a `Vec[i64]` is rejected (E0200) because `collect`
does not convert its items even though the same
expression widens in arithmetic -- the diagnostic names
the fix, `(b - b'0') as i64`. No feature gap is filed:
every surface the arms want is there, and the rejection
is deliberate, well-diagnosed design.

All three arms print the same 3 lines: the examples
above plus `""`/0, `"0"`/0, `"0"`/1, `"00"`/0, `"00"`/1,
`"000"`/0, `"000"`/1, `"0000"`/1, `"00000"`/1,
`"00000"`/2, `"00100"`/0, `"00100"`/1, `"010"`/0,
`"0011"`/1, and `"000111"`/2
(`2 1 1 0 1 1 2 1 3 1 2 2 1 2 2 1 2 1`); a big case,
1000 zeros with 333 flips (one flip every third
position leaves runs of at most 2; alternating would
take 500) (`big case: 2`); and 2000 random cases from
the LCG (1..80 bits, three quarters `'0'`, `numOps` up
to a third of the length)
(`2000 random cases: checksum 208729295`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`smallest_substring_with_identical_characters_i.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a DP oracle over (flips used, last output bit, current
run length) holding the smallest longest-run seen so
far -- it never asks about a candidate `k`, and no arm
keeps the longest run in its state. 1500 random cases
from the LCG (1..24 bits, three quarters `'0'`,
`numOps` up to half the length), shorter than the
harness generation so the oracle's state stays small.

| | property |
|---|---|
| P1 | the three arms equal the DP oracle |
| P2 | complementing every bit preserves the answer |
| P3 | reversing the string preserves the answer |
| P4 | one more flip never hurts, and `n` flips always buy an alternating string (answer 1) |
| P5 | one fewer flip never helps; with no flips the answer is the longest run already there |
| P6 | bounds: at least 1, never worse than doing nothing, never worse than the whole string |
| P7 | zero flips leaves the longest run, and `n / 2` flips always suffice to alternate |
| P8 | a constant string matches its closed form (`n / 2` flips for `k = 1`, `n / (k + 1)` above); an alternating string answers 1 |
| P9 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum
136554794, 24000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 random binary strings
from the LCG (20000..25000 bits, one eighth of them
`'1'` so runs are long, `numOps = n / 20`), folding
each case's answer into the checksum. Every
implementation prints `200 random cases: checksum
417532692`; that sink was verified identical across
the Kara, Rust, C and Python mirrors. Generation is
inside the timed region for every implementation, and
at ~4.5 million LCG steps per run it is a large share
of the compiled times; the rest is the binary search's
~15 run scans per string, cut short by the early stop
on infeasible candidates.

BENCHTAB

Measured by hand under the build lock (load average
about 1.9 at the start and 1.8 at the end, with sibling
katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 runs: Kara
94 ms, Rust 93 ms (137 ms with overflow checks on), C
136 ms, and Python 4.9 s (median of 3). The Go mirror
is written but untested -- no Go toolchain on this
machine.
