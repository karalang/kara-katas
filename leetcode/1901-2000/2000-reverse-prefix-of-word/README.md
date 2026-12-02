# 2000. Reverse Prefix of Word

Given a 0-indexed string `word` and a character `ch`, reverse the
segment of `word` that starts at index `0` and ends at the index of the
first occurrence of `ch` (inclusive). If the character `ch` does not
exist in `word`, do nothing. For example, if `word = "abcdefd"` and `ch
= "d"`, then you should reverse the segment that starts at `0` and ends
at `3` (inclusive). The resulting string will be `"dcbaefd"`. Return the
resulting string.

```
word = "abcdefd", ch = "d"  ->  "dcbaefd"
word = "xyxzxe", ch = "z"   ->  "zxyxxe"
word = "abcd", ch = "z"     ->  "abcd"
```

**Constraints:** `1 <= word.length <= 250`; `word` consists of lowercase
English letters; `ch` is a lowercase English letter.

The arms are `fn reverse_prefix(word: String, ch: char) -> String`.

## Approaches

| file | mechanism |
|---|---|
| `reverse_prefix.kara` ★ | the letters collected into a `Vec[char]`, the first `ch` found by `position`, and the letters up to it swapped in place from both ends toward the middle; the `Vec` back to a `String` by `String.from_iter`. O(n) |
| `reverse_prefix_find.kara` | the byte offset of the first `ch` by `String.find`, the text up to it, `word[0..at + 1]`, walked back to front by `chars().rev()` and collected, and the rest pushed on by `push_str`. O(n) |
| `reverse_prefix_stack.kara` | the letters pushed onto a stack until `ch` is pushed, then popped off, which reverses them, before the letters after it; a word without `ch` is given back as it came. O(n) |
| `reverse_prefix_split.kara` | the first `ch` found by `char_indices`, the word cut just after it by `split_at`, and the two halves joined by `chain`, the first reversed, then collected. O(n) |
| `reverse_prefix_solution.kara` | a Rust solution as LeetCode's Rust users write it (`word.find(ch)`, `into_bytes`, `bytes[..=i].reverse()` and `String::from_utf8`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`dcbaefd
zxyxxe abcd`); five edges, `ch` first, which reverses only itself, `ch`
last, which reverses the whole word, `ch` twice, of which only the first
counts, one letter, and every letter `ch` (`abc cba baab q aaaa`); the
constraints' most, 250 letters, `ch` nowhere, `ch` only last, and random
letters of the whole alphabet, each answer's letter codes folded into
one number (`the most: 928713412 747715508 825403056`); and 3000 random
cases of 1 to 12 letters from a to e, `ch` from a to f so that it is
sometimes missing (`3000 random cases: 1188 changed, checksum
371995022`). `reverse_prefix.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, `word.find(ch)` and the slice
up to it reversed by `[::-1]`, agrees with it on all of 1500 random
words of 1 to 250 letters. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the find, stack and split arms and the harness check
clean as first written. The ★ arm's first version ended
`String.from_iter(letters)`, Rust's spelling, where Kāra's `from_iter`
takes an `Iterator`, not a collection (docs/library/iterators.md); check
refuses it with E0200, and `karac fix` adds `.into_iter()`, 1 fix. The
Rust solution takes 6 fixes by `karac fix`'s count, and its diff is:
`struct Solution;` to `struct Solution {}`; `word: String`, which the
body consumes by `into_bytes`, to `word: own String`; `word.find(ch)` to
`word.find(ch.to_string())`, as Kāra's `find` takes text;
`word.into_bytes()` to `word.bytes().to_vec()`; `String::from_utf8` to
`String.from_utf8`; and in the adapter `Solution::` to `Solution.`. Its
`bytes[..=i].reverse()` stands as written. Every arm's output matches on
the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the index of the first `ch` by a walk over the letters, then
each place of the answer filled in turn, a place up to that index taking
the letter as far before the index as the place is after the start,
every other place its own letter. It runs 2000 random cases of 1 to 10
letters from a to e, `ch` from a to f. Each arm meets six properties on
each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the answer holds the word's letters, each as often |
| P3 | asked again with the same `ch`, the answer comes back as it is, as a `ch` it holds now comes first |
| P4 | a letter the word lacks gives the word back |
| P5 | letters other than `ch`, one to three of x and y, put after the word come after the answer, untouched |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 219242407,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash; none of
the ten first written survived, so none was set aside.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the swaps stopped one letter short, leaving `ch` in place | P1 728, P3 410, P6 2912 |
| M2 | ★: the front end stepped two letters at a time | P1 303, P6 1212 |
| M3 | find: the text reversed up to `ch` but not taking it in, so it is lost | P1 1041, P2 1041, P3 486, P6 1041 |
| M4 | find: a word without `ch` given back empty | P1 959, P2 959, P4 2000, P5 959, P6 959 |
| M5 | stack: a word without `ch` given back as what was popped, which is nothing | P1 959, P2 959, P4 2000, P5 959, P6 959 |
| M6 | stack: the letters after `ch` pushed onto the stack, never given out | P1 901, P2 901, P3 728, P5 1041, P6 901 |
| M7 | split: the word cut just before `ch`, not after it | P1 728, P3 410, P6 728 |
| M8 | split: the halves joined the other way round | P1 890, P3 992, P5 1041, P6 890 |
| M9 | solution: the bytes reversed up to `ch` but not taking it in | P1 728, P3 410, P6 728 |
| M10 | solution: the last `ch` found by `rfind` in place of the first | P1 426, P3 262, P6 426 |

## Benchmarks

The bench draws ten words of 250 letters from the whole alphabet once
and makes 1000000 calls of the ★ arm, each on the word and the letter
the checksum so far picks, one letter of the answer, at a place the
checksum also picks, folded into it. Every call builds its answer
afresh: Kāra's and Rust's `Vec` of `char`, Go's `[]rune`, Python's list,
and C's copy of the bytes, which needs no decoding to 4-byte letters and
so does less work than the rest. Every implementation prints `1000000
calls: checksum 551819274`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.51 s against Rust's 0.71 s (0.72 s with
overflow checks on), C's 0.10 s and Go's 2.7 s; Python takes 4.5 s.
