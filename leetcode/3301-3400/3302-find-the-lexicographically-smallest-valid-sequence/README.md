# 3302. Find the Lexicographically Smallest Valid Sequence

You are given two strings `word1` and `word2`. A string `x` is almost
equal to `y` if changing at most one character of `x` makes it equal to
`y`. A sequence of indices is valid if the indices are in ascending
order and the characters of `word1` at them, in that order, form a
string almost equal to `word2`. Return the lexicographically smallest
valid sequence, an array of `word2.length` indices, or an empty array
if there is none. The array itself is compared, not the string it
picks out.

```
word1 = "vbcca",  word2 = "abc"    ->  [0,1,2]
word1 = "bacdc",  word2 = "abc"    ->  [1,2,4]
word1 = "aaaaaa", word2 = "aaabc"  ->  []
word1 = "abc",    word2 = "ab"     ->  [0,1]
```

**Constraints:** `1 <= word2.length < word1.length <= 3 * 10^5`; both
words are lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `sequence.kara` ★ | `reach[i]`, the first index of `word2` whose tail `word1[i..]` holds as a subsequence, built from the right; then one pass from the left that takes a match, or a mismatch while the change is unused and `reach[i + 1] <= j + 1`. O(n + m) |
| `sequence_letters.kara` | the positions of each letter in a `Vec[Vec[i64]]`, the next match of `word2[j]` found by `partition_point`, and the change spent on index `i` itself when that is earlier and the tail still fits. O(n + m log n) |
| `sequence_table.kara` | a flat table `next[i * 26 + c]` of where each letter next occurs, built from the right, so the walk jumps from match to match. O(26 n + m) |
| `sequence_change.kara` | where the change goes: the exact match as early as possible gives `ends[k]` for each letter of `word2`, and the first `k` whose next index of `word1` differs and leaves room for the tail is the change, then the tail matched as early as possible. O(n + m) |
| `sequence_solution.kara` | a Rust solution as LeetCode's Rust users write it: a suffix `Vec` and one pass with `if s[i] == t[j] \|\| (!changed && suf[i + 1] <= j + 1)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's four examples and one
more (a single letter, changed), one per line; then a `word1` of 300000
letters, the constraints' most, over three letters, against a `word2`
of 100000 drawn the same way, one of 299999 made from `word1` by
dropping a letter and changing another, which needs the change, and
one of 299999 drawn apart, which cannot be matched, each folded into a
length and a checksum; then 2000 random cases, `word1` of 2 to 10
letters and a shorter `word2`, over three letters, folded into a sum
and a checksum. `sequence.py` mirrors the ★ arm, and its output is
byte-identical.

```
[0, 1, 2]
[1, 2, 4]
[]
[0, 1]
[0]
length 100000, checksum 738266686
length 299999, checksum 842970894
length 0, checksum 0
2000 random cases: length sum 3040, checksum 59993105
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every rising choice of `word2.length` indices of
`word1`, tried in lexicographic order by recursion, and the first whose
letters differ from `word2` in at most one place. It draws 2000 random
cases of a `word1` of 2 to 10 letters and a shorter `word2`, over three
letters, and one more letter for each, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | none, or `word2.length` rising indices inside `word1` with at most one letter different |
| P3 | one more letter appended to `word1`: an answer no later than before |
| P4 | `word2` without its first letter: still an answer, when there was one |
| P5 | the letters `a` and `c` swapped in both words: the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 cases, length sum 3125: checksum 62025925, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same cases, the first of `itertools.combinations` with
at most one letter different, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the change allowed only when word2's tail past j already fits | P1 618, P6 618 |
| M2 | ★: the change never marked spent | P1 367, P2 367, P6 367 |
| M3 | letters: a match at i itself skipped | P1 638, P4 4, P6 638 |
| M4 | letters: a match right after i preferred to the change at i | P1 392, P6 392 |
| M5 | table: each letter recorded one index late | P1 814, P2 255, P4 1, P6 814 |
| M6 | table: the walk resuming at the index just taken | P1 760, P2 760, P6 760 |
| M7 | change: the changed index one past where it belongs | P1 452, P3 7, P6 452 |
| M8 | change: the change spent on a letter that already matches | P1 136, P3 36, P6 136 |
| M9 | solution: the change never marked spent | P1 367, P2 367, P6 367 |
| M10 | solution: the tail's room read from index i, not i + 1 | P1 60, P4 22, P6 60 |

## Benchmarks

The bench runs the ★ arm on 30 cases of a `word1` of 300000 letters,
the constraints' most, over three letters, and a `word2` of 100000
drawn the same way, all drawn before any is answered, in all five
languages. Every implementation prints `30 cases of 300000 and 100000
letters: length sum 2500000, checksum 291586689`.

BENCHTAB

## Verification

All five arms print the same output as `sequence.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★ and table arms checked clean as written: `word1.bytes()` indexed
directly, `Vec.filled(n + 1, m)` for `reach`, `for i in (0..n).rev()`,
and a flat table indexed by `i * 26 + a[i] - b'a'` on a `u8` letter.

Two arms took one fix each from `karac fix`. In the letters arm, `let
list = places[b[j] - b'a'];` was refused E_INDEX_MOVE_NON_COPY, since
the element is a `Vec[i64]`, and the fix borrowed it, `let list = ref
places[..]`, because the binding is only read. In the change arm,
`word1.bytes().collect()` into a `Vec[u8]` was refused E0236, since
`bytes()` is a `Slice` and adaptors want an explicit `.iter()`, and the
fix inserted it. The differential's `let g = got[arm];` took the same
borrow fix as the letters arm.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 20 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `as_bytes()` became `bytes()`;
`vec![m; n + 1]` became `Vec.filled(n + 1, m)`, `Vec::with_capacity`
became `Vec.with_capacity` and `vec![]` became `Vec.new()`; `&&`, `||`
and `!` became `and`, `or` and `not`; and in the glue `&String` became
`ref String`, `|&i|` lost its `&`, `Solution::` became `Solution.`, and
the two `.clone()` calls were dropped, so the borrowed words go to the
owned `String` parameters as they are. `ans.push(i as i32)` into
`Vec.with_capacity(m)` and `for i in (0..n).rev()` passed as written.
