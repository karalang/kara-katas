# 3628. Maximum Number of
Subsequences After One Inserting

You are given a string `s` consisting of
uppercase English letters. You may
insert at most one uppercase English
letter at any position (including the
beginning or the end) of the string, or
not insert at all. Return the maximum
number of `"LCT"` subsequences that can
be obtained in the resulting string. A
subsequence is formed by deleting some
or no characters without changing the
order of the remaining characters. There
is no modulus on the answer.

```
"LMCT" = 2
"LCCT" = 4
"L" = 0
```

In the first example, inserting a `"C"`
after the `"L"` (or an `"L"` at the
front, or a `"T"` at the end) gives two
`"LCT"` subsequences. In the second, the
string already holds two, and one more
`"L"`, `"C"` or `"T"` in the right place
adds two more. In the third, no single
insertion can supply both a `"C"` and a
`"T"` after the `"L"`, so the answer
stays 0.

**Constraints:** `1 <= s.length <=
10^5`, `s` consists only of uppercase
English letters. Each arm is `fn
lct_subsequences(s: ref String) -> i64`
(the solution arm as
`Solution.lct_subsequences`; the brute
arm as `lct_subsequences_brute`). The
empty string is outside the constraints
but answers 0 in every arm, as the
harness checks.

## Approaches

Only the inserted letter's role matters,
because the subsequences already in `s`
are present whatever is inserted. An
inserted `"L"` is best placed at the
very front, where it pairs with every
`"CT"` pair in `s`; an inserted `"T"` is
best placed at the very end, where every
`"LC"` pair pairs with it; an inserted
`"C"` at some split gains `l * r`, the
`"L"`s before the split times the `"T"`s
after it, so its best split maximizes
that product; and any other inserted
letter gains nothing, which also covers
inserting nothing. The answer is
therefore the `"LCT"` count already in
`s` plus the largest of the `"CT"` pair
count, the `"LC"` pair count and the
best `l * r`. The star arm keeps all of
these as running tallies in one main
pass: `r` starts as the total number of
`"T"`s (counted first) and is
decremented as each `"T"` is consumed,
so at every split `l` and `r` are the
counts on either side, while a `"C"`
adds `l` to the `"LC"` tally and `r` to
the `"CT"` tally and a `"T"` adds the
`"LC"` tally to the completed triples.
The Solution arm instead tabulates
prefix counts of `"L"`s, `"LC"` pairs
and `"LCT"` triples and suffix counts of
`"T"`s and `"CT"` pairs, then evaluates
the explicit gain of each of the three
useful letters at every one of the `n +
1` insertion positions. The brute arm is
the literal definition: all 26 letters
are inserted at every position, the
augmented string is built each time, and
its `"LCT"` subsequences are counted by
the literal triple loop over index
triples -- inserting an irrelevant
letter reproduces the no-insertion
count, so the maximum over insertions is
the at-most-one answer. The differential
checks all three against an independent
oracle that searches over insertion
decisions interleaved with the scan,
carrying the running tallies as state
and returning the largest final triple
count over every path, sharing no
mechanism with any arm. In every arm `n
<= 10^5` keeps the pair tallies near
`2.5 * 10^9` and the triple count near
`3.7 * 10^13`, well inside `i64`;
answers can exceed the checksum modulus,
so checksums reduce the answer modulo
`10^9 + 7` before folding.

| file | mechanism |
|---|---|
| `lct_subsequences.kara` ★ | one main pass with `l` / `r` counts on either side of the current split plus running `LC`, `CT` and `LCT` tallies, recording the maximum `l * r`; answer is the triple count plus the largest of the three gains; `O(n)` time, `O(1)` extra space |
| `lct_subsequences_solution.kara` | the Solution template's arm: prefix arrays of `L`, `LC` and `LCT` counts and suffix arrays of `T` and `CT` counts, evaluating the explicit gain of an inserted `L`, `C` or `T` at every position; `O(n)` time and space |
| `lct_subsequences_brute.kara` | literal definition: all 26 letters inserted at each of the `n + 1` positions, each augmented string's `LCT` subsequences counted by the triple loop over index triples; `O(26 * n^4)` time, `O(n)` extra space |
| `differential.kara` | the three arms against an independent oracle (search over insertion decisions interleaved with the scan, running tallies as state -- no gain formula, no prefix/suffix tables, no augmented string, no triple loop), twenty-four properties in all, plus the structured harness cases, the 125 constructed block strings, an exhaustive sweep of every string over `L`, `C`, `T`, `A` of length at most 5, and constraint-scale cases (star and Solution only, against closed-form values) |

Idiomatic probing notes. Iterating
`s.chars()` and comparing each `char`
against `'L'`, `'C'` and `'T'`,
`Vec[String]` harness cases iterated by
reference and passed straight to the
`ref` parameter, collecting a
`Vec[char]` into a `String` with
`iter().map(|c| *c).collect()`,
`Vec.filled(n + 1, 0)` for the Solution
arm's five `i64` tables with indexed
assignment and a backward `while` loop,
a `Vec[char]` alphabet literal iterated
by reference with `*letter` dereferenced
on push, three nested index loops over
`aug[i]`, string concatenation of
`repeated(...)` blocks in the
differential, and the oracle's recursion
over `ref Vec[char]` parameters were all
probed with `karac check` and runs and
work as written. No gaps
(classification: none).

All three arms print the same 3 lines.
The first line is the answers of the
three examples above (2, 4, 0) plus
extras, in order: the empty string, a
lone `"C"`, a lone `"T"`, `"CT"`,
`"LC"`, `"LT"`, `"LCT"`, `"LLCT"`,
`"LCTT"`, `"LLLTTT"`, `"CCC"`, `"TLCT"`,
`"TLC"`, `"CTL"`, `"LLCCTT"` and
`"ABCLTXYZ"`: `2 4 0 0 0 0 1 1 1 2 4 4 9
0 2 1 1 12 1`; a big case folding the
answers of the 125 block strings `"L" *
a + "C" * b + "T" * c` with `a`, `b` and
`c` each in 0..4 (`big case: checksum
575506646`); and 1000 random cases from
the LCG (seed `3628`: length uniform in
0..8, each character drawn from the
eight slots `"LLCCTTAM"`, draw `% 8`)
(`1000 random cases: checksum
502711518`). Every checksum folds an
answer as `check = (check * 131 + got %
1000000007) % 1000000007`, reducing
`got` first because answers can exceed
the modulus. `lct_subsequences.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: its state is the position in `s`,
whether the one insertion has been
spent, and the running tallies `l`, `lc`
and `lct` of the prefix consumed so far
(inserted letter included); at each step
it either consumes the next character or
spends the insertion on any of the 26
letters at the current position, and it
returns the largest final `lct` over
every such path -- no gain formula, no
prefix or suffix tables, no augmented
string, no triple loop. Cases are 1000
random cases from the LCG (seed `3628`,
the same generation as the harness), the
125 constructed block strings, the
structured harness cases, an exhaustive
sweep of every string over `"L"`, `"C"`,
`"T"`, `"A"` of length at most 5 (1365
strings), and constraint-scale cases
where only the star and Solution arms
run against closed-form values (33334
`"L"`s, 33333 `"C"`s and 33333 `"T"`s
answering `37038148148148`; 50000 `"L"`s
then 50000 `"T"`s, 50000 `"C"`s then
50000 `"T"`s, and 50000 `"L"`s then
50000 `"C"`s each answering
`2500000000`; and 100000 irrelevant
letters answering 0; the brute arm would
build about `2.6 * 10^6` augmented
strings and test about `4 * 10^14`
triples at `n = 10^5`).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, 2, 4 and 0, on the star arm |
| P6 | the answer is nonnegative and within the cube bound `((n + 3) / 3)^3` |
| P7 | appending an irrelevant letter changes nothing |
| P8 | prepending an irrelevant letter changes nothing |
| P9 | renaming every irrelevant letter to `A` changes nothing |
| P10 | deleting every irrelevant letter changes nothing |
| P11 | appending an `L` can only help |
| P12 | appending a `T` can only help |
| P13 | prepending a `C` can only help |
| P14 | lower bounds: the triples already present, the `CT` pair count and the `LC` pair count are each at most the answer |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 125 constructed block strings, all arms against the oracle, folding to the harness big checksum |
| P17 | exhaustive: every string over `L`, `C`, `T`, `A` of length at most 5, all three arms against the oracle |
| P18 | constraint scale: the 33334/33333/33333 blocks at their closed-form value, the three 50000/50000 two-block strings answering `2500000000`, and 100000 irrelevant letters answering 0 (star and Solution only) |
| P19 | reversing the string while swapping `L` and `T` changes nothing |
| P20 | doubling the string can only help |
| P21 | each generated case is in the valid domain: length at most 8 over the drawn alphabet |
| P22 | the star arm is deterministic |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P24 | zero, positive and above-one answers all actually occur among the random cases |

All 18,811 checks pass: `1000 cases:
checksum 502711518, 18811 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 queries,
each a 100000-character uppercase string
(the constraint ceiling) generated in
the loop from the LCG seeded `3628`
(`state = (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across queries. Each
character is `'A' + draw % 26`, one draw
per character, so about a twenty-sixth
of the string is each of `'L'`, `'C'`
and `'T'` and the answers run near
`10^10`, past the checksum modulus.
Generation is inside the timed region
for every implementation. The sink folds
every answer as `check = (check * 131 +
got % 1000000007) % 1000000007`,
reducing `got` first. Every
implementation prints `20 cases:
checksum 662444162`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`cc
-O2` and `clang -O3`) and the Python
mirror. The Kara bench binary is built
and measured by the coordinator
(`bench.sh`, generated by `scripts/new-
bench.sh`, builds with `karac build
--release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5,
Python median of 3; KARAC_AUTO_PAR=0;
VM load ~1.2-1.6, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 19 ms |
| Rust (`rustc -O`) | 15 ms |
| Rust (`rustc -O`, overflow-checks) | 17 ms |
| C (`clang -O3`) | 13 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.88 s |
