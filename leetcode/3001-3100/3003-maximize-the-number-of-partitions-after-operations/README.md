# 3003. Maximize the Number of Partitions After Operations

You are given a string `s` and an integer `k`.

First, you are allowed to change **at most one** index in `s` to
another lowercase English letter.

After that, do the following partitioning operation until `s` is
**empty**:

- Choose the **longest prefix** of `s` containing at most `k`
  **distinct** characters.
- **Delete** the prefix from `s` and increase the number of partitions
  by one. The remaining characters (if any) in `s` maintain their
  initial order.

Return *an integer denoting the **maximum** number of resulting
partitions after the operations by optimally choosing at most one
index to change.*

```
s = "accca",  k = 2  ->  3
s = "aabaab", k = 3  ->  1
s = "xxyz",   k = 1  ->  4
```

**Constraints:** `1 <= s.length <= 10^4`; `s` consists only of
lowercase English letters; `1 <= k <= 26`.

## Approaches

| file | mechanism |
|---|---|
| `parts.kara` ★ | the greedy cut gives the fewest pieces of at most k letters, so it counts the same from either end. Scanned from the left up to each place and from the right back to it, each side keeps its closed pieces and its open piece's letters as a mask; changing the letter at i joins the two open pieces through it into one piece when all their letters and one more fit in k, three when both are full and a letter neither holds is left, and two otherwise. O(n) |
| `parts_every.kara` | every change tried, each place given each of the 26 letters, its own among them, and the greedy cut counted afresh. O(26 n^2) |
| `parts_resync.kara` | the unchanged cut's piece starts kept, with the pieces left after each; a change at i reruns the cut only from the start of i's piece, and stops at the first piece it starts where the unchanged cut also did, since from there the two agree. O(26 n * the stretch until they agree) |
| `parts_memo.kara` | top-down over (place, the open piece's letters, whether the change is unused), memoized in a `Map[(i64, i64, bool), i64]`, each letter kept or, while the change is unused, replaced by any of the 26. O(n * open masks * 26) |
| `parts_solution.kara` | a Rust solution as LeetCode's Rust users write it: the same top-down search as a `dfs` nested inside the method, the mask a `u32` and the memo a `HashMap<(usize, u32, bool), i32>`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 200
letters all one, with k 1 and 2, and the alphabet over and over, with k
1, 2 and 26; then the pieces' sum and a checksum over 1000 random
strings of 1 to 40 letters from the first 1, 2, 3 or 26, each repeating
the one before with a chance of 0 to 9 in 10, with k 1 to 4 or 26. The
strings stay short because the every-change arm is O(26 n^2) and the
memo arm's states grow with the masks; LeetCode's 10^4 letters are in
the bench. `parts.py` mirrors the ★ arm and its output is
byte-identical.

```
3 1 4
3 1 200 100 1
1000 random strings: pieces 3369, checksum 980901694
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the string as it is and with each place changed to each
other letter, each cut by taking the longest prefix with at most k
distinct letters, found by trying every prefix length from the longest
down and counting its letters in a `Set`, and the most pieces. It draws
2000 random strings of 1 to 6 letters from the first 1, 2 or 3, with k
1 to 3, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the string reversed: the same count |
| P3 | every letter moved one on, a to b and so on: the same count |
| P4 | k at least the letters the string holds plus one: 1 |
| P5 | the unchanged cut's count <= the answer <= that count + 2, since a change splits the piece around it in three at most |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, pieces 3750: checksum 152735617,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same strings gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. Two first picks were replaced by the M5 and M7
below. The first M5, `p >= i` for `p > i` in the resync arm, is
equivalent: the rerun starts at the start of i's piece, so it reaches i
past its start only when the unchanged cut has no start at i, and then
`after[i]` is -1 either way. The first M7, the memo arm's change left
usable again, ran past the 300 s limit under the interpreter, so it
could not be judged on both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: one full side enough for a third piece | P1 584, P6 584 |
| M2 | ★: the join to one piece needing room to spare | P1 633, P4 1505, P6 633 |
| M3 | every: a piece cut at k letters, not k + 1 | P1 1478, P4 1505, P5 455, P6 1478 |
| M4 | every: a tried place never restored | P1 403, P2 230, P4 903, P6 403 |
| M5 | resync: the rerun started at the changed place, not at its piece's start | P1 320, P2 125, P6 320 |
| M6 | resync: the changed place's own piece not counted | P1 772, P6 772 |
| M7 | memo: a state read back as if the change were still free | P1 206, P2 14, P5 155, P6 206 |
| M8 | memo: a new piece not counted | P1 899, P5 394, P6 899 |
| M9 | solution: the last piece not counted | P1 2000, P4 2000, P5 1228, P6 2000 |
| M10 | solution: a change that closes a piece left unused | P1 207, P2 50, P5 155, P6 207 |

## Benchmarks

The bench draws 200 strings of 10^4 letters, LeetCode's most, from 3, 6
or 26 letters with k 1 to 26, all first, then answers each 20 times by
the ★ arm in all five languages, every count folded into the checksum.
Every implementation prints `200 strings of 10000 letters, 20 rounds:
checksum 146707135`.

BENCHTAB

## Verification

All five arms print the same output as `parts.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `let mut (closed,
mask, size) = (0, 0, 0)`, a `Vec[(i64, i64, i64)]` of states read back
by `let (a, b, c) = left[i]`, a `Map` keyed by `(i64, i64, bool)`, and
`for (c, still) in choices.iter()`. The harness first built its string
of one letter as `"q" * 200`, as Python does; the check refused it
(E0208) and `karac fix` wrote `"q".repeat(200)`. The differential's
`(ch as u8 + 1) as char` was refused (E_CHAR_AS_NARROW_INT), and
`karac fix` wrote `ch as u32 as u8`.

LeetCode's Rust template took 38 `karac fix` edits in one run, the
wrapper included. Kāra has no nested items (E0001), so the `dfs`
declared inside the method was moved above the `impl` as a top-level
function, and `struct Solution {}` came for the `impl`. Besides that:
`use std::collections::HashMap` went and `HashMap<..>` became
`Map[..]`; `Vec<usize>` became `Vec[i64]` and every `usize` `i64`;
`s.bytes().map(..)` took the `.iter()` a byte view needs; the `&Vec`
and `&mut HashMap` parameters became `ref` and `mut ref`, and their
arguments `s` and `mut memo`; `if let Some(&v) = memo.get(&(..))`
became `if let Some(v) = memo.get((..)).cloned()`; `Solution::` took
`.`, and the final `as i64` went. The `u32` mask, `1u32 << j` and
`next.count_ones() as i32 > k` passed as written.
