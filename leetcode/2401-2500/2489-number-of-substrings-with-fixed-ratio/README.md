# 2489. Number of Substrings With Fixed Ratio

You are given a binary string `s` and two coprime positive
integers `num1` and `num2`. Return the number of non-empty
substrings of `s` in which the ratio of the count of `0`s
to the count of `1`s is exactly `num1 : num2`. Constraints:
`s` consists only of `0` and `1`; `num1` and `num2` are
coprime.

```
s = "0110011", num1 = 1, num2 = 2  ->  4
s = "10101",   num1 = 3, num2 = 1  ->  0
```

In the first, the ratio substrings are the `011` at index
0, the `110` at index 1, the `011` at index 4 and the
`110011` at index 1 (two zeros to four ones, the same
ratio at twice the size). In the second every substring
has at most two zeros, so none can hold three zeros to
one one. The order is the trap: `num1` counts zeros and
`num2` counts ones, so `"110"` at ratio `2 : 1` answers 0
while `"001"` answers 1. A substring of one kind only
never counts while both numbers are positive, so an
all-zeros or all-ones string answers 0, as does a single
bit. The empty string, outside the stated constraints,
answers 0 in all arms so the harnesses can exercise it,
and a non-coprime pair answers as its reduced ratio does
(`"0110011"` at `2 : 4` is again 4), since nothing in any
arm needs the pair reduced.

Cross-multiplying, a substring with `z` zeros and `o` ones
counts exactly when `z * num2 = o * num1`. Reading each
character as a step -- `+num2` for a `0`, `-num1` for a
`1` -- the left side minus the right is the substring's
total step, which is the difference of the prefix balances
at its two ends. So a substring counts exactly when those
two prefix balances are equal, and counting substrings
becomes counting equal pairs among the `n + 1` prefix
balances, the empty prefix included: each new balance
adds as many ratio substrings ending here as it has
occurred before.

Each arm is `fn fixed_ratio(s: String, num1: i64, num2:
i64) -> i64` (the solution arm as `Solution.fixed_ratio`;
the brute arm as `fixed_ratio_brute`).

## Approaches

| file | mechanism |
|---|---|
| `fixed_ratio.kara` ★ | prefix balance counted in a `Map`: `+num2` for a `0`, `-num1` for a `1`, the `Map` seeded with the empty prefix (`seen[0] = 1`); each balance adds its earlier occurrences, then `*seen.entry(balance).or_insert(0) += 1` records it. O(n) |
| `fixed_ratio_solution.kara` | the Solution template's arm: the scaled prefix balances as a `scan` closure over the bytes, `fold`ed into a `(Map, count)` pair seeded with `(Map.from([(0, 1)]), 0)`; each emitted balance adds its earlier occurrences before being recorded. O(n) |
| `fixed_ratio_brute.kara` | the definition literally: from each start extend the end, counting zeros and ones, and count the substring exactly when `zeros * num2 == ones * num1`. O(n^2), harness keeps n <= 12 |
| `differential.kara` | the three arms against a prefix-count oracle (every pair of prefixes, the substring between them cross-multiplied), seven more properties |

Probing notes: the counter increment is the one place the
idiomatic spellings split. `seen.get_or_insert(balance, 0)`
does not exist -- `error[E0236]: no method 'get_or_insert'
on type 'Map'` -- and the Python-style `seen[balance] += 1`
compiles but panics at runtime with `key not found` on a
balance not yet in the `Map`, so it cannot be the first
write. What does work, and what the ★ arm uses, is the
entry spelling `*seen.entry(balance).or_insert(0) += 1`;
the solution arm instead writes the count back explicitly,
`seen[balance] = seen.get(balance).unwrap_or(0) + 1`, as
in #2488. Everything else idiomatic works as written:
`s.bytes().iter()` with `b == b'0'`, the `scan` closure
capturing `num1` and `num2` and emitting
`Some((balance, balance))`, the `fold` over a `(Map[i64,
i64], i64)` pair with the accumulator named
`|(seen, count): own (Map[i64, i64], i64), balance|` and
the answer read back as `folded.1`, `Map.from([(0, 1)])`
for the seeded map, building a string from generated bits
via a `Vec[u8]` map collect and
`String.from_utf8(bytes).unwrap()`, a `(String, i64, i64)`
tuple return destructured at the call site, and
`"0".repeat(num1)` with `s + s` in the differential. No
silent workaround was needed anywhere; the only gaps are
the two counter spellings above, both with a working
entry form beside them.

The three arms print the same 3 lines: the examples above
plus the empty string, single bits, `01` and `10`, blocks
and alternating strings, the order trap `"110"` at `2 : 1`
beside `"001"`, a `2 : 3` pair at one and two multiples,
the non-coprime `2 : 4`, and ten zeros and a one at
`10 : 1`
(`4 0 0 0 0 1 1 2 4 1 0 1 1 3 3 25 4 1`); every binary
string of length 0..9 under every ratio of the five-pair
table `(1,1) (1,2) (2,1) (2,3) (3,2)` (`big sweep: 5115
combos, 15674 substrings in all, checksum 574658050`); and
2000 random cases from the LCG (1..12 bits, then a ratio
from the table) (`2000 random cases: 4992 substrings in
all, checksum 746955487`). Every checksum folds in the
answer via `(check * 131 + got) % 1000000007`.
`fixed_ratio.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
prefix-count oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the prefix-count oracle |
| P2 | the count is between 0 and every substring, and 0 when the string holds fewer zeros than `num1` or fewer ones than `num2` |
| P3 | reversing the string changes nothing |
| P4 | complementing every bit and swapping the ratio changes nothing |
| P5 | scaling the ratio by 3 changes nothing |
| P6 | doubling the string keeps both copies and adds at most the `n * n` substrings crossing the join |
| P7 | appending one exact ratio block (`num1` zeros, then `num2` ones) adds at least that block |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 286342580,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 400 random cases from the LCG
(1..10000 bits each, then a ratio from the five-pair
table). Every implementation prints `400 random cases:
checksum 563443663`.

BENCHTAB

Measured by hand under the build lock (load average about
2.5--2.8 from sibling kata work; mins in parentheses),
medians of 5 runs after warmup: Kara 91.1 ms (min 89.2
ms), Rust 72.0 ms (min 71.8 ms; 91.4 ms with overflow
checks on), C 18.2 ms (min 18.0 ms; its string is a fixed
buffer and its table a fixed open-addressing array cleared
per case, where the others allocate a map per case), and
Python 1321 ms (min 1221 ms). Generation is inside the
timed region for every implementation, so these numbers
are as much about building a 1.8M-bit workload through the
LCG as about the balance walk itself -- the overflow-
checked Rust landing on Kara's number is that generation
showing through. The Go mirror is written but untested --
no Go toolchain on this machine.
