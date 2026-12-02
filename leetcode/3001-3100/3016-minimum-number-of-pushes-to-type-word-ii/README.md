# 3016. Minimum Number of Pushes to Type Word II

You are given a string `word` containing lowercase English letters.

Telephone keypads have keys mapped with **distinct** collections of
lowercase English letters, which can be used to form words by pushing
them. For example, the key `2` is mapped with `["a","b","c"]`, we need
to push the key one time to type `"a"`, two times to type `"b"`, and
three times to type `"c"`.

It is allowed to remap the keys numbered `2` to `9` to **distinct**
collections of letters. The keys can be remapped to **any** amount of
letters, but each letter **must** be mapped to **exactly** one key. You
need to find the **minimum** number of times the keys will be pushed to
type the string `word`.

Return *the **minimum** number of pushes needed to type* `word` *after
remapping the keys*.

Note that `1`, `*`, `#`, and `0` do **not** map to any letters.

```
word = "abcde"                   ->  5
word = "xyzxyzxyzxyz"            ->  12
word = "aabbccddeeffgghhiiiiii"  ->  24
```

**Constraints:** `1 <= word.length <= 10^5`; `word` consists of
lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `pushes.kara` ★ | the keys' first places go to the eight most frequent letters, the second places to the next eight, and so on: each letter's count in a `Vec` of 26, sorted largest first with `sort_by(\|a, b\| b.cmp(a))`, the i-th count costing `i / 8 + 1` pushes a time. O(n + 26 log 26) |
| `pushes_heap.kara` | the counts in a `Map[char, i64]`, pushed onto a `PriorityQueue.max_first()` and popped one at a time, the k-th popped going `k / 8 + 1` deep. O(n + 26 log 26) |
| `pushes_rank.kara` | no sort: each letter's rank is the letters counted more often, and those counted as often but earlier in the alphabet, found by `filter(..).count()` over the 26 in a fixed `[0; 26]`. O(n + 26^2) |
| `pushes_chunks.kara` | the counts sorted and reversed, then taken eight at a time with `chunks(8)`, the d-th chunk's sum costing d pushes a letter. O(n + 26 log 26) |
| `pushes_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `[0; 26]` filled from `word.bytes()`, `sort_unstable_by(\|a, b\| b.cmp(a))`, and `(i as i32 / 8 + 1) * c` summed over `enumerate()`, carried to Kāra by `karac fix` and one edit by hand (see Writing it) |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
letters, LeetCode's most, all one letter and the alphabet over and
over; then the pushes' sum and a checksum over 20000 random words of 1
to 200 letters from the first 2, 5 or 26, each the earlier of two
draws, so earlier letters are likelier. `pushes.py` mirrors the ★ arm
and its output is byte-identical.

```
5 12 24
100000 215380
20000 random words: 2360650 pushes, checksum 301187824
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to deal the word's different letters onto
the eight keys, one letter at a time onto the next free place of any
key, each letter typed with its place's pushes every time it occurs,
and the cheapest deal kept. Keys holding as many letters are alike, so
only the first of them is tried. It draws 2000 random words of 1 to 12
letters from the first 2, 5 or 10, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the word reversed: the same pushes |
| P3 | every letter moved 13 along the alphabet: the same pushes |
| P4 | the word written twice: twice the pushes |
| P5 | n <= the pushes, equal when at most 8 letters differ |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 words, pushes 12763: checksum 108005790,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same words gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the counts left in alphabet order | P1 479, P3 2000, P5 472, P6 479 |
| M2 | ★: seven keys | P1 43, P5 35, P6 43 |
| M3 | heap: the smallest count popped first | P1 8, P6 8 |
| M4 | heap: each letter counted once | P1 1537, P4 2000, P5 1537, P6 1537 |
| M5 | rank: a tie never broken | P1 8, P6 8 |
| M6 | rank: a tie broken both ways | P1 8, P6 8 |
| M7 | chunks: the counts sorted smallest first | P1 2000, P5 1992, P6 2000 |
| M8 | chunks: the chunks counted from depth 0 | P1 2000, P5 2000, P6 2000 |
| M9 | solution: the counts sorted smallest first | P1 2000, P5 1992, P6 2000 |
| M10 | solution: nine letters to a depth | P1 8, P6 8 |

## Benchmarks

The bench draws 100 words of 10^5 letters, LeetCode's most, each
letter the earlier of two draws, all first, then answers each 3 times
by the ★ arm in all five languages, every answer folded into the
checksum. Every implementation prints `100 words of 100000 letters, 3
rounds: checksum 258301316`.

BENCHTAB

## Verification

All five arms print the same output as `pushes.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three arms of my own checked clean as written: `counts[b - b'a'] += 1`
over `word.bytes()`, `counts.get(ch).cloned().unwrap_or(0) + 1` into a
`Map[char, i64]` drained by `while let Some(c) = heap.pop()`, and a
counting `filter(|y| counts[y] > counts[x] or ..)` over a `[0; 26]`.
The chunks arm wrote `counts.chunks(8).enumerate()`, as in Rust; the
check refused it (E0236), since `chunks` gives a `Vec` and an adaptor
on a `Vec` needs `.into_iter()`, and `karac fix` put it in, as in 2943.

LeetCode's Rust template took 5 `karac fix` edits in its first run:
`struct Solution {}` came for the `impl`, `sort_unstable_by` became
`sort_by`, the `|(i, &c)|` pattern lost its `&`, the `&String`
parameter became `ref String`, and `Solution::` took `.`. That left one
error with no machine fix: Rust infers the `[0; 26]` as `i32`s from the
`i32` the sum returns, while Kāra leaves the literal's default `i64`,
so the `sum()` tail was refused E0200 ("implicit coercion from 'i64' to
'i32' would narrow") with only the bare `as i32` advice. Fed back, it
took that `as i32` by hand. The edit an author wants is
`[0; 26]` of `i32`s, the same gap as kara `B-2026-12-02-202`, where a
literal put in a `Set` and summed back is not followed either. A
second run then dropped the wrapper's `word.clone()` and `as i64`,
which `karac fix` had left while the error stood. `(c - b'a') as usize`
passed as written.
