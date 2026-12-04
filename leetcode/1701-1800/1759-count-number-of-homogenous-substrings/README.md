# 1759. Count Number of Homogenous Substrings

Given a string `s`, return the number of homogenous substrings of `s`.
Since the answer may be too large, return it modulo `10^9 + 7`. A string
is homogenous if all the characters of the string are the same. A
substring is a contiguous sequence of characters within a string.

```
s = "abbcccaa"  ->  13
s = "xy"        ->  2
s = "zzzzz"     ->  15
```

**Constraints:** `1 <= s.length <= 10^5` and `s` consists of lowercase
letters.

The arms are `fn count_homogenous(s: String) -> i32`.

## Approaches

A homogenous substring lies inside one run of a letter, and a run of
length `L` holds `L * (L + 1) / 2` of them, one ending at each of its
letters for each length up to that letter's place in the run.

| file | mechanism |
|---|---|
| `count_homogenous.kara` ★ | one pass over the bytes keeping the length of the run so far, each letter adding that length to the count. O(n) |
| `count_homogenous_runs.kara` | the runs found first as `(start, end)` pairs, then each run's `L * (L + 1) / 2` added. O(n) |
| `count_homogenous_chars.kara` | the characters walked with `chars()`, the last one kept as an `Option[char]`, and each run's count added when it ends. O(n) |
| `count_homogenous_windows.kara` | each pair of neighbours from `windows(2)` extends the run or starts one, folded together with the count. O(n) |
| `count_homogenous_solution.kara` | a Rust solution as LeetCode's Rust users write it (`s.as_bytes()`, a `const MOD` inside the function), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`13 2
15`); four edges, one letter, two runs of a letter apart, every letter
different, and a run at each end (`1 7 10 13`); the constraints' most,
100000 of one letter, whose count passes the modulus, alternating, long
runs and short runs (`100000 letters: 49965 100000 8906770 214686`); and
3000 random strings of 1 to 30 letters (`3000 random strings: checksum
970326213`). `count_homogenous.py` mirrors the ★ arm, and its output is
byte-identical. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, runs and chars arms check clean as first written.
The windows arm was first written with Rust's
`bytes.windows(2).fold(..)`, and `karac fix` added the `.into_iter()` in
1 fix. Before it, check also printed "tuple pattern used but type is
`?T0`" at the closure's `|(count, run), pair|`, ahead of the advice: a
tuple pattern in a closure parameter that nothing had typed yet was
refused, so `let add = |(a, b)| a + b; add((1, 2))` failed too, though
design.md § Closures allows it (B-2026-12-04-52, fixed at kara 5edffa5648). The Rust
solution takes one round of 4 fixes by `karac fix`'s count, and its diff
is: `struct Solution;` to `struct Solution {}`, `s.as_bytes()` to
`s.bytes()`, `&&` to `and`, and `Solution::` to `Solution.`. The
harness's `char.from_u32(..).unwrap()` became
`char.try_from(..).ok().unwrap()` in 1 fix. Every arm's output matches
on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every substring, each start and end, kept when all its
letters are its first. LeetCode's examples, the edges, and 1993 random
strings of 1 to 12 letters from the first 1 to 4 of the alphabet, each
letter a repeat with a chance drawn for the string. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the string reversed counts the same |
| P3 | each letter moved one on, `z` to `a`, counts the same |
| P4 | at least one for each letter, and no more than the substrings there are |
| P5 | the last letter once more adds one more than the length of the last run |
| P6 | the ★ arm's answer |

All 60,000 checks pass on every arm: `2000 cases: checksum 418307165,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, reading every
substring, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a new run counted from 0 | P1 2000, P4 879, P5 2000, P6 8000 |
| M2 | ★: each letter compared with the first letter, not the one before | P1 779, P2 757, P5 952, P6 3116 |
| M3 | runs: a run of L counted L * (L - 1) / 2 | P1 2000, P4 879, P5 2000, P6 2000 |
| M4 | runs: the last run never pushed | P1 2000, P2 676, P4 1396, P5 2000, P6 2000 |
| M5 | chars: a new run counted from 0 | P1 2000, P4 879, P5 2000, P6 2000 |
| M6 | chars: the last run never added | P1 2000, P2 676, P4 1396, P5 2000, P6 2000 |
| M7 | windows: the first letter not counted | P1 2000, P4 260, P6 2000 |
| M8 | windows: a new run continuing the old one's length | P1 754, P2 803, P5 754, P6 754 |
| M9 | solution: a new run counted from 0 | P1 2000, P4 879, P5 2000, P6 2000 |
| M10 | solution: the second letter never extending the first's run | P1 1369, P2 676, P5 1048, P6 1369 |

## Benchmarks

The bench builds 1000 strings of 1 to 100000 letters once, each with its
own chance that a letter repeats the one before, and makes 6000 calls of
the ★ arm, each on a string chosen from the checksum so far, about 300
million letters in all. Every implementation prints `6000 calls over
1000 strings: checksum 872307969`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 1.54 s against Rust's 1.58 s (1.75 s with overflow checks on), C's 1.60 s and Go's 2.11 s; Python takes 38.2 s.
