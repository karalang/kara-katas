# 2914. Minimum Number of Changes to Make Binary String Beautiful

You are given a **0-indexed** binary string `s` having an even length.

A string is **beautiful** if it's possible to partition it into one or
more substrings such that:

- Each substring has an **even length**.
- Each substring contains **only** `1`'s or **only** `0`'s.

You can change any character in `s` to `0` or `1`.

Return *the **minimum** number of changes required to make the string*
`s` *beautiful*.

```
s = "1001"  ->  2
s = "10"    ->  1
s = "0000"  ->  0
```

**Constraints:** `2 <= s.length <= 10^5`; `s` has an even length;
`s[i]` is either `'0'` or `'1'`.

## Approaches

| file | mechanism |
|---|---|
| `beautiful.kara` ★ | an even block of one character splits into blocks of two, so a string is beautiful exactly when each aligned pair `s[2i], s[2i + 1]` is equal; each unequal pair costs one change. O(n) |
| `beautiful_chunks.kara` | the aligned pairs as `chunks(2)` of the bytes, the unequal ones counted with `filter` and `count`. O(n) |
| `beautiful_runs.kara` | by runs, without the pair argument: a run that ends at an odd length is made even by changing the character after it, which joins the run, and the walk goes on after it. O(n) |
| `beautiful_dp.kara` | a dynamic program that knows nothing of pairs: the state is the current run's character and whether its length so far is odd, a change costs one, a run may end only at an even length. O(n), four states |
| `beautiful_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes().chunks(2)`, the unequal pairs counted and cast to `i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
alternating characters, LeetCode's most; then the total and a checksum
of 3005 random strings, 3000 of 2 to 1000 characters and 5 of 10^5,
made of runs of a random mean length up to 20. `beautiful.py` mirrors
the ★ arm and its output is byte-identical.

```
2 1 0
50000
3005 random strings: changes total 169147, checksum 514239474
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every binary string of the same length tried, kept when
every maximal run has even length (which is what splitting into even
blocks of one character comes to), and the fewest differing positions
taken. It draws 1500 random strings of 2 to 10 characters, then 300 of
up to 400 that the literal reading is not asked, all before any arm
answers.

| | property |
|---|---|
| P1 | up to 10 characters, the answer is the literal reading's |
| P2 | every character flipped: the same answer |
| P3 | the string reversed: the same answer |
| P4 | `"00"` appended: the same answer |
| P5 | the answer is at most half the length, and 0 exactly when every maximal run already has even length |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases, changes total 1687 over the first
1500: checksum 964023201, 54000 checks over 5 arms: 0 failures` under
every lane in Verification, and a Python search over the same strings
gives the same total and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the equal pairs counted | P1 1359, P4 1800, P5 993, P6 1655 |
| M2 | ★: the last pair never looked at | P1 569, P3 460, P4 696, P5 235, P6 696 |
| M3 | chunks: blocks of four, first and second compared | P1 532, P3 344, P5 166, P6 822 |
| M4 | chunks: half the unequal pairs | P1 900, P5 470, P6 1194 |
| M5 | runs: the changed character starts the next run | killed under both: runtime error: index out of bounds |
| M6 | runs: each mended run counted twice | P1 900, P5 519, P6 1194 |
| M7 | dp: a new run may follow an odd one | P1 719, P3 412, P4 976, P5 246, P6 1000 |
| M8 | dp: the string may end on an odd run of ones | P1 465, P2 1104, P3 512, P4 556, P5 331, P6 556 |
| M9 | solution: only 01 pairs counted | P1 517, P2 1059, P3 1059, P5 385, P6 784 |
| M10 | solution: each pair's first compared with itself | P1 900, P5 1194, P6 1194 |

## Benchmarks

The bench draws 400 strings of 10^5 characters, LeetCode's most, made
of runs of a random mean length up to 20, all first, then answers each
10 times by the ★ arm in all five languages. Every implementation
prints `400 strings of 100000, 10 rounds: changes total 34629570,
checksum 761687255`.

BENCHTAB

## Verification

All five arms print the same output as `beautiful.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written; the chunks arm wrote
`.into_iter()` after `chunks(2)` from the start, having met E0236 on it
in kata 2906.

LeetCode's Rust template took 5 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`as_bytes()` became `bytes()`; `chunks(2)` took `.into_iter()` before
`filter`; `Solution::` took `.`, and the `as i64` widening the answer
was dropped as lossless.
