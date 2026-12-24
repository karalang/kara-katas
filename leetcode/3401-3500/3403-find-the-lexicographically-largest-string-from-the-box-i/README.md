# 3403. Find the Lexicographically Largest String From the Box I

Alice has a string `word` and `numFriends` friends. In
each round, `word` is split into `numFriends` non-empty
parts in some way, and every part goes into a box. After
all rounds, find the lexicographically largest string in
the box.

```
word = "dbca", numFriends = 2  ->  "dbc"
word = "gggg", numFriends = 4  ->  "g"
```

**Constraints:** `1 <= word.length <= 5000`; `word`
consists only of lowercase English letters;
`1 <= numFriends <= word.length`. Each arm is
`fn answer_string(word: String, num_friends: i64) -> String`
(the solution arm as `Solution.answer_string`; the brute
arm as `answer_string_brute`). A piece can have at most
`limit = n - num_friends + 1` letters, since the other
friends each need at least one, and for
`num_friends > 1` the best piece starting at position `i`
is `word[i..min(n, i + limit)]`; with one friend the only
piece is the whole word.

## Approaches

| file | mechanism |
|---|---|
| `find_the_lexicographically_largest_string_from_the_box_i.kara` ★ | the largest suffix, cut to `limit`: a two-pointer scan (candidates `i` and `j` with a matched run of `k` letters, the loser jumps past the run) finds the lexicographically largest suffix in one pass over the bytes, and the answer is its first `limit` letters as one string slice -- any other candidate is a prefix of a smaller suffix, already smaller where it first differs, and a candidate having the whole largest suffix as a proper prefix would itself be a larger suffix |
| `find_the_lexicographically_largest_string_from_the_box_i_solution.kara` | the Solution template's arm: spell out every candidate `word[i..min(n, i + limit)]` for `i` in `0..n` with an iterator closure and take the `max` over the strings themselves |
| `find_the_lexicographically_largest_string_from_the_box_i_brute.kara` | every split enumerated literally: the recursion chooses where the next piece ends (leaving at least one letter per part still to come), keeps the largest piece seen, and recurses on the rest, the last part taking what remains |
| `differential.kara` | the three arms against an all-substrings oracle (every substring of length at most `limit`, largest wins), nine more properties |

Idiomatic probing notes. String slicing and comparison
carry all three arms: `word[i..min(n, i + limit)].to_string()`
builds a candidate, `piece > *best` compares pieces as
strings, the solution arm's
`(0..n).map(|i| word[i..min(n, i + limit)].to_string()).max()`
folds `String`s directly, and the brute recursion threads
the word as `ref String` with the box as `mut ref String`
at depth 5000 on the big case. One ownership note, not a
gap: a bare `word: String` parameter borrows, so the
one-friend early return is `return word.clone();` (the
compiler's own diagnostic suggests exactly that, or
`own String`, which would change the prescribed
signature). No feature gap is filed.

All three arms print the same 3 lines: the examples above
plus `a/1`, `z/1`, `ab/1`, `ab/2`, `ba/2`, `abc/2`,
`abc/3`, `cba/2`, `aaaa/2`, `aaaa/4`, `dbca/1`, `dbca/4`,
`azby/2` and `yaza/3`
(`dbc g a z ab b b c c cb aaa a dbca d zby za`); a big
case, the alphabet cycled to 5000 letters with
`num_friends = 5000`, so every piece is a single letter
and the answer is the largest letter present
(`big case: z`) -- the brute arm stays linear there
because every cut is forced; and 2000 random cases from
the LCG (1..12 letters over the first 1..4 letters of the
alphabet, `num_friends` in `1..n`, small so the brute
arm's split enumeration stays cheap)
(`2000 random cases: checksum 163366358`). The checksum
folds each answer's length, then its bytes one at a time,
as `check = (check * 131 + got) % 1000000007`.
`find_the_lexicographically_largest_string_from_the_box_i.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and an
all-substrings oracle: every substring of length at most
`limit`, largest wins -- no arm enumerates substrings of
all lengths (the star cuts the largest suffix, the
solution takes one candidate per start, the brute walks
the splits), and a substring shorter than `limit` that
does not reach the end is a proper prefix of the
candidate at its start, so for `num_friends > 1` the
substring maximum is a piece. 1500 random cases from the
LCG (1..12 letters over the first 1..4 letters,
`num_friends` in `1..n`).

| | property |
|---|---|
| P1 | the three arms equal the all-substrings oracle |
| P2 | one friend takes the whole word |
| P3 | `n` friends take single letters, so the answer is the largest letter |
| P4 | the answer is a substring, of length in `1..=limit`, and either `limit` long or a suffix |
| P5 | the answer is non-increasing in `num_friends` from two friends up (the one-friend step is the exception) |
| P6 | shifting every letter up by 5 shifts the answer the same way |
| P7 | attainment and maximality over the candidates literally: some candidate equals the answer, none beats it |
| P8 | with more than one friend the answer starts with the largest letter of the word |
| P9 | a constant word answers its letter repeated `limit` times |
| P10 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum 371605564,
24000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random words from the
LCG (length 4500..5000 over the full alphabet,
`num_friends = n / 2`, so the cut is about half the
word), folding each answer's byte sum into the checksum.
Every implementation prints
`2000 random cases: checksum 909700573`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation.

BENCHTAB

Measured by hand under the build lock (load average about
1.8 throughout, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians
of 5 runs: Kara 67 ms, Rust 50 ms (55 ms with overflow
checks on), C 93 ms, and Python 7.3 s. The Go mirror is
written but untested -- no Go toolchain on this machine.
