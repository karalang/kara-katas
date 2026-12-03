# 3135. Equalize Strings by Adding or Removing Characters at Ends

Given two strings `initial` and `target`, your task is to modify
`initial` by performing a series of operations to make it equal to
`target`. In one operation, you can add or remove one character only at
the beginning or the end of the string `initial`. Return the minimum
number of operations required to transform `initial` into `target`.

```
initial = "abcde", target = "cdef"  ->  3    (remove a, b; add f)
initial = "axxy",  target = "yabx"  ->  6
```

**Constraints:** `1 <= initial.length, target.length <= 1000`; both
consist only of lowercase English letters.

## Approaches

What is kept of `initial` is one piece of it, `initial[i..j]`, and it
must also be a piece of `target` for the additions at the ends to finish
the job, so the fewest operations remove all but the longest common
substring and add the rest of `target` around it: `n + m - 2 L`.

| file | mechanism |
|---|---|
| `equalize.kara` ★ | `L` from the run DP over `bytes()` collected into `Vec[u8]`: `run[j]` is the common run ending at `target[j - 1]`, one row kept and walked right to left so the diagonal read is still the previous row's. O(n m) |
| `equalize_table.kara` | the same DP over `Vec[char]`s with the whole `(n + 1) x (m + 1)` table of runs kept. O(n m) time and space |
| `equalize_diagonal.kara` | by diagonals: every shift of `target` against `initial` is one diagonal, and its common substrings are the runs of equal bytes along it, read from the `bytes()` slices with no table at all. O(n m) time, O(1) space |
| `equalize_search.kara` | by binary search on `L`: sharing a substring of length `L` means sharing one of every shorter length, and a length is checked by putting `initial`'s substrings of that length in a `Set[String]` and looking up `target`'s with `any`. O((n + m) L log L) |
| `equalize_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![vec![0; n + 1]; m + 1]` table over `as_bytes()`, `usize` indices and `.max()`, the answer cast to `i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; two pairs
of 1000-letter words, the constraints' longest, over 2 and over 26
letters; then 2000 random pairs of 1 to 20 letters over 1 to 3 letters,
the answers summed and folded into a checksum. `equalize.py` mirrors
the ★ arm, and its output is byte-identical.

```
3 6
1964 1992
2000 random pairs: operations sum 22987, checksum 495658448
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every piece `initial[i..j]` that removals at the ends
can leave, the empty one too, is kept when `target` contains it, and
the fewest removals plus additions over those is the answer. It draws
2000 random pairs of 1 to 12 letters over 1 to 3 letters, all before
any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the words swapped: the same count |
| P3 | both words reversed: the same count |
| P4 | at most `n + m`, and of the same parity as `n + m` |
| P5 | `target` = `initial` with a `z` added (a letter the words never use): 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, operations sum 13390: checksum
889297413, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same pairs, every slice of
`initial` tested with `in` against `target`, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the row walked left to right, over values already moved on | P1 1112, P2 1541, P5 1158, P6 1112 |
| M2 | ★: a run never broken by a mismatch | P1 491, P2 551, P6 491 |
| M3 | table: the run continued from the row above, not the diagonal | P1 1112, P2 1541, P5 1158, P6 1112 |
| M4 | table: every run counted one short | P1 1968, P5 2000, P6 1968 |
| M5 | diagonal: target only shifted one way | P1 386, P2 762, P3 523, P6 386 |
| M6 | diagonal: a run never broken by a mismatch | P1 386, P6 386 |
| M7 | search: initial's first piece never put in the Set | P1 701, P2 1194, P3 320, P5 2000, P6 701 |
| M8 | search: a failed length rules out the one below it too | P1 300, P6 300 |
| M9 | solution: the run continued from the cell to the left | P1 1112, P2 1541, P5 1158, P6 1112 |
| M10 | solution: the kept piece taken off only once | P1 1968, P4 1069, P5 2000, P6 1968 |

## Benchmarks

The bench runs the ★ arm on ten pairs of 1000-letter words, the
constraints' longest, over 2, 4, ..., 20 letters, all drawn before any
is answered, each answered 5 rounds over, in all five languages. Every
implementation prints `10 pairs of 1000 letters, 5 rounds: checksum
666148010`.

BENCHTAB

## Verification

All five arms print the same output as `equalize.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm first collected `initial.bytes().collect()`; `karac check`
refuses it with E0236, since `bytes()` is a `Slice[u8]` and adaptors
need an explicit `.iter()`, and `karac fix` wrote
`initial.bytes().iter().collect()`. The diagonal arm first took Rust's
`initial.as_bytes()`; `karac check` names `.bytes()` as the way to a
string's UTF-8 bytes, and `karac fix` rewrote both calls. The table and
search arms and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 9 fixes; a second run found nothing left. `struct Solution {}`
was added; `as_bytes()` became `bytes()`; `vec![vec![0; n + 1]; m + 1]`
became `Vec.filled(m + 1, Vec.filled(n + 1, 0))`; and in the glue
`Solution::` became `Solution.`, the two `.clone()` calls were dropped
(the parameters borrow) and the `as i64` on the result was dropped. The
`(m + n - 2 * mx) as i32` cast was kept as written.
