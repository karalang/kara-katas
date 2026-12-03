# 3291. Minimum Number of Valid Strings to Concatenate the Target I

You are given an array of strings `words` and a string `target`. A
string `x` is called valid if `x` is a prefix of any string in `words`.
Return the minimum number of valid strings that can be concatenated to
form `target`. If it is not possible to form `target`, return `-1`.

```
words = ["abc","aaaaa","bcdef"], target = "aabcdabc"     ->  3
words = ["abababab","ab"], target = "ababaababa"         ->  2
words = ["abcdef"], target = "xyz"                       ->  -1
```

**Constraints:** `1 <= words.length <= 100`, `1 <= words[i].length <=
5 * 10^3`, the input is generated such that `sum(words[i].length) <=
10^5`, `words[i]` consists only of lowercase English letters, `1 <=
target.length <= 5 * 10^3`, `target` consists only of lowercase English
letters.

## Approaches

A prefix of a valid string is valid, so a piece starting at `i` can be
any length up to the longest valid string there: the arms either walk a
trie from each position or find that longest length and play a jump
game.

| file | mechanism |
|---|---|
| `valid.kara` ★ | a trie in one flat `Vec[i64]` of 26 children per node; from every position the fewest pieces reach, a walk along the target relaxing every position it passes. O(n L), L the longest walk |
| `valid_jump.kara` | the longest valid string at each position from a trie of `Vec[Vec[i64]]` rows, then the greedy jump-game sweep. O(n L) |
| `valid_z.kara` | the longest valid string at each position from the Z-function of each word, a separator and the target, then a breadth-first search in layers. O(words (W + n)) |
| `valid_hash.kara` | every word's prefixes as (length, two polynomial hashes) in a `Set`, the longest valid string at each position by binary search on its length, then a breadth-first search over a `VecDeque` with a pointer past every position already reached. O(W + n log n) |
| `valid_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `#[derive(Default)]` trie of `[Option<Box<Trie>>; 26]` children built with `get_or_insert_with`, and a dp over the target from the back; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (the target one of the words, and a target only single letters
make), on one line; a target of 5000 letters, the constraints' most,
against 20 random words of 1000 letters over two and over three
letters, and against the word of 1000 a's, on one line; then 2000
random cases of 1 to 4 words of 1 to 6 letters and a target of 1 to 12
over two or three letters, folded into a sum and a checksum.
`valid.py` mirrors the ★ arm, and its output is byte-identical.

```
[3, 2, -1, 1, 4]
[896, 1623, 5]
2000 random cases: piece sum 2510, checksum 765370623
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to cut the target into pieces, tried
recursively with nothing remembered, a piece allowed when some word
`starts_with` it, and the fewest pieces. It draws 2000 random cases of
1 to 3 words of 1 to 4 letters and a target of 1 to 8, over two or
three letters, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the answer is -1 or from 1 to the target's length |
| P3 | the words in reverse order: the same answer |
| P4 | the letters a and b swapped everywhere: the same answer |
| P5 | the target written twice: -1 stays -1, otherwise at most twice the answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 cases, piece sum 1026: checksum 295142556, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same cases, over every cut, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last piece's count written over, not the fewest kept | P1 364, P6 364 |
| M2 | ★: the walk from i starting one letter late | P1 878, P5 271, P6 878 |
| M3 | jump: a stall at the end of the last piece not caught | P1 1213, P6 1213 |
| M4 | jump: the farthest reach not carried from earlier positions | P1 27, P5 12, P6 27 |
| M5 | z: a copied z value not cut at the window's end | P1 242, P6 242 |
| M6 | z: the target read from the separator | P1 787, P6 787 |
| M7 | hash: a failed probe cutting the range one too far | P1 338, P5 197, P6 338 |
| M8 | hash: the search stopping one short of the reach | P1 787, P6 787 |
| M9 | solution: a piece not counted | P1 787, P2 787, P5 787, P6 787 |
| M10 | solution: the walk from i starting one letter late | P1 878, P5 271, P6 878 |

## Benchmarks

The bench runs the ★ arm on 35 cases of 20 words of 1000 letters and a
target of 5000, the constraints' most: 19 words a run of 500 to 999 a's
and then a's and b's at random, one a b and then the same, and the
target runs of up to 399 a's each ended by a b, so that the walks run
long. All are drawn before any is answered, in all five languages. Every
implementation prints `35 cases of 20 words and 5000 letters: piece sum
1828, checksum 889316072`.

BENCHTAB

## Verification

All five arms print the same output as `valid.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

The four arms of my own checked with no error as written; three drew a
`lossless_cast` warning, an `as i64` on a `u8`, such as `(text[j] -
b'a') as i64` used as an index or `c as i64` in a hash, which widens
implicitly, and `karac fix` dropped those casts (one in the ★ arm, one
in the jump arm, two in the hash arm). Kept as written: `b'a'` byte
literals, `word.bytes()` iterated, a `Set[(i64, i64, i64)]`, `while let
Some(i) = queue.pop_front()`, and an f-string with a quoted call inside,
`f"{"a".repeat(run)}..."`, in the bench.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 28 fixes; a second run found nothing left. The struct's
`[Option<Box<Trie>>; 26]` became `Array[Option[Trie], 26]`, the `Box`
dropped, and in `get_or_insert_with(|| Box::new(Trie::default()))` the
closure became `|| Trie.default()`; `#[derive(Default)]` and
`Trie::default()` (as `Trie.default()`) carried over; `struct Solution
{}` was added; `for w in &words` became `for w in ref words`, `&mut
root` `mut ref root`, `&root` `ref root` and `match &node.children[..]`
`match ref node.children[..]`; `target.as_bytes()` became
`target.bytes()`; `i32::MAX` became `i32.MAX` and `vec![inf; n + 1]`
`Vec.filled(n + 1, inf)`; and in the glue `&Vec<String>` and `&String`
became `ref Vec[String]` and `ref String`, `words.clone(),
target.clone()` became `words, target` and the closing `as i64` was
dropped. The `as usize` index casts and `f[i].min(1 + f[j + 1])` passed
as written.
