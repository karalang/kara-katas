# 2957. Remove Adjacent Almost-Equal Characters

You are given a **0-indexed** string `word`.

In one operation, you can pick any index `i` of `word` and change
`word[i]` to any lowercase English letter.

Return *the **minimum** number of operations needed to remove all
adjacent **almost-equal** characters from* `word`.

Two characters `a` and `b` are **almost-equal** if `a == b` or `a` and
`b` are adjacent in the alphabet.

```
word = "aaaaa"    ->  2
word = "abddez"   ->  2
word = "zyxyxyz"  ->  3
```

**Constraints:** `1 <= word.length <= 100`; `word` consists only of
lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `almost.kara` ★ | greedy: at the first almost-equal pair, change the right letter to one far from both sides, which settles both its pairs, so the scan jumps past it. O(n) |
| `almost_runs.kara` | the word cut into maximal runs where every neighbour pair is almost equal; a run of length L needs L / 2 changes, every other letter, and runs never interact. O(n) |
| `almost_dp.kara` | dynamic programming over keep or change: a changed letter can always be far from both neighbours, so the state is the fewest changes with this letter kept, and with it changed. O(n) |
| `almost_fold.kara` | the letters folded with an `Option[char]` to compare against and the count; a clash counts a change and leaves `None`, so the next letter has nothing to clash with. O(n) |
| `almost_solution.kara` | a Rust solution as LeetCode's Rust users write it: the word as `Vec<char>`, a `usize` index stepping by one or two, and the distance by `(c as u8).abs_diff(..)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100
letters, LeetCode's most, the alphabet up and down twice, and `az`
repeated; then a total and a checksum over 20000 random cases of 1 to
100 letters from the first 2, 5 or 26 of the alphabet. `almost.py`
mirrors the ★ arm and its output is byte-identical.

```
2 2 3
50 0
20000 random cases: 308872 changes, checksum 730635705
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of positions to change tried, and for each a
backtracking search over every letter at every changed position for a
word with no adjacent almost-equal pair; the smallest set that works
is the answer. A set with two kept neighbours that clash is ruled out
before the search, which would otherwise try every letter at every
changed position before failing on them. It draws 1500 random cases of
1 to 9 letters from the first 2, 5 or 26, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the word reversed: the same count |
| P3 | the alphabet mirrored (a for z, b for y, ...): the same count |
| P4 | a letter far from the last one appended: the same count |
| P5 | 0 exactly when no neighbours are almost equal, never more than half the length |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1500 cases, 2024 changes: checksum 795812930,
45000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same cases gives the same total and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only equal letters clash | P1 710, P5 315, P6 710 |
| M2 | ★: the scan steps onto the changed letter's neighbour | P1 614, P5 490, P6 614 |
| M3 | runs: a run's middle letter of an odd run changed too | P1 1214, P4 1500, P5 1214, P6 1214 |
| M4 | runs: the last run never closed | P1 702, P2 301, P4 702, P5 577, P6 702 |
| M5 | dp: changing the first letter free | P1 464, P2 261, P5 172, P6 464 |
| M6 | dp: a kept letter allowed after a clashing kept one | P1 1018, P5 1018, P6 1018 |
| M7 | fold: a changed letter still compared with the next | P1 614, P5 490, P6 614 |
| M8 | fold: only equal letters clash | P1 710, P5 315, P6 710 |
| M9 | solution: the scan jumps three past a change | P1 413, P6 413 |
| M10 | solution: the first pair never compared | P1 464, P2 261, P5 172, P6 464 |

## Benchmarks

The bench draws 200000 words of 100 letters from `a` to `e`, all
first, then answers each 3 times by the ★ arm in all five languages,
each answer folded into the checksum. Every implementation prints
`200000 words of 100 letters, 3 rounds: checksum 527503744`.

BENCHTAB

## Verification

All five arms print the same output as `almost.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written. The dynamic
programming arm was first written over the letter each position ends
as, 26 states and 26 predecessors each through iterator closures; it
agreed with the others under `karac run` (4.5 s against 0.4 s for the
rest), but at 26 * 26 steps a letter the harness, even cut to 5000
cases, ran past two minutes under `karac __mir-run`, so it became the
keep or change form, the same recurrence with the letters folded away.

The differential's literal reading first collected the letters with
`map(|b| b - b'a')` into a `Vec[i64]`; the check refused it (E0200,
"`collect` does not convert its items: widen each in the `map`") and
`karac fix` wrote the `(b - b'a') as i64`. Its first search tried
every set without ruling out kept clashes first and ran for minutes.

LeetCode's Rust template took 9 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`Vec<char>` became `Vec[char]`; `1usize` lost its suffix; each `s[i] as
u8` became `s[i] as u32 as u8`, a `char` reaching a `u8` only through
its code point; the `&str` parameter became `Str`, `Solution::` took
`.`, and the wrapper's widening `as i64` went. `abs_diff` passed as
written.
