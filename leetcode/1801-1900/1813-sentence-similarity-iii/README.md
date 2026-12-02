# 1813. Sentence Similarity III

A sentence is a list of words separated by a single space, with no
leading or trailing spaces, and each word is made of English letters,
upper or lower case. Two sentences `sentence1` and `sentence2` are
similar if a sentence, perhaps empty, can be inserted inside one of
them, separated from its words by spaces, so that the two become equal.
Return `true` if `sentence1` and `sentence2` are similar, and `false`
otherwise.

```
sentence1 = "My name is Haley",  sentence2 = "My Haley"        ->  true
sentence1 = "of",                sentence2 = "A lot of words"  ->  false
sentence1 = "Eating right now",  sentence2 = "Eating"          ->  true
```

**Constraints:** `1 <= sentence1.length, sentence2.length <= 100`; both
are made of English letters and spaces, and their words are separated by
a single space.

The arms are `fn are_sentences_similar(sentence1: String, sentence2:
String) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `are_sentences_similar.kara` ★ | the shorter sentence can take a sentence inserted to become the longer one exactly when its words are a run of the longer one's first words followed by a run of its last words, so the words that agree from the front are counted, then those that agree from the back without counting a word of the shorter one twice, and the two counts must cover the shorter one. O(n) |
| `are_sentences_similar_deque.kara` | both sentences' words in a `VecDeque`: equal first words popped from both fronts, then equal last words from both backs, and the sentences similar when one of them runs out. O(n) |
| `are_sentences_similar_splits.kara` | every place the shorter sentence could be cut, tried in turn: its first `k` words must be the longer one's first `k` and the rest its last words, compared as slices of the two word lists. O(n^2) |
| `are_sentences_similar_recursive.kara` | a recursion over the two word lists as `Slice[Str]`: an empty list is inside the other, equal first words or equal last words are taken off both, and otherwise the sentences differ. O(n), as a slice of a slice is a view |
| `are_sentences_similar_solution.kara` | a Rust solution as LeetCode's Rust users write it (`split_whitespace()` into two `Vec<&str>`, `std::mem::swap` to put the shorter first, and the front and back runs counted), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`true
false true`); eight edges, the same sentence, a word inserted beside its
own copy, a word taken out of the middle, one word each and different,
the same letters in another case, the shorter one's words found only in
the wrong order, a front and a back that would overlap, and a front and
back of several words each (`true true true false false false true
true`); the constraints' most, two sentences of 97 characters alike but
for a word in the middle, and one that keeps only their ends (`the most:
97 false false`); and 3000 random pairs, a sentence of 1 to 8 words from
`a`, `b` and `A` and a second cut from it with a run of words taken out,
changed in one word half the time (`3000 random pairs: 2212 similar,
checksum 695533497`). `are_sentences_similar.py` mirrors the ★ arm, and
its output is byte-identical. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★, deque, splits and recursive arms check clean as
first written. The harness was first written with `let words = ["a",
"b", "A"];`, and drew from it with `(0..n).map(|_| words[next_random(mut
seed) % 3]).collect()` into a `Vec[Str]` and `short[at] =
words[next_random(mut seed) % 3]`. Nothing at the `let` names `Str`, so
its literals are `String`s (design.md § String literals), and check gave
4 errors, each at an element: `.as_str()` and `.clone()` offered at the
assignment, `.clone()` at the `collect`'s element, and the `collect`'s
`FromIterator` bound refused with no fix. `karac fix` wrote
`words[..].clone().as_str()`, a view of a temporary, and stopped on the
`collect` (B-2026-12-02-6, fixed at 34a1ff238a): the two refusals now
name the `let` and carry the annotation `words: Vec[Str]`, which `karac
fix` writes as its 1 fix, and the remedies at the elements wait for the
check after it. Check then refused every `next_random(mut seed)` after
the `collect` with E0516, "cannot mutably borrow `seed` while `long`
still holds a borrow of it": a `Vec[Str]` gathered through a closure
that writes `seed` was taken to hold that closure's borrow of the `i64`
(B-2026-12-02-5, fixed at 481dcce23d). A borrow of an `i64` is held only
by a reference to one or by a closure, and a `Vec[Str]` has room for
neither. The Rust solution takes 13 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added above the `impl`; `Vec<&str>` to
`Vec[Str]`, twice; `std::mem::swap(&mut a, &mut b)` to `swap(mut a, mut
b)`; `&&` to `and`, twice; and `Solution::` to `Solution.` in the
harness. `split_whitespace()` is Kāra as it stands. Every arm's output
matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: for each place `k` in the shorter sentence, the longer one's
words at that place are put in, and the sentence built is compared with
the longer one. It runs every pair of sentences of one to three words
from `a`, `b` and `A`, 1,521 pairs, and 500 random pairs of up to 10
words, one cut from the other as in the harness. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the answer does not depend on which sentence comes first |
| P3 | a sentence is similar to itself, and to itself with the other sentence's first word put at its end |
| P4 | the same word put in front of both sentences keeps the answer |
| P5 | similar sentences share their first word or their last |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,630 checks pass on every arm:
`2021 cases: checksum 393200346, 60630 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, running the statement read literally over the
same pairs, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. Each is the
first edit tried but M2: the first edit tried there compared every word
of the front run with the longer sentence's first word, which let the
run go past the longer sentence's end, and it crashed on the index.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the back run allowed to count words the front run took | P1 304, P3 2021, P6 1216 |
| M2 | ★: the front run stopped a word short of the shorter sentence's end | P1 156, P3 1314, P6 624 |
| M3 | deque: similar only when both run out | P1 495, P3 2021, P6 495 |
| M4 | deque: a last word compared with a first word | P1 217, P2 187, P5 12, P6 217 |
| M5 | splits: the rest compared with the longer one's middle, not its end | P1 253, P6 253 |
| M6 | splits: the cut before the first word never tried | P1 126, P4 126, P6 126 |
| M7 | recursive: similar only when both lists run out | P1 495, P3 2021, P6 495 |
| M8 | recursive: a last word taken off one list and a first off the other | P1 126, P2 236, P6 126 |
| M9 | solution: one word of the shorter left uncovered | P1 544, P5 136, P6 544 |
| M10 | solution: the front run stopped a word early | P1 156, P3 1314, P6 156 |

## Benchmarks

The bench builds 1000 pairs of sentences of up to 20 words once, as the
harness's random pairs are built, and makes `5 * 10^6` calls of the ★
arm, each pair drawn from the checksum so far and taken in either order.
It draws its sentences as the harness does, so it checks clean once
B-2026-12-02-5 is fixed, and not before. Every implementation prints
`5000000 calls: checksum 660957115`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 1.7 s, about level with Rust's 1.8 s (1.9 s with overflow
checks on); C takes 0.76 s, Go 2.5 s and Python 6.0 s.
