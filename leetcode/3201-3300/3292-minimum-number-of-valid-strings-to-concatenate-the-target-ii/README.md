# 3292. Minimum Number of Valid Strings to Concatenate the Target II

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
5 * 10^4`, the input is generated such that `sum(words[i].length) <=
10^5`, `words[i]` consists only of lowercase English letters, `1 <=
target.length <= 5 * 10^4`, `target` consists only of lowercase English
letters.

## Approaches

The same problem as 3291 with a target ten times longer, so the arms
avoid walking a trie from every position: each finds, in about linear
time, the longest valid string starting or ending at every position.
Two facts carry them: a prefix of a valid string is valid, so a piece
can be cut anywhere short of that longest one, and the fewest pieces
for a prefix of the target never fall as the prefix grows.

| file | mechanism |
|---|---|
| `valid.kara` ★ | an Aho-Corasick automaton over the words in one flat `Vec[i64]` of moves, failure links filled breadth first; its state's depth is the longest valid string ending at each position, and from the end the longest last piece is cut each time. O(26 W + n) |
| `valid_hash.kara` | every word's prefixes as (length, two polynomial hashes) in a `Set`, the longest valid string starting at each position by binary search on its length, then the greedy jump-game sweep. O(W + n log n) |
| `valid_kmp.kara` | the prefix function of each word, a separator and the target, its largest value over the words the longest valid string ending at each position; the fewest pieces from the front, each one more than at that string's start, as an `Option[i64]`. O(words (W + n)) |
| `valid_z.kara` | the Z-function of each word, a separator and the target, for the longest valid string starting at each position; then a breadth-first search over a `VecDeque`, a pointer past every position already reached. O(words (W + n)) |
| `valid_solution.kara` | a Rust solution as LeetCode's Rust users write it: the Z-function of each word, `#` and the target in `usize`, then the greedy jump game; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (the target one of the words, and a target only single letters
make), on one line; a target of 50000 letters, the constraints' most,
against 20 random words of 5000 letters over two and over three
letters, and 50000 a's against the word of 5000 a's, on one line; then
2000 random cases of 1 to 4 words of 1 to 6 letters and a target of 1
to 12 over two or three letters, folded into a sum and a checksum.
`valid.py` mirrors the ★ arm, and its output is byte-identical.

```
[3, 2, -1, 1, 4]
[5460, 15502, 10]
2000 random cases: piece sum 2322, checksum 451957543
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

It prints `2000 cases, piece sum 1146: checksum 675542247, 60000 checks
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
| M1 | ★: every failure link to the root | P1 35, P5 15, P6 35 |
| M2 | ★: a new node as deep as its parent | P1 823, P6 823 |
| M3 | hash: the farthest reach not carried from earlier positions | P1 35, P5 15, P6 35 |
| M4 | hash: the words' prefixes hashed as plain sums | P1 514, P6 514 |
| M5 | kmp: a mismatch falling straight back to 0 | P1 24, P5 10, P6 24 |
| M6 | kmp: every piece one letter | P1 514, P6 514 |
| M7 | z: the search stopping one short of the reach | P1 823, P6 823 |
| M8 | z: only the last word's reach kept | P1 538, P3 286, P6 538 |
| M9 | solution: a stall never answered -1 | P1 1177, P6 1177 |
| M10 | solution: the target read from the separator | P1 823, P6 823 |

## Benchmarks

The bench runs the ★ arm on 12 cases of 20 words of 5000 letters over a
and b, the constraints' most, and a target of 50000 made of prefixes of
100 to 4999 letters of the words, all drawn before any is answered, in
all five languages. Every implementation prints `12 cases of 20 words
and 50000 letters: piece sum 238, checksum 829861899`.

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

Three arms of my own checked clean as written: the hash arm's `(h[k] *
base + c)` adding a `u8` to an `i64` with no cast, the prefix function
and the Z-function over a `Vec[u8]` with `and` short-circuiting the
bounds test before the index, and `fewest[j + 1 - ending[j]].map(|f| f +
1)` over `Vec[Option[i64]]`. The ★ arm drew one `lossless_cast` warning,
`(text[j] - b'a') as i64` used as an index, and `karac fix` dropped the
cast.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 27 fixes; a second run found nothing left. `struct Solution {}`
was added; `target.as_bytes()` and `w.as_bytes()` became `bytes()`;
`vec![0usize; n]` and `vec![0usize; m]` became `Vec.filled(n, 0)` and
`Vec.filled(m, 0)`; `let (mut l, mut r) = (0, 0)` became `let mut (l, r)
= (0, 0)`, and the same for `(ans, cur, nxt)`; `&&` became `and`; and in
the glue `&Vec<String>` and `&String` became `ref Vec[String]` and `ref
String`, `words.clone(), target.clone()` became `words, target` and the
closing `as i64` was dropped. `s.push(b'#')`, `s.extend_from_slice(t)`
and `(r - i).min(z[i - l])` passed as written.
