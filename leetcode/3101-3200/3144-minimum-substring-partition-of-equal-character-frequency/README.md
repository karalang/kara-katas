# 3144. Minimum Substring Partition of Equal Character Frequency

Given a string `s`, you need to partition it into one or more balanced
substrings. For example, if `s == "ababcc"` then `("abab", "c", "c")`,
`("ab", "abc", "c")`, and `("ababcc")` are all valid partitions, but
`("a", "bab", "cc")`, `("aba", "bc", "c")`, and `("ab", "abcc")` are
not. Return the minimum number of substrings that you can partition
`s` into. A balanced string is a string where each character in the
string occurs the same number of times.

```
s = "fabccddg"      ->  3   ("fab", "ccdd", "g")
s = "abababaccddb"  ->  2   ("abab", "abaccddb")
```

**Constraints:** `1 <= s.length <= 1000`, `s` consists only of English
lowercase letters.

## Approaches

The fewest pieces for a prefix is one more than the fewest for the
prefix before its last piece, over every balanced last piece; the
arms differ in how they find the balanced pieces. A piece of length `L`
with `d` distinct letters and largest count `c` has `L <= c d`, with
equality exactly when every letter it holds occurs `c` times, so
`c d == L` is the balance test in O(1).

| file | mechanism |
|---|---|
| `partition.kara` ★ | the fewest pieces for each prefix, the last piece grown leftwards one letter at a time with a `[0; 26]` of counts, its largest count and its distinct letters kept as it grows; balanced when `largest * distinct == length`. O(n^2) |
| `partition_forward.kara` | forward: from each settled start the piece grows rightwards with a `Map` of counts (its `len()` the distinct letters) and the largest count, and every balanced end is offered one more piece than the start. O(n^2) |
| `partition_memo.kara` | top down: the fewest pieces for the suffix from `i`, by recursion over the first piece's end, each suffix's answer kept in a `Vec[Option[i64]]`; a piece is balanced when its nonzero counts are all equal to the first of them. O(26 n^2) |
| `partition_prefix.kara` | a table of each letter's count in every prefix, so a piece's counts are differences of two rows, balanced when its least nonzero count equals its largest. O(26 n^2) |
| `partition_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s` rebound to its bytes, a `vec![i32::MAX; n + 1]` table, the last piece grown leftwards over `(0..i).rev()` with a `[0; 26]` of counts in `usize`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; three
strings of 1000 letters, the constraints' longest, drawn from 2 letters,
from all 26, and `abc` repeated to 999 letters with an `a` after it;
then 3000 random strings of 1 to 12 letters from the first 1 to 4,
totalled and folded into a checksum. `partition.py` mirrors the ★ arm,
and its output is byte-identical.

```
3 2
1000 letters: 3 167 2
3000 random strings: 5718 pieces in all, checksum 686718967
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way of cutting the string (each of the `n - 1`
gaps cut or not, as the bits of a mask) is tried, each piece's 26 counts
compared, and the fewest pieces of a cutting whose pieces are all
balanced wins. It draws 2000 random strings of 1 to 10 letters from the
first 1 to 4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the string reversed: the same answer |
| P3 | every letter renamed five letters on: the same answer |
| P4 | the string written twice: at most twice the pieces |
| P5 | a `z` appended: the same number of pieces or one more |
| P6 | each arm agrees with at least three of the other four |

P5 holds both ways: the `z` alone is a balanced piece, so one more is
always enough; and a last piece holding the `z` with other letters has
every count 1, so without the `z` it is still balanced and the string
before needed no more pieces.

The differential prints `2000 strings, 3525 pieces in all: checksum
595844143, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings, a memoised search
over the first piece with `Counter` and a `set` of its counts, gives the
same total and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. Two first mutants of the forward arm stopped
the differential with an integer overflow under both backends and were
swapped for the M3 and M4 listed below: the piece taken one letter
shorter than it is, and the counts carried from one start to the next,
each found no partition of some string at all, so the arm answered its
`i64.MAX` placeholder and the differential's `2 * g` in P4 overflowed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every letter counted as a new distinct one | P1 1350, P6 1350 |
| M2 | ★: a piece never starts at the front | P1 1786, P6 1786 |
| M3 | forward: balance tested by the largest count plus the distinct letters less one | P1 766, P6 766 |
| M4 | forward: the largest count stuck at 1 | P1 1350, P6 1350 |
| M5 | memo: balanced when any count matches the first | P1 996, P6 996 |
| M6 | memo: the empty suffix counted as one piece | P1 2000, P6 2000 |
| M7 | prefix: absent letters taken as the least count | P1 1786, P6 1786 |
| M8 | prefix: the piece counted from one letter on | P1 675, P2 386, P5 49, P6 675 |
| M9 | solution: a letter made distinct on its second sight | P1 1202, P5 1085, P6 1202 |
| M10 | solution: the largest count taken as the latest letter's | P1 151, P2 152, P5 126, P6 151 |

## Benchmarks

The bench runs the ★ arm on ten strings of 1000 letters, the
constraints' longest, drawn from the first 1 to 10 letters; all drawn
before any is answered, each answered 5 rounds over, in all five
languages. Every implementation prints `10 strings of 1000 letters, 5
rounds: checksum 773628587`.

BENCHTAB

## Verification

All five arms print the same output as `partition.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

`partition_prefix.kara` was written with `row[(letters[i] - b'a') as
i64] += 1`; `karac check` warned that the cast was unnecessary (a `u8`
widens to `i64` on its own as an index), and `karac fix` removed it. The
same cast in the ★ arm's `let letter = ... as i64` and in the memo
arm's closure drew no warning. The other arms and the differential
checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 9 fixes; a second run found nothing left. `struct
Solution {}` was added; `s.as_bytes()` became `s.bytes()`;
`vec![i32::MAX; n + 1]` became `Vec.filled(n + 1, i32.MAX)`; `&&`
became `and` and the `i32::MAX` beside it `i32.MAX`; and in the glue
`Solution::` became `Solution.`, the `s.clone()` became `s`, and the
`as i64` on the result was dropped. The `as usize` cast, `[0; 26]` and
`(0..i).rev()` were kept as written.
