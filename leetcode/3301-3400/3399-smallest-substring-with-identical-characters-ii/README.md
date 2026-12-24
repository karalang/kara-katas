# 3399. Smallest Substring With Identical Characters II

Given a binary string `s` of length `n` and an integer
`numOps`, flip any index of `s` at most `numOps` times.
Minimize the length of the longest substring whose
characters are all identical, and return that minimum
length.

```
s = "000001", numOps = 1   ->  2
s = "0000",   numOps = 2   ->  1
s = "0101",   numOps = 0   ->  1
```

**Constraints:** `1 <= n == s.length <= 10^5`; `s`
consists only of `'0'` and `'1'`; `0 <= numOps <= n`.
The arms also honour the empty string (no substring, so
`0`), which the harness exercises. Each arm is
`fn min_length(s: ref String, num_ops: i64) -> i64` (the
solution arm as `Solution.min_length`; the brute arm as
`min_length_brute`).

Two facts drive the fast arms. For a limit `m >= 2` the
original runs are independent: a run of length `L` needs
`L / (m + 1)` flips (integer division) to bring every
piece within `m`, placing flips every `m + 1` chars and
never at a run edge, so no flipped char merges with the
neighbouring run into anything longer than `m`. For
`m == 1` the string must end up alternating, which costs
the cheaper of the two alternating patterns; the run
formula alone would underprice that case, since a flipped
char always merges with a neighbour when every piece must
be a single char.

## Approaches

| file | mechanism |
|---|---|
| `smallest_substring_with_identical_characters_ii.kara` ★ | binary search the limit `m` (feasibility is monotone), with the runs taken from one `chunk_by` pass over the bytes and each check summing `L / (m + 1)` over the runs, early-exiting past `numOps`; `m == 1` is priced by the alternating patterns. O(n log n) |
| `smallest_substring_with_identical_characters_ii_solution.kara` | the Solution template's arm: no binary search -- flips are handed out one at a time through a largest-first `PriorityQueue` of `(current longest piece, run length, flips given)`. A run of length `L` given `t` flips splits into `t + 1` pieces totalling `L - t`, so its longest piece reaches `ceil((L - t) / (t + 1)) = L / (t + 1)`, floored at 2, with the alternating case checked up front. Each flip goes to the run currently longest, which is optimal: while a run sits above a target `m`, a flip spent there is one every solution reaching `m` must also spend there |
| `smallest_substring_with_identical_characters_ii_brute.kara` | a literal DP over the state the statement talks about: `dp[flips][last][cur]` is the smallest longest identical substring seen so far over all ways to read a prefix spending `flips` flips, ending in char `last` with a trailing run of exactly `cur`; each next char is kept or flipped. No run formula and no alternating shortcut -- `m == 1` falls out of the state. O(n^2 * numOps) states per position, so small inputs only |
| `differential.kara` | the three arms against a DP oracle that prices each limit directly, eight more properties |

Idiomatic probing notes. `bytes.chunk_by(|a, b| a == b)`
on the `Vec[u8]` from `s.bytes().to_vec()`, mapping each
group to `run.len()`, works as written, as do the
solution arm's `PriorityQueue.max_first()` of
`(i64, i64, i64)` tuples with `heap.peek().cloned()`
matched against a tuple pattern, the differential's
`s.chars().rev().collect()` and complementing
`chars().map(...).collect()` into `String`, and
`"0".repeat(240)` for the big line. No feature gap is
filed: every surface the arms want is there.

All three arms print the same 3 lines: the examples above
plus `""`, `"0"` with 0 and 1 flips, `"00"` with 0 and
1, `"000"` with 0 and 1, `"0000"`/`"00000"` with 1,
`"000000"` with 1 and 2, `"00100"` with 1, `"0110"` with
1, `"0001000"` with 1 and 2, and `"111000111"` with 2
(`2 1 1 0 1 1 2 1 3 1 2 2 3 2 2 2 3 1 3`); a big case,
240 zeros with 23 flips (a limit of 10 needs
`240 / 11 = 21` flips, a limit of 9 needs `240 / 10 = 24`)
(`big case: 10` -- the brute arm's DP state is what keeps
this line at 240 chars; the other arms and the bench run
far longer strings); and 2000 random cases from the LCG
(1..30 chars, `numOps` 0..n, each next char flipping with
probability 1/3 so runs average 3 long)
(`2000 random cases: checksum 754153086`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`smallest_substring_with_identical_characters_ii.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
DP oracle: for a candidate limit, a DP over
`(last char, trailing run length)` holding the cheapest
flip count reaching each state prices that limit
directly, and the oracle tries limits from 1 up. No arm
prices limits this way -- the star binary-searches a
closed-form run cost, the solution allocates flips
through a heap, and the brute DP carries the longest run
in its state instead of bounding it. 1500 random cases
from the harness generation at 1..24 chars.

| | property |
|---|---|
| P1 | the three arms equal the DP oracle |
| P2 | complementing every bit preserves the answer |
| P3 | reversing the string preserves the answer |
| P4 | one more flip never makes the answer worse |
| P5 | with `n` flips the answer is 1 |
| P6 | with no flips the answer is the longest run present |
| P7 | minimality through the oracle's pricing: the answer's limit fits the flip budget, one less does not |
| P8 | the answer is 1 exactly when an alternating pattern fits the flip budget |
| P9 | the arms agree |

All 19,500 checks pass: `1500 cases: checksum 421775140,
19500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 binary strings of 20000
chars from the LCG (each next char flipping with
probability 1/3, so runs average 3 long and there are
roughly 6700 of them; `numOps` 0..1999), folding each
case's answer into the checksum. Every implementation
prints `200 random cases: checksum 409504248`; that sink
was verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed region
for every implementation, and at 4 million LCG steps per
run it is a large share of the compiled times; the rest
is the binary search summing over the run list about 15
times per case.

BENCHTAB

Measured by hand under the build lock (load average
about 1.9, with sibling katas benching on the same VM,
so the medians are soft), one warmup run then medians of
5 runs: Kara 156 ms, Rust 106 ms (124 ms with overflow
checks on), C 104 ms, and Python 4.7 s (median of 3).
The Go mirror is written but untested -- no Go toolchain
on this machine.
