# 1933. Check If String Is Decomposable Into Value-Equal Substrings

Given a digit string `s`, return `true` if it can be decomposed
into value-equal substrings (every character in a substring the
same) such that exactly one substring has length 2 and every other
substring has length 3.

```
s = "000111000"    ->  false
s = "00011111222"  ->  true
s = "011100022233" ->  false
```

**Constraints:** `s` consists of digits. The harness big line uses
a run-structured string of at least 100000 chars; the brute arm's
partition recursion keeps its random cases to 1 to 8 runs of length
1 to 7.

Each arm is `fn is_decomposable(s: String) -> bool` (the solution
arm as `Solution.is_decomposable`, taking `own String`; the brute
arm as `is_decomposable_brute`). A maximal run of one digit of
length `L` can only be split into pieces of length 2 and 3 when
`L % 3` is 0 (all 3s) or 2 (one 2, the rest 3s); `L % 3 == 1` is
impossible. So the string decomposes with exactly one length-2
piece iff no run is 1 mod 3 and exactly one run is 2 mod 3.

## Approaches

| file | mechanism |
|---|---|
| `is_decomposable.kara` ★ | run-length index scan over the bytes, counting runs 2 mod 3 and flagging any run 1 mod 3. O(n) |
| `is_decomposable_solution.kara` | the Solution template's arm: an iterator state machine, `chars().scan(...)` carrying (previous digit, current run length, runs 2 mod 3 so far, saw a run 1 mod 3), flushed at the last state. O(n) |
| `is_decomposable_brute.kara` | partition literally by recursion on the suffix -- take a value-equal piece of length 2 (once) or 3 -- succeeding on the empty suffix with the length-2 piece used. Exponential in the worst case |
| `differential.kara` | the three arms against an iterative partition-DP oracle, five more properties |

One language gap shaped the solution arm: there is no
`group_by`/`chunk_by` to hand over the runs directly -- both are
`E0236` ("no method ... on type 'StrChars'") on `s.chars()`, and
`chunk_by` is likewise `E0236` on `VecIter` (all three probed with
`karac check`). The `scan` closure therefore tracks the run
boundaries by hand in its state, returning
`Option[(state, out)]` per character as `scan` requires.

The star and solution arms print the same 3 lines: LeetCode's
three examples plus `"11"`, `"111"`, `"11111"`, `"1111"`, `"1"`,
`"11111111"`, `"11222"` and `"1122"` (`false true false true false
true false false true true false`); a run-structured big string
(run lengths drawn from [2, 3, 5, 6, 8, 9], digits cycling 0..9
and incrementing each run so runs never merge, until at least
100000 chars) (`big string: 100007 chars, false`); and 2000 random
run-structured cases of 1 to 8 runs of length 1 to 7 with each
run's digit drawn independently (`2000 random cases: 160
decomposable, checksum 902389926`). `is_decomposable.py` mirrors
the ★ arm, and its output is byte-identical. The brute arm prints
the same first line, then 2000 small random cases from the same
generation recipe (`2000 small random cases: 164 decomposable,
checksum 113801655`), since its partition recursion cannot take
the big line.

## Differential

`differential.kara` holds copies of the three arms and an
iterative partition-DP oracle over suffixes (whether the suffix
can be partitioned with the length-2 piece used or still to come,
filled back to front). 1500 random run-structured cases of 1 to 8
runs of length 1 to 7, each run's digit drawn independently.

| | property |
|---|---|
| P1 | the three arms equal the partition-DP oracle |
| P2 | reversing the string changes nothing |
| P3 | a true answer implies the length is 2 mod 3 |
| P4 | a true answer implies exactly one run 2 mod 3 and none 1 mod 3 |
| P5 | appending a fresh length-3 run (a digit different from the last) preserves the answer |
| P6 | the arms agree |

All 13,500 checks pass: `1500 cases: checksum 983488691, 13500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of run-structured strings
of at least 50000 chars from the LCG: each round's first run is
2 mod 3 (length 2, 5 or 8) when a drawn flag is set and 0 mod 3
(3, 6 or 9) otherwise, every later run is 0 mod 3, and digits
cycle 0..9 so runs never merge -- so the answer is exactly the
flag and the checksum varies from round to round. Every
implementation prints `200 rounds of 50000-char strings: checksum
241902806`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.9
at the start and 1.9 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 64 ms, Rust 61 ms (62 ms with overflow checks on), C
39 ms, and Python 2.48 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
