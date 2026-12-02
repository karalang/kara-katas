# 1897. Redistribute Characters to Make All Strings Equal

You are given an array of strings `words` (0-indexed). In one operation,
pick two distinct indices `i` and `j`, where `words[i]` is a non-empty
string, and move any character from `words[i]` to any position in
`words[j]`. Return `true` if you can make every string in `words` equal
using any number of operations, and `false` otherwise.

```
words = ["abc","aabc","bc"]   ->  true
words = ["ab","a"]            ->  false
```

**Constraints:** `1 <= words.length <= 100`, `1 <= words[i].length <=
100`, `words[i]` consists of lowercase English letters.

The arms are `fn make_equal(words: Vec[String]) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `make_equal.kara` ★ | a move takes any letter anywhere, so the words can be made equal exactly when each letter's count splits into as many equal parts as there are words; each letter counted in an array of 26. O(total letters) |
| `make_equal_sorted.kara` | every letter in one list, sorted, so each letter is a run, and every run's length split evenly. O(L log L) |
| `make_equal_map.kara` | each letter counted in a `Map[char, i64]`, and every count split evenly. O(total letters) |
| `make_equal_iter.kara` | for each letter of the alphabet, its count over every word by one iterator chain, `(b'a'..=b'z').all(..)`. O(26 * total letters) |
| `make_equal_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ count over a `[0usize; 26]`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`true
false`); six edges, one word, two different letters, the same letters in
another order, four a's over two words, three equal words, and one
letter short of three (`true false true true true false`); the
constraints' most, 100 words of 100 a's, the same with the last letter a
b, and 100 rotations of one word of 100 letters (`the most: true false
true`); and 3000 random cases of 1 to 6 words over the letters a, b and
c, each dealt from copies of one word and half of them with a letter
redrawn (`3000 random cases: 2174 that deal out evenly, checksum
242134313`). `make_equal.py` mirrors the ★ arm, and its output is
byte-identical; Python's search of every common word the letters could
make agrees with it on 3000 more random cases. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the sorted and map arms and the harness check clean as
first written. The ★ arm takes one fix, from a warning: `(b - b'a') as
i64` widens implicitly, so the cast is dropped (`W0310`). The iter arm
takes one, from an error: `w.bytes()` is a slice, and its adaptors need
`.iter()` first (`E0236`). The Rust solution takes 10 fixes by `karac
fix`'s count, and its diff is: `struct Solution {}` added; `Vec<String>`
to `Vec[String]` twice; `[0usize; 26]` to `[0; 26]`; `for w in &words`
to `for w in ref words`; `(b - b'a') as usize` to `b - b'a'`; `|&c|` to
`|c|`; and in the harness, `Solution::` to `Solution.`. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a move takes any letter of one word to any place in another,
so the words can be made equal exactly when some word, written out once
for each of them, holds the same letters they do, and every word of the
right length over the letters a to c is tried as that common word. It
runs 2000 random cases drawn as the harness draws them. Each arm meets
six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the words in reverse order, each written backwards, give the same answer |
| P3 | every word written twice, doubling both the letters and the words, gives the same answer |
| P4 | one move of the statement's own, the first word's first letter to the end of the last word, changes nothing |
| P5 | a word of a letter no other word holds, added, leaves the letters uneven |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 574018451, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The first M8
tried, each letter's count taken over the other letters, `b != letter`,
survived, and is equivalent on every case here: a letter no word holds
puts the total itself among the counts, and then every letter's count
splits evenly exactly when the rest do. It needs all 26 letters to tell
apart, and was replaced by the edit below.

| | edit | failures by property |
|---|---|---|
| M1 | ★: every count taken to split in two, whatever the number of words | P1 660, P3 1144, P6 2640 |
| M2 | ★: the letter z counted as an a | P5 145 |
| M3 | sorted: the last run never checked | P5 63 |
| M4 | sorted: the letters left unsorted, so one letter can make several runs | P1 666, P3 211, P4 59, P6 666 |
| M5 | map: a letter's first sighting counted twice | P1 1211, P3 353, P5 182, P6 1211 |
| M6 | map: one even count taken to be enough | P1 228, P5 338, P6 228 |
| M7 | iter: the letter z never counted | P5 63 |
| M8 | iter: each word counting a letter at most once | P1 615, P4 86, P6 615 |
| M9 | solution: each letter only marked as seen, not counted | P1 1163, P3 305, P6 1163 |
| M10 | solution: a letter that appears at least once per word taken as even | P1 89, P6 89 |

M2, M3 and M7 are killed by P5 alone. Each mishandles one letter, the z
or the last run, and the random cases hold no z, while a redrawn letter
makes two counts uneven, never one, so the other still shows; only the
added `z` is a single uneven letter.

## Benchmarks

The bench builds 20 lists of 100 words of 100 letters, the constraints'
most, once: each list is 100 shuffles of one word of 100 random letters,
and every second list has one letter redrawn. It makes 20000 calls of
the ★ arm, each call's list drawn from the checksum so far. Each call is
handed the list itself, not a copy. It checks clean as first written.
Every implementation prints `20000 calls: checksum 699676432`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.17 s against Rust's 0.17 s (0.18 s with overflow checks
on), C's 0.10 s and Go's 0.20 s; Python takes 10.6 s.
