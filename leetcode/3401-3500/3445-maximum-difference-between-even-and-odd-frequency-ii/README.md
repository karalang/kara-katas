# 3445. Maximum Difference Between Even and Odd Frequency II

Given a string `s` of digits `'0'` to `'4'` and an
integer `k`, find the maximum difference
`freq[a] - freq[b]` over substrings of `s` of length
at least `k`, where character `a` has an odd
frequency in the substring and character `b` has an
even frequency. The substring may contain more than
two distinct characters. Only characters present in
the substring count: `b`'s even frequency is at
least 2, never the 0 of an absent character (with
`s = "110"`, `k = 3`, counting an absent digit as
even would give `1 - 0 = 1`, but the answer is
`-1`).

```
s = "12233",   k = 4 -> -1
s = "1122211", k = 3 -> 1
s = "110",     k = 3 -> -1
```

In the first example the substring `"12233"` has
`'1'` once and `'3'` twice, giving `1 - 2 = -1`. In
the second, `"11222"` has `'2'` three times and
`'1'` twice, giving `3 - 2 = 1`. In the third the
only substring is `"110"` itself: `'0'` once,
`'1'` twice, `1 - 2 = -1`.

**Constraints:** `3 <= s.length <= 3 * 10^4`; `s`
consists only of digits `'0'` to `'4'`; the input is
generated so at least one substring has a character
with an even frequency and a character with an odd
frequency; `1 <= k <= s.length`. Each arm is
`fn max_difference(s: String, k: i64) -> i64` (the
solution arm as `Solution.max_difference`; the brute
arm as `max_difference_brute`). The answer can be
negative, and is always odd when a valid substring
exists (odd minus even). Outside the guarantee, when
no valid substring exists -- every digit once, a
single repeated digit, the empty string, `k` past
the length -- all three arms answer `-1000000000`,
below any real answer; the solution arm also treats
`k < 1` as 1, since substrings are nonempty.

Only five digits occur, so there are just 20 ordered
pairs `(a, b)`, `a != b`, and each arm works pair by
pair or substring by substring over that small
alphabet. The trap is the absent character: a
frequency table holds 0 for it, 0 is even, and
letting it serve as `b` would inflate every answer
to the largest odd frequency. Each arm excludes it
in its own way -- the star records a left prefix
state only while the window still holds at least
two `b`'s, the solution caps `freq[b]` at 2 in its
state and requires the cap to be reached, and the
brute checks `freq[b] > 0` outright.

## Approaches

| file | mechanism |
|---|---|
| `maximum_difference_between_even_and_odd_frequency_ii.kara` ★ | per ordered pair, one scan with a sliding left edge: while the window `[left + 1, r]` has length at least `k` and at least two `b`'s, the prefix state at `left` (parities of the `a`/`b` counts and the prefix difference `count_a - count_b`) is recorded in a four-entry table keeping the minimum difference per parity pair, and `left` advances -- recorded states stay eligible for all later `r`, since the substring only grows. The best substring ending at `r` pairs the current prefix with the recorded state of opposite `a`-parity and equal `b`-parity. `O(20 * n)` time, `O(1)` beyond the digit vector |
| `maximum_difference_between_even_and_odd_frequency_ii_solution.kara` | the Solution template's arm: a finite-state DP per ordered pair. Substrings ending at the current position are summarized by (parity of `freq[a]`, parity of `freq[b]`, `freq[b]` capped at 2) -- 12 states holding the best difference each -- extended or restarted per character. Length at least `k` is enforced by lagging: a substring ending at `r` splits into a possibly empty part ending at `r - k` (its dp snapshot, kept for every position) plus the fixed length-`k` suffix ending at `r`, and combinations with odd total `a`-parity, even total `b`-parity and capped `b` count 2 compete. `O(20 * n * 12)` time, `O(n * 12)` snapshots per pair |
| `maximum_difference_between_even_and_odd_frequency_ii_brute.kara` | the statement literally: every substring of length at least `k` is enumerated with an incremental five-entry frequency table, and every ordered pair with `freq[a]` odd and `freq[b]` even and positive contributes. No prefixes, no parity states. `O(n^2 * 20)`, only feasible at the harness's sizes |
| `differential.kara` | the three arms against a literal oracle (below), nine more properties, and fixed example / edge / no-valid-substring cases |

Idiomatic probing notes. The star arm as written --
digits via
`s.bytes().iter().map(|b| (b - 48) as i64).collect()`
into a `Vec[i64]`, a fixed
`Array[i64, 4]` parity table indexed by a computed
`i64`, and the opposite-parity index
`((cur_a % 2) ^ 1) * 2 + cur_b % 2` -- checks and
runs as written, as do the solution arm's
`Vec.filled((n + 1) * 12, -INF)` snapshot table and
the brute arm's `Array[i64, 5]` frequency table
indexed by a digit. One diagnostic did surface while
probing the digit conversion: writing the map
without the widening cast,
`s.bytes().iter().map(|b| b - 48).collect()` into a
`Vec[i64]`, is rejected with
``error[E0200]: trait bound `C: FromIterator[u8]` is
not satisfied; `Vec[i64]` implements
`FromIterator[i64]`, not `FromIterator[u8]`;
`collect` does not convert its items: widen each in
the `map`, `(b - 48) as i64` `` -- the diagnostic
names the fix, which is the spelling used in every
arm. No other feature gap found; nothing here needs
a ledger row. `karac fmt` is applied to all five
`.kara` files.

All three arms print the same 3 lines: the three
examples above plus both at `k = length`
(`"12233"`, 5 and `"1122211"`, 7), a long odd run
against a pair (`"1111122"`, 2), a spanning optimum
(`"111112222111111"`, 4, where the whole string's
eleven `1`s against four `2`s give 7), alternating
digits (`"01010"`, 3), `"4444400"` with `k = 3`,
`"0011"` with `k = 2`, `k = 1` (`"122"`), and the
no-valid-substring cases (`"01234"` with `k = 1`,
`"000"` with `k = 3`, the empty string, and `"110"`
with `k = 4` past its length); a big case of
`"111111100223344"` repeated 16 times, length 240,
`k = 50`, whose best substring spans many repeats;
and 2000 random cases from the LCG (length 3..14
over digits `'0'`..`'4'`, `k` in `1..length`, some
with no valid substring, folding in the sentinel).
The checksum folds each answer in as
`check = ((check * 131 + got) % 1000000007 +
1000000007) % 1000000007`, normalized because
answers can be negative, as in kata 3442.

```
-1 1 -1 -1 -1 3 7 1 3 -1 -1 -1000000000 -1000000000 -1000000000 -1000000000
big case: length 240, answer 81
2000 random cases: checksum 431726273
```

`maximum_difference_between_even_and_odd_frequency_ii.py`
mirrors the ★ arm (20 ordered pairs, sliding left
edge, four-entry parity table) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle that shares no prefix or state
machinery with them: for every substring of length
at least `k` it recounts the frequencies from
scratch by walking the substring's characters, then
tries every ordered pair with `freq[a]` odd and
`freq[b]` even and positive. So the star's sliding
parity table and the solution's lagged finite-state
DP are both checked against the definition, while
the brute arm's incremental frequency table checks
the oracle's recounts. 1500 random cases from the
LCG (length 3..12 over digits `'0'`..`'4'`, `k` in
`1..length`), plus the fixed example, edge and
no-valid-substring cases on all three arms and the
oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | shape: a real answer is odd and within `[-n, n]`; the only other outcome is the sentinel |
| P3 | reversing the string changes nothing |
| P4 | raising `k` never raises the answer |
| P5 | appending a pair `"00"` never lowers the answer |
| P6 | relabeling digits `d -> (d + 1) % 5` changes nothing |
| P7 | the whole string's best pair is a lower bound |
| P8 | the arms agree |
| P9 | at `k = n` only the whole string counts; past `n`, the sentinel |
| P10 | the answer dominates both halves' answers at the same `k` |

All 22,560 checks pass: `1500 cases: checksum
946660949, 22560 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, normalized
as in the harness.

## Benchmarks

The bench runs the ★ arm on 12 cases from the LCG,
each of length 18000..22000 over digits `'0'`..`'4'`
with `k` in 100..5099, folding each answer into the
checksum. Every implementation prints
`12 queries: checksum 226860781`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average
about 0.7--0.8 with sibling katas running, so the
medians are soft), one warmup run then medians of 5
runs (Python median of 3): Kara 83 ms, Rust 46 ms,
C 41 ms, Python 2.76 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
