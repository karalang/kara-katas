# 2450. Number of Distinct Binary Strings After Applying Operations

You are given a **binary** string `s` and a positive integer
`k`. You can apply the following operation any number of
times: choose any substring of size `k` and **flip** all its
characters, turning `1`s into `0`s and `0`s into `1`s. Return
the number of **distinct** strings you can obtain, modulo
`10^9 + 7`. Constraints: `1 <= k <= s.length <= 10^5`,
`s[i]` is `0` or `1`.

```
s = "1001", k = 3   ->  4
s = "10110", k = 5  ->  2
```

In the first, flipping neither window, the window at index
0, the window at index 1, or both gives `"1001"`, `"0111"`,
`"1110"`, `"0000"` and nothing else. In the second the only
window is the whole string, so the string and its complement
`"01001"` are the two.

The characters of `s` do not matter at all -- only its
length `n` and `k`. There are `m = n - k + 1` windows, and
any sequence of operations flips each window an even or an
odd number of times, so a reachable string is determined by
a choice vector in `{0,1}^m`. Distinct choice vectors give
distinct strings: if two differ, look at the first window
start `i` where they differ -- no earlier window differs and
no later window covers position `i`, so the results differ
at `i`. Hence exactly `2^(n - k + 1)` strings are reachable,
returned modulo `10^9 + 7`. In particular `k = 1` reaches
all `2^n` strings and `k = n` reaches just the string and
its complement.

Each arm is
`fn count_distinct_strings(s: String, k: i64) -> i64` (the
solution arm as `Solution.count_distinct_strings`; the brute
arm as `count_distinct_strings_brute`).

## Approaches

| file | mechanism |
|---|---|
| `count_distinct_strings.kara` ★ | closed form: binary exponentiation of `2^(n - k + 1)` modulo `10^9 + 7`, reading only the length. O(log n) |
| `count_distinct_strings_solution.kara` | the Solution template's arm: left-to-right free-choice scan -- window `i` is the last window covering position `i`, so deciding it settles that character and doubles the count; the tail is forced. Linear doubling, O(n) |
| `count_distinct_strings_brute.kara` | the definition literally: BFS over all `2^n` strings (mask-encoded, visited table), edges flipping one length-`k` window, count reached. Exponential, harness keeps n <= 16 |
| `differential.kara` | the three arms against a choice-mask oracle (every subset of windows applied to a fresh copy of the bits, distinct results tabulated), seven more properties |

Probing notes: the known gap is modular exponentiation --
Kāra has `pow` (`2.pow(10)` is `1024`) but no modulus and it
overflows long before the exponents here, and there is no
`modpow`: `2.modpow(10, 1000000007)` fails with
`error[E0236]: no method 'modpow' on type 'i64'`, so the ★
arm hand-rolls binary exponentiation. Everything else
idiomatic works as written: `s.len()` and `s.bytes()`,
building a string from generated bits via a `Vec[u8]` map
collect and `String.from_utf8(bytes).unwrap()`, a
`(String, i64)` tuple return destructured at the call site,
`"0".repeat(n)` and `s + "0"` in the differential, `^`/`<<`
mask arithmetic for the brute arm's window flips, and a
`Vec[i64]` queue with a head index for its BFS. One limit is
the harness's own design rather than the language: the
brute arm searches `2^n` strings, so shown and random cases
keep `n <= 16` and never wrap the modulus; the wrap is
exercised by the bench, whose exponents run to `10^4`.

The three arms print the same 3 lines: the examples above
plus single bits, `k = 1` and `k = n` extremes, and longer
alternating strings up to `n = 16`
(`4 2 2 2 4 2 4 8 2 8 4 16 128 65536 2 4`); every binary
string of length 1..8 under every `k` in `1..n`
(`big sweep: 3586 combos, 173740 strings in all, checksum
332341211`); and 2000 random cases from the LCG (1..12 bits,
`k` uniform in `1..n`) (`2000 random cases: 232332 strings
in all, checksum 614191356`). Every checksum folds in the
answer via `(check * 131 + got) % 1000000007`.
`count_distinct_strings.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
choice-mask oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the choice-mask oracle |
| P2 | complementing every bit, or zeroing the string, changes nothing |
| P3 | `k = 1` gives `2^n`; `k = n` gives 2 |
| P4 | appending a character doubles the count |
| P5 | widening the window by one halves the count (2 at `k = n`) |
| P6 | reversing the string changes nothing |
| P7 | the count is an exact power of two, at least 2 |
| P8 | the arms agree |

All 19,500 checks pass: `1500 cases: checksum 146173203,
19500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random cases from the LCG
(1..10000 bits each, `k` uniform in `1..n`). Every
implementation prints `2000 random cases: checksum
380267332`.

BENCHTAB

Measured by hand under the build lock (load average about
4.3--5.1 from sibling kata work, with contention spikes in
individual runs; mins in parentheses), medians of 5 runs
after warmup: Kāra 23.2 ms (min 23.1 ms), Rust 23.0 ms
(min 22.5 ms; 23.6 ms with overflow checks on), C 30.1 ms
(min 26.9 ms; its string is a fixed stack buffer where the
others allocate per case), and Python 5238 ms (min 5200 ms,
median of 3 after warmup). The ★ arm itself only reads the
string's length and exponentiates, so these numbers are
almost entirely about generating ten million random bits
through the LCG and building the strings, not about the
count. The Go mirror is written but untested -- no Go
toolchain on this machine.
