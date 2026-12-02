# 3081. Replace Question Marks in String to Minimize Its Value

You are given a string `s`. `s[i]` is either a lowercase English letter
or `'?'`.

For a string `t` having length `m` containing **only** lowercase
English letters, we define the function `cost(i)` for an index `i` as
the number of characters **equal** to `t[i]` that appeared before it,
i.e. in the range `[0, i - 1]`.

The **value** of `t` is the **sum** of `cost(i)` for all indices `i`.

Your task is to **replace all** occurrences of `'?'` in `s` with any
lowercase English letter so that the **value** of `s` is **minimized**.

Return *a string denoting the modified string with replaced occurrences
of* `'?'`*. If there are multiple strings resulting in the **minimum
value**, return the lexicographically smallest one.*

```
s = "???"   ->  "abc"
s = "a?a?"  ->  "abac"
```

**Constraints:** `1 <= s.length <= 10^5`; `s[i]` is either a lowercase
English letter or `'?'`.

## Approaches

A letter used c times costs c (c - 1) / 2 wherever it stands, so only
how many times each letter is used matters: each mark should go to the
letter used least so far. Which marks get which of the chosen letters
does not change the value, so the chosen letters are written into the
marks in sorted order, which gives the smallest string.

| file | mechanism |
|---|---|
| `minimize.kara` ★ | counts in `[0; 26]`, each mark taking the least used letter by a scan of the 26 (the smallest on a tie), the chosen letters sorted and written in. O(26 q + q log q) |
| `minimize_heap.kara` | every letter as (count, letter) in a smallest-first `PriorityQueue`, popped and pushed back one higher per mark; the chosen letters sorted and written in by an iterator over them inside `map` |
| `minimize_levels.kara` | water levels: the level the marks raise the least used letters to found by a binary search, the remainder one each to the smallest letters at it, then each letter's extra copies written in letter order. O(n + 26 log n) |
| `minimize_set.kara` | the letters as (count, letter) in a `SortedSet`, `pop_first` and reinsert one higher per mark, the picks tallied and written smallest first |
| `minimize_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `BinaryHeap` of `Reverse((count, letter))`, the picks sorted with `sort_unstable`, and the bytes rebuilt by `String::from_utf8`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; the value
and a checksum of the answers for 100000 question marks alone, and for
50000 z's then 50000 question marks; then 3000 random strings of 1 to
30 letters from a to c, f or z, each a question mark with chance 1/4,
1/2 or 3/4, their values summed and a checksum over every answer.
`minimize.py` mirrors the ★ arm, and its output is byte-identical.

```
abc abac
192257694 123532210 1299950000 62471555
3000 random strings: value sum 22439, checksum 363267569
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to write a letter into each question mark,
walked in lexicographic order, the first of least value kept. It draws
2000 random strings of 1 to 6 letters from a to c, f or z, each a
question mark with chance 1/4, at most three marks (26^3 ways) with a
fourth and later written as `a`, all before any arm answers.

| | property |
|---|---|
| P1 | the string is the literal reading's |
| P2 | as long as s, no mark left, and every letter of s kept in place |
| P3 | a mark appended: the value grows by the least count of any letter in the answer |
| P4 | s reversed: the same value |
| P5 | 30 marks appended: the letters written into the marks, read left to right, in order |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, value sum 1118: checksum
690027932, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same strings, by
`itertools.product` over the letters, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

P5 appends 30 marks because the order of the chosen letters only shows
past 26 marks: until every letter has risen a level, the least used
letter is always the next one along, so the picks come out sorted
whatever the arm does with them. With at most three marks, a mutant
that drops the sort survives; with 33 it is caught.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a tie between letters given to the later one | P1 1179, P6 1179 |
| M2 | ★: the chosen letters written unsorted | P5 2000 |
| M3 | heap: a letter pushed back without its new use counted | P1 426, P3 1179, P6 426 |
| M4 | heap: the most used letter popped first | P1 1179, P3 2000, P6 1179 |
| M5 | levels: the spare marks given to the last letters at the level | P1 1179, P6 1179 |
| M6 | levels: a letter written without its extra count going down | P1 426, P3 1179, P6 426 |
| M7 | set: the most used letter taken | P1 1179, P3 2000, P6 1179 |
| M8 | set: the first letter of s left uncounted | P1 235, P3 233, P4 213, P6 235 |
| M9 | solution: a letter pushed back without its new use counted | P1 426, P3 1179, P6 426 |
| M10 | solution: the chosen bytes written unsorted | P5 2000 |

## Benchmarks

The bench builds 20 strings of 100000 characters, each a question mark
with chance 1/2 and otherwise a random letter, all first, then answers
each four times by the ★ arm in all five languages, every answer's
bytes folded into the checksum. Every implementation prints `20 strings
of 100000 letters, 4 rounds: checksum 255290718`.

BENCHTAB

## Verification

All five arms print the same output as `minimize.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★ arm first made its letter as `('a' as u32 + best as u32) as
char`. `karac check` refused the cast with E_INT_AS_CHAR (not every
`u32` is a Unicode scalar) and pointed at `char.try_from(n)`; the arms
write `(b'a' + best as u8) as char` instead, which Kāra accepts as Rust
does. The levels arm opened with Rust's `let (mut lo, mut hi) = ..`,
refused with E0001, and `karac fix` wrote `let mut (lo, hi) = ..`. The
heap and set arms checked clean as written.

LeetCode's Rust template took 19 `karac fix` edits in one run, the glue
included: the two `use` lines gave way to `struct Solution {}`;
`BinaryHeap::new()` with `Reverse((cnt[i], i as u8))` became a
smallest-first `PriorityQueue.new()` holding the bare pair, and the
`let Reverse((c, i)) = ..` pattern became `let (c, i) = ..`;
`s.bytes().filter(|&b| ..)` became `s.bytes().iter().filter(|b| ..)`;
`s.into_bytes()` became `s.bytes().to_vec()`; `sort_unstable` became
`sort`; `Vec::with_capacity`, `String::from_utf8` and `Solution::`
took `.`, and the glue's `s.clone()` was dropped.
