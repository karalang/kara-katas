# 3630. Total Characters in String
After Transformations II

You are given a string `s` consisting of
lowercase English letters, an integer `t`
representing the number of
transformations to perform, and an array
`nums` of size 26. In one transformation,
every character in `s` is replaced
according to the following rules: replace
`s[i]` with the next `nums[s[i] - 'a']`
consecutive characters in the alphabet.
For example, if `s[i] = 'a'` and
`nums[0] = 3`, the character `'a'`
transforms into `"bcd"`. The
transformation wraps around the alphabet
if it exceeds `'z'`: if `s[i] = 'y'` and
`nums[24] = 3`, the character `'y'`
transforms into `"zab"`. Return the
length of the resulting string after
exactly `t` transformations, modulo
`10^9 + 7`.

```
s = "abcyy", t = 2,
nums = [1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,1,1,1,2]
  = 7
s = "azbk", t = 1,
nums = [2,2,2,2,2,2,2,2,2,2,2,2,2,
        2,2,2,2,2,2,2,2,2,2,2,2,2]
  = 8
```

In the first example the first
transformation turns `"abcyy"` into
`"bcdzz"` and the second turns that into
`"cdeabab"`, of length 7. In the second,
each of the four letters becomes two
(`'a'` to `"bc"`, `'z'` to `"ab"`, `'b'`
to `"cd"`, `'k'` to `"lm"`), giving
length 8.

**Constraints:** `1 <= s.length <=
10^5`, `s` consists only of lowercase
English letters, `1 <= t <= 10^9`,
`nums.length == 26`, `1 <= nums[i] <=
25`. Each arm is `fn
length_after_transformations(s: ref
String, t: i64, nums: ref Vec[i64]) ->
i64` (the solution arm as
`Solution.length_after_transformations`;
the brute arm as
`length_after_transformations_brute`).
The empty string and `t = 0` are outside
the constraints but answer 0 and
`s.len()` in every arm, as the harness
checks.

## Approaches

Only letter counts matter, because what
a character becomes depends only on the
character itself. Writing `cnt[c]` for
the number of copies of letter `c`
present, one transformation spreads each
count over the next `nums[c]` letters,
so the count vector evolves by a fixed
linear map `cnt' = cnt * M`, where the
26 by 26 matrix `M` has `M[c][d] = 1`
when `d` is one of the next `nums[c]`
letters after `c`. The star arm raises
that matrix to the `t`-th power by
binary exponentiation -- squaring the
base while multiplying it into the
result whenever a bit of `t` is set --
and answers with the letter counts of
`s` dotted with the row sums of `M^t`.
The multiplication runs in `i, j, k`
order and skips zero entries of the left
factor, so the early powers, whose rows
are still sparse, stay cheap. The
Solution arm instead precomputes
doubling tables `up[k][c][d]`, the
number of copies of `d` that one `c` has
become after `2^k` transformations,
composing each table with itself, and
then carries the letter counts of `s`
through the tables for the set bits of
`t` in increasing order. The brute arm
is the literal definition: the string is
built character by character, `t` times
over, each character replaced by the
next `nums[c]` alphabet entries wrapping
modulo 26, and the answer is its length
modulo `10^9 + 7`. The differential
checks all three against an independent
oracle that carries the 26 letter counts
forward one transformation at a time,
spreading each count over the next
`nums[c]` letters for exactly `t` steps
-- no matrix, no doubling tables, no
literal string. In the star and Solution
arms every entry is kept modulo
`1000000007`; a product of two entries
is below `1.000000012 * 10^18`, so eight
such products accumulate inside `i64`
before a row is reduced again, keeping
the inner loops free of divisions, and a
letter count of at most `10^5` times a
row sum below the modulus fits easily.

| file | mechanism |
|---|---|
| `length_after_transformations.kara` ★ | binary exponentiation of the 26 by 26 transition matrix `M` (zero-skipping `i, j, k` multiplication, rows reduced after every eight accumulated products), answer from the letter counts of `s` and the row sums of `M^t`; `O(26^3 * log t)` time, `O(26^2)` extra space |
| `length_after_transformations_solution.kara` | the Solution template's arm: doubling tables `up[k][c][d]` for `2^k` transformations composed from the previous table, then the letter counts of `s` carried through the tables for the set bits of `t`; `O(26^3 * log t)` time, `O(26^2 * log t)` extra space |
| `length_after_transformations_brute.kara` | literal definition: the string is built character by character for each of the `t` transformations, every character replaced by the next `nums[c]` letters wrapping modulo 26; time and space proportional to the literal string length, hopeless at the constraints |
| `differential.kara` | the three arms against an independent oracle (letter counts carried forward one transformation at a time -- no matrix, no doubling tables, no literal string), twenty-four properties in all, plus the structured harness cases, the 216 constructed big cases, an exhaustive sweep of every string over `a`, `b`, `y`, `z` of length at most 2 against `t` in 0..3 and six `nums` patterns, and constraint-scale cases (star and Solution only, against closed forms and values fixed in advance) |

Idiomatic probing notes. Counting
letters with `c as i64 - 'a' as i64` over
`s.chars()`, `Vec.filled(26, 0)` rows
pushed into a `Vec[Vec[i64]]` matrix
with indexed assignment, bit tests and
shifts on the exponent, harness cases
held in parallel `Vec[String]` /
`Vec[i64]` / `Vec[Vec[i64]]` arrays
indexed in step and passed straight to
the `ref` parameters, a triple-nested
`Vec[Vec[Vec[i64]]]` of doubling tables
built by pushing composed tables and
read back as `up[level - 1][c][e]`,
testing bits of `t` with `(t / span) %
2` while `span` doubles, a `Vec[char]`
alphabet literal indexed by `(idx + j) %
26` with the current string iterated by
reference and `*c` dereferenced, string
concatenation `s + "a"` and `s + s` in
the differential, and a `random_case`
helper filling `mut ref String` / `mut
ref i64` / `mut ref Vec[i64]` out
parameters were all probed with `karac
check` and runs and work as written. No
gaps (classification: none).

All three arms print the same 3 lines.
The first line is the answers of the two
examples above (7, 8) plus extras, in
order: the empty string, `t = 0`, a lone
`"a"` under all-1 `nums`, `"z"` once and
twice under the example `nums`, `"a"`
three times under all-2 `nums`, `"az"`
once under all-25 `nums`, `"abc"` once
under the ramp `nums` 1, 2, ..., 25, 1,
`"y"` once under all-3 `nums`, `"z"`
twice under all-25 `nums`, `"hello"`
four times under all-1 `nums`, `"a"`
five times under the alternating 1, 3
`nums`, `"zzza"` three times under the
example `nums`, `"azbk"` four times
under the alternating `nums`, `"q"` six
times under all-2 `nums`, the whole
alphabet once under the ramp `nums`, and
`"mnop"` twice under all-3 `nums`: `7 8
0 1 1 2 2 8 50 6 3 625 5 21 7 64 64 326
36`; a big case folding the answers over
six strings (`"a"`, `"z"`, `"az"`,
`"abcyy"`, `"zzza"`, `"bk"`), `t` in
0..5 and six `nums` patterns (all 1, all
2, all 3, the example `nums`, the
alternating 1, 3 `nums` and the cycling
1, 2, 3 `nums`), 216 cases in all (`big
case: checksum 768228612`); and 1000
random cases from the LCG (seed `3630`:
length uniform in 0..6, each character a
uniform lowercase letter, `t` uniform in
0..6, each `nums` entry uniform in 1..3)
(`1000 random cases: checksum
803234876`). Every checksum folds an
answer as `check = (check * 131 + got) %
1000000007`; answers are already below
the modulus. `length_after_transformations.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it carries the 26 letter counts
forward one transformation at a time,
spreading each count over the next
`nums[c]` letters exactly as the
statement describes, for exactly `t`
steps -- no matrix, no doubling tables,
no literal string. Cases are 1000 random
cases from the LCG (seed `3630`, the
same generation as the harness), the 216
constructed big cases, the structured
harness cases, an exhaustive sweep of
every string over `"a"`, `"b"`, `"y"`,
`"z"` of length at most 2 (21 strings)
against `t` in 0..3 and six `nums`
patterns (all 1, all 2, all 25, the
example `nums`, the ramp `nums` and the
alternating 1, 3 `nums`; 504 cases), and
constraint-scale cases where only the
star and Solution arms run: 100000
letters under all-1 `nums` keeping their
length at `t = 10^9`, under all-2 and
all-25 `nums` answering `100000 *
2^(10^9)` and `100000 * 25^(10^9)`
modulo `1000000007` (`500001566` and
`714227205`), and the example, ramp and
alternating patterns at `t` near `10^9`
answering `806404081`, `961420869` and
`750000005` (the brute arm would build a
string of length `25^(10^9)` there and
the oracle would take `10^9` steps).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 7 and 8, on the star arm |
| P6 | the answer is a residue modulo `1000000007` |
| P7 | zero transformations leave the length unchanged |
| P8 | one transformation gains exactly `nums[c]` per letter |
| P9 | appending a letter adds that letter's own contribution |
| P10 | doubling the string doubles the answer |
| P11 | reversing the string changes nothing |
| P12 | all-1 `nums` keep the length even at `t = 10^9` |
| P13 | all-`k` `nums` multiply the length by `k^t`, for `k = 2` and `k = 3` |
| P14 | one more transformation cannot shrink the answer on these small cases |
| P15 | the answer lies between the starting length and that length times `3^t` |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | the 216 constructed big cases, all arms against the oracle, folding to the harness big checksum |
| P18 | exhaustive: every string over `a`, `b`, `y`, `z` of length at most 2, `t` in 0..3, six `nums` patterns, all three arms against the oracle |
| P19 | constraint scale: 100000 letters under all-1, all-2 and all-25 `nums` at `t = 10^9` against their closed forms, and the example, ramp and alternating patterns at `t` near `10^9` at their fixed values (star and Solution only) |
| P20 | each generated case is in the valid domain: length at most 6, `t` at most 6, `nums` entries in 1..3 |
| P21 | the star arm is deterministic |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | zero, positive, above-one and above-a-hundred answers all actually occur among the random cases |
| P24 | rotating every letter of `s` by one place and rotating `nums` the same way changes nothing |

All 18,224 checks pass: `1000 cases:
checksum 803234876, 18224 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 6 queries,
each a 100000-character lowercase string
(the constraint ceiling) with a `nums`
array whose entries are uniform in 1..25
and a `t` just below `10^9` (the
constraint ceiling), all generated in the
loop from the LCG seeded `3630` (`state
= (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across queries. Per query the
draws are the 100000 characters (`'a'` +
draw `% 26`), then the 26 `nums` entries
(`1` + draw `% 25`), then `t`
(`1000000000` - draw `% 1000000`), so
every query runs the full binary
exponentiation at about thirty matrix
multiplications. Generation is inside
the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + got) %
1000000007`. Every implementation prints
`6 cases: checksum 761734312`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`cc
-O2` and `clang -O3`) and the Python
mirror. The Kara bench binary is built
and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5,
Python median of 3; KARAC_AUTO_PAR=0;
VM load ~1.3-1.7, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 12 ms |
| Rust (`rustc -O`) | 7 ms |
| Rust (`rustc -O`, overflow-checks) | 10 ms |
| C (`clang -O3`) | 6 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.74 s |
