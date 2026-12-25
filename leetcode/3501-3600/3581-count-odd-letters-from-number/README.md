# 3581. Count Odd Letters From Number

You are given an integer `n`. Spell each
digit of `n` in English (`zero`, `one`,
..., `nine`) and concatenate the words in
digit order. Return the number of distinct
letters that occur an odd number of times
in the resulting string.

```
n = 41 -> 5
n = 20 -> 5
```

In the first example, `41` spells
`fourone`: `o` occurs twice and `f`, `u`,
`r`, `n`, `e` occur once each, so 5
letters are odd. In the second, `20`
spells `twozero`: `o` occurs twice and
`t`, `w`, `z`, `e`, `r` occur once each,
again 5.

**Constraints:** `1 <= n <= 10^9`. Each arm
is `fn count_odd_letters(n: i64) -> i64`
(the solution arm as
`Solution.count_odd_letters`; the brute arm
as `count_odd_letters_brute`), keeping
LeetCode's own method name
(`countOddLetters`) for the question. The
arms also handle the out-of-constraint
`n = 0`, spelling it `zero` and answering
`4`.

## Approaches

Only the parity of each letter's count
matters, and parity is forgiving: a word
spelled twice cancels letter by letter, so
the answer depends only on which digits
occur an odd number of times, and the
order of the words is irrelevant. Only 15
letters ever appear in the ten words, and
sweeping all `2^10` digit-parity subsets
caps the answer at `13` (attained by
`98764320`) and shows `1` never occurs.
The three arms count that parity three
different ways. The star arm keeps one bit
per letter and toggles it for every
spelled letter, peeling digits off the
right since XOR does not care about order.
The Solution arm keeps the full count of
every letter in a map, reading the digits
left to right off the decimal spelling.
The brute arm builds the spelled string
literally and recounts each distinct
letter by rescanning it, so the
differential can check all three against
an independent digit-histogram oracle.

| file | mechanism |
|---|---|
| `count_odd_letters.kara` ★ | bitmask parity: peel digits right to left (`% 10`, `/ 10`), toggle bit `c - 'a'` for every letter of each digit's word (`mask ^= 1 << (c as i64 - 97)`), and answer `mask.count_ones()`; no string, no counts; `O(d)` words, `O(1)` space |
| `count_odd_letters_solution.kara` | the Solution template's arm: digits read left to right off `n.to_string()`, a `Map[char, i64]` holds the full count of every letter (`*counts.entry(c).or_insert(0) += 1` per letter), and the answer counts the map values that are odd; no parity bits, no spelled string; `O(d)` words |
| `count_odd_letters_brute.kara` | the statement literally: build the spelled string in digit order with `push_str`, collect its distinct letters in first-appearance order, then count each distinct letter by rescanning the whole string and keep it exactly when the rescan count is odd; no bits, no frequency table; `O(L^2)` for spelled length `L` |
| `differential.kara` | the three arms against an independent oracle (a digit histogram: count how often each digit `0..9` occurs, then for each letter `a..z` sum digit count times the letter's occurrences in that digit's word; no bits, no map, no spelled string), eighteen properties in all, an exhaustive sweep of `1..=999`, and every one of the 1024 digit-parity subsets |

Idiomatic probing notes. Char arithmetic
is the first gap: `c - 'a'` is rejected
with `error[E0208]: type 'char' does not
implement trait Sub`, so bit and digit
indices are spelled `c as i64 - 97` and
`dc as i64 - 48`; `c as i64 - 'a' as i64`
also works. The word table is a constant
`Array[Str, 10]`: both `const WORDS:
Vec[String]` and `Array[String, 10]` are
rejected as heap-typed constants
(`error[E_MODULE_BINDING_HEAP_TYPE]`),
whose message points at `Str` for constant
text. The star arm's `mask ^= 1 << k` and
`mask.count_ones()` work as written. For
the Solution arm's map, the natural Rust
entry spelling carries over:
`counts.entry(c).or_insert(0)` returns a
`mut ref i64` into the map, so the arm
increments it in place with
`*counts.entry(c).or_insert(0) += 1`. The
trap is binding it mutably first:
`let mut v = counts.entry(c).or_insert(0);
v += 1` copies the `i64` out, so the
increment never reaches the map (probed:
two `'o'`s through that pattern leave
`counts['o'] == 0`, and `*v` is then
rejected, `error[E0209]`, since `v` is a
plain `i64`); with a plain `let v = ...`
binding, `*v += 1` does update the map
(ledger row B-2026-12-24-8).
`counts.values()` and
`counts.contains_key(c)` work;
`counts.contains(c)` is rejected
(`error[E0236]: no method 'contains' on
type 'Map'`). For the brute arm's string,
`String.new()` with `push_str`, `chars()`
iteration, `n.to_string()`, and
`Vec[char].contains(c)` all work, but
`s.count('o')` is rejected
(`error[E0236]: no method 'count' on type
'String'`), `s.contains('o')` is rejected
because `contains` takes a `Str` pattern
(`error[E0200]`; `s.contains("o")` works),
and indexing `s[0]` is rejected
(`error[E0268]`), pointing at `char_at` or
`bytes()[i]`. The oracle's histogram uses
`Vec.filled(10, 0)`, which works; the
repeat literal `[0; 10]` as a `Vec` is
rejected (`error[E0200]`), pointing at
`Vec.filled`.

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (`5`, `5`) plus extras, in
order: `1` (`one`); `8` (`eight`, five
distinct letters); `9` (`nine`, the `n`
repeats); `10` (`onezero`); `11` and `22`
(the same word twice, answering `0`); `100`
(`onezerozero`); `101` (`onezeroone`);
`478` (`fourseveneight`, answering `12`);
`2024`; the digit permutations `123456789`
and `987654321`; `999999999` (nine copies
of `nine`); `1000000000` (the constraint
ceiling); and `500`: `5 5 3 5 2 3 0 0 3 4
12 4 6 6 2 3 4`; a big case folding the
answer for every `n` in `1..=20000` (`big
case: checksum 252771303`); and 1000 random
cases from the LCG (seed `3581`: each `n`
is `1 + (hi * 32768 + lo) % 1000000000`
from two draws, covering the full
constraint range `1..=10^9`) (`1000 random
cases: checksum 586436754`). Every checksum
folds each answer as `check = (check * 131
+ got % 1000000007) % 1000000007`.
`count_odd_letters.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no counting mechanism with
any arm: it histograms the digits, then
for each letter `a..z` multiplies each
digit's histogram count by that letter's
occurrences in the digit's word and sums,
keeping the letter exactly when the total
is odd -- no parity bits, no letter map,
no spelled string. Cases are 1000 random
cases from the LCG (seed `3581`, the same
generation as the harness), an exhaustive
sweep of every `n` in `1..=999`, every
digit-parity subset built as a number with
those digits in descending order (the
empty subset as `11`, the zero-only subset
as `0`), the structured harness cases,
single digits, powers of ten, and
repdigits, each checked on all three arms
where applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `5` and `5`, on the star arm |
| P6 | bounds: the answer lies in `0..=13` and is never `1` (asserted on the random cases and on every digit-parity subset, which between them cover every attainable answer) |
| P7 | the answer has the spelled length's parity and never exceeds the spelled length |
| P8 | permuting the digits into descending order preserves the answer (same digit multiset, zeros included) |
| P9 | reversing the digits preserves the answer whenever the units digit is nonzero (a trailing zero would become a dropped leading zero) |
| P10 | appending two zero digits preserves the answer (`zerozero` cancels) |
| P11 | appending any digit twice preserves the answer (its word spelled twice cancels) |
| P12 | concatenation XORs the parity masks: the joined answer has the parity of the sum of the parts and lies between their difference and their sum |
| P13 | the single-digit table `0..9` answers `4 3 3 3 4 4 3 3 5 2` |
| P14 | every power of ten up to `10^9` answers `3` (`one` plus cancelling `zero`s, or `onezero`) |
| P15 | a repdigit answers `0` for an even repeat count and the single-digit answer for an odd one |
| P16 | each generated case is in the valid domain: `n` in `1..=10^9` |
| P17 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P18 | every `n` in `1..=999`, every digit-parity subset, and the structured cases, all arms against the oracle |

All 24,129 checks pass: `1000 cases:
checksum 586436754, 24129 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 500000 values
generated in the loop from the LCG (seed
`3581`, continuing across values): each
`n` is `1 + (hi * 32768 + lo) %
1000000000` from two draws, covering the
full constraint range `1..=10^9`.
Generation is inside the timed region for
every implementation. The sink folds every
answer as `check = (check * 131 + got %
1000000007) % 1000000007`. Every
implementation prints `500000 values:
checksum 397255661`; that sink was verified
on the Kara bench source (via `karac
__mir-run`), the Rust mirror (`rustc -O`,
and the overflow-checks twin), the C
mirror (`clang -O3`) and the Python
mirror. The Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.4-1.7, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 89 ms, Rust 80 ms (84 ms overflow-
checks), C 86 ms, Python 3210 ms. Sinks
identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
