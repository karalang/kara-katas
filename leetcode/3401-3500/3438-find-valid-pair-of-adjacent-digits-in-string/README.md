# 3438. Find Valid Pair of Adjacent Digits in String

Given a string `s` consisting only of digits, a valid
pair is two adjacent digits in `s` such that the first
digit is not equal to the second, and each digit in the
pair appears in `s` exactly as many times as its numeric
value. Return the first valid pair found when traversing
`s` from left to right, or the empty string if no valid
pair exists.

```
s = "2523533" -> "23"
s = "221"     -> "21"
s = "22"      -> ""
```

In the first example `2` appears twice and `3` appears
three times, and `"23"` is the first adjacent pair of
such digits. In the second, `2` appears twice and `1`
once. In the third the only pair has equal digits (and
`2` appearing twice does not help it).

**Constraints:** `2 <= s.length <= 100`; `s` consists
only of digits from `'1'` to `'9'`. Each arm is
`fn find_valid_pair(s: String) -> String` (the solution
arm as `Solution.find_valid_pair`; the brute arm as
`find_valid_pair_brute`). The empty string and a single
digit (outside the constraints) answer `""` on all three
arms, since there is no adjacent pair; a `'0'` would
never be part of a valid pair either, as a digit present
in `s` occurs at least once, not zero times.

Whether a digit can take part in a valid pair depends on
the whole string, not on its neighbours: call a digit
good when its total count in `s` equals its value. There
are only nine digits, so the good set is settled by one
counting pass, after which the answer is the first
adjacent pair of different good digits. The three arms
differ in how they count and how they walk the pairs: a
frequency array probed through `windows(2)`, a
`Map[char, i64]` probed while carrying the previous
character through `chars().enumerate()`, or no table at
all, recounting both digits for every pair.

## Approaches

| file | mechanism |
|---|---|
| `find_valid_pair_of_adjacent_digits_in_string.kara` ★ | count once into a fixed frequency array `[0; 10]` indexed by digit value, then `bytes.windows(2).iter().find(...)` takes the first adjacent pair whose digits differ and whose array entries equal the digits; the pair is turned back into a string with `String.from_utf8(pair.to_vec())`. O(n) time, O(1) extra space |
| `find_valid_pair_of_adjacent_digits_in_string_solution.kara` | the Solution template's arm: counts in a `Map[char, i64]` keyed by the digit character, built with `*counts.entry(c).or_insert(0) += 1`, then a `chars().enumerate()` scan carrying the previous character, probing the map with `counts.get(c).unwrap_or(0)` and assembling the answer by pushing both characters. Only digits that occur get an entry. O(n) average time |
| `find_valid_pair_of_adjacent_digits_in_string_brute.kara` | the statement literally: for each adjacent pair, left to right, recount both digits from scratch with `chars.iter().filter(\|c\| c == a).count()` and return the first pair whose digits differ and whose recounts equal the digits. No table is kept between pairs, so O(n^2) |
| `differential.kara` | the three arms against a candidate-pair oracle (below), ten more properties, and the three examples on every arm and the oracle |

Idiomatic probing notes. The star arm as written --
`let mut freq = [0; 10];` indexed by `b - 48` (the `u8`
byte widening to the index), and
`bytes.windows(2).iter().find(|pair| ...)` with the
closure capturing `freq` by reference and indexing the
window slice -- checks and runs as written, as do
`String.from_utf8(pair.to_vec()).unwrap()` and the
oracle's `bytes[i..i + 2].to_vec()`. The solution arm's
entry API (`*counts.entry(c).or_insert(0) += 1`),
`counts.get(prev).unwrap_or(0)`, `prev as i64 - 48`, and
pushing `char`s onto a `String` all work as written, as
does the brute arm's `filter(...).count()` recount. One
ownership diagnostic did surface, in the harness rather
than an arm: `fn show(ans: String) -> String` returning
`ans` in one branch is rejected with
`error[E0200]: cannot give away parameter 'ans': a bare
parameter borrows (core-semantics §4.1), and an owned
'String' is wanted here. Take it by value with
'ans: own String', or hand on a copy with '.clone()'`
-- so `show` takes `ans: own String`, the spelling the
diagnostic itself offers. No other feature gap found;
nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `""`, `"1"`, `"12"` (the `2` occurs once, not
twice), `"122"`, `"212"`, `"44441"` (the valid pair is
the last one), `"123"` (every digit occurs once, so only
`1` is good and it has no good neighbour), `"122333"`,
`"321123"` (every digit occurs twice, so only `2` is
good), `"111222333"` (only `3` is good, and its
neighbours are `2`s), `"2332"` and `"1221"`, with the
empty answer shown as `[]` and cases joined by ` | `; a
big case at the constraint-maximum length 100 -- ninety
`'8'`s (count 90, never good), nine `'9'`s and a `'1'`,
so the only valid pair is the last one; and 2000 random
cases from the LCG (2..20 digits over `'1'..='m'` with
`m` in 1..5, small enough that counts land in the range
where a digit can be good, so valid pairs occur often).
The checksum folds each answer in as its two-digit value
(`0` for the empty answer):
`check = (check * 131 + got) % 1000000007`.

```
23 | 21 | [] | [] | [] | [] | 12 | 21 | 41 | [] | 12 | [] | [] | [] | []
big case: length 100, answer 91
2000 random cases: checksum 136174373
```

`find_valid_pair_of_adjacent_digits_in_string.py`
mirrors the ★ arm (frequency table, adjacent-pair scan)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
candidate-pair oracle: it enumerates pairs `(a, b)` by
digit value rather than by position, keeps the pairs
whose digits both occur exactly as many times as their
values (recounted from scratch per digit), and returns
the qualifying pair whose first adjacent occurrence in
`s` is earliest. No arm enumerates digit pairs: the star
and the solution scan positions against a count table,
and the brute recounts per position. 1500 random cases
from the LCG (2..20 digits over `'1'..='m'`, `m` in
1..5, the same generation as the harness), plus the
three examples on all three arms and the oracle before
the loop.

| | property |
|---|---|
| P1 | the three arms equal the candidate-pair oracle |
| P2 | shape: the answer is empty, or two different digits each occurring exactly as many times as its value |
| P3 | firstness: the first literally-valid pair (by recount) is the answer's first occurrence, and there is none exactly when the answer is empty |
| P4 | reversing the string preserves whether an answer exists, and the reversed string's answer consists of good digits in the original |
| P5 | a constant string answers `""` |
| P6 | the empty string and a single digit answer `""` |
| P7 | construction: `d` copies of digit `d` followed by a single `'1'` answers `"d1"` |
| P8 | appending ten `'9'`s (making `9` occur at least ten times, hence never good) preserves the answer unless it used a `9` |
| P9 | prepending ten `'9'`s likewise |
| P10 | the arms agree |
| P11 | a nonempty answer occurs adjacently in `s` |

All 24,012 checks pass: `1500 cases: checksum
575045401, 24012 checks over 3 arms: 0 failures`. The
checksum folds each oracle answer in as in the harness.

## Benchmarks

The bench runs the ★ arm on 200,000 cases from the LCG,
each 2..20 digits over `'1'..='m'` with `m` in 1..5 --
the harness generation scaled up, so valid pairs occur
often and the pair scan often stops early -- folding
each answer into the checksum as its two-digit value, or
`0` for the empty answer. Every implementation prints
`200000 random cases: checksum 736918505`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation, and at ~2.6 million LCG steps per run it
is a large share of the compiled times: the arm itself
is one counting pass and a short pair scan per string,
so the numbers mostly price the generator and the
per-case string allocation.

BENCHTAB

Measured by hand under the build lock (load average
about 1.4 at the start, with sibling katas benching on
the same VM, so the medians are soft), one warmup run
then medians of 5 runs (Python median of 3): Kara
79 ms, Rust 61 ms, C 70 ms, Python 2.02 s. The Go
mirror is written but untested -- no Go toolchain on
this machine.
