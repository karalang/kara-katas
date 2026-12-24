# 3406. Find the Lexicographically Largest String From the Box II

Alice has a string `word` and `numFriends` friends. In
each round, `word` is split into `numFriends` non-empty
parts in some way, and every part goes into a box. After
all rounds, find the lexicographically largest string in
the box.

```
word = "dbca", numFriends = 2  ->  "dbc"
word = "gggg", numFriends = 4  ->  "g"
```

**Constraints:** `1 <= word.length <= 2 * 10^5`; `word`
consists only of lowercase English letters;
`1 <= numFriends <= word.length`. Each arm is
`fn answer_string(word: String, num_friends: i64) -> String`
(the solution arm as `Solution.answer_string`; the brute
arm as `answer_string_brute`). A piece can have at most
`limit = n - num_friends + 1` letters, since the other
friends each need at least one, and for
`num_friends > 1` the best piece starting at position `i`
is `word[i..min(n, i + limit)]`; with one friend the only
piece is the whole word. The problem is kata 3403 (Box I)
at forty times the length, so the star arm is the linear
one and the other two are kept honest about where they
stop scaling.

## Approaches

| file | mechanism |
|---|---|
| `find_the_lexicographically_largest_string_from_the_box_ii.kara` ★ | the largest suffix, cut to `limit`: a two-pointer scan (candidates `i` and `j` with a matched run of `k` letters, the loser jumps past the run) finds the lexicographically largest suffix in one pass over the bytes, and the answer is its first `limit` letters as one string slice -- any other candidate is a prefix of a smaller suffix, already smaller where it first differs, and a candidate having the whole largest suffix as a proper prefix would itself be a larger suffix |
| `find_the_lexicographically_largest_string_from_the_box_ii_solution.kara` | the Solution template's arm: with more than one friend the answer starts with the largest letter of the word, so spell out only the candidates `word[i..min(n, i + limit)]` starting at that letter -- an iterator closure filters the starts, builds each candidate, and takes the `max` over the strings themselves; worst case quadratic on a constant word, where every start survives the filter |
| `find_the_lexicographically_largest_string_from_the_box_ii_brute.kara` | every split enumerated literally, on an explicit stack of `(start, parts_left)` pairs: popping an entry tries every end for the next piece (leaving at least one letter per part still to come), keeps the largest piece seen, and pushes the rest, the last part taking what remains |
| `differential.kara` | the three arms against an all-substrings oracle (every substring of length at most `limit`, largest wins), nine more properties |

Idiomatic probing notes. String slicing and comparison
carry all three arms: `word[i..min(n, i + limit)].to_string()`
builds a candidate, `piece > best` compares pieces as
strings, and the solution arm's
`(0..n).filter(|i| b[i] == top).map(|i| word[i..min(n, i + limit)].to_string()).max()`
folds `String`s directly, with
`word.bytes().iter().max()` finding the largest letter.
The brute arm's worklist is a `Vec[(i64, i64)]` drained by
`while let Some((start, parts_left)) = stack.pop()`. One
ownership note, not a gap: a bare `word: String`
parameter borrows, so the one-friend early return is
`return word.clone();`. One limitation found by probing,
documented rather than routed around silently: the
recursive form of the brute enumeration (kata 3403's
brute arm, `collect_pieces(word, start, parts_left, mut best)`
recursing once per part) stack-overflows under
`karac __mir-run` at this kata's constraint scale -- repro:
the alphabet cycled to 200000 letters with
`num_friends = 200000`, whose forced split is 200000
calls deep, aborts with `fatal runtime error: stack
overflow` (the runtime note itself suggests raising
`ulimit -s` or making the recursion iterative). That is
why the brute arm above enumerates on an explicit `Vec`
stack; no other feature gap is filed.

All three arms print the same 3 lines: the examples above
plus `a/1`, `z/1`, `ab/1`, `ab/2`, `ba/2`, `abc/2`,
`abc/3`, `cba/2`, `aaaa/2`, `aaaa/4`, `dbca/1`, `dbca/4`,
`azby/2` and `yaza/3`
(`dbc g a z ab b b c c cb aaa a dbca d zby za`); a big
case at the constraint scale, the alphabet cycled to
200000 letters with `num_friends = 200000`, so every
piece is a single letter and the answer is the largest
letter present (`big case: z`) -- the brute arm stays
linear there because every cut is forced; and 2000 random
cases from the LCG (1..12 letters over the first 1..4
letters of the alphabet, `num_friends` in `1..n`, small
so the brute arm's split enumeration stays cheap)
(`2000 random cases: checksum 650954030`). The checksum
folds each answer's length, then its bytes one at a time,
as `check = (check * 131 + got) % 1000000007`.
`find_the_lexicographically_largest_string_from_the_box_ii.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and an
all-substrings oracle: every substring of length at most
`limit`, largest wins -- no arm enumerates substrings of
all lengths (the star cuts the largest suffix, the
solution takes the max over one candidate per
largest-letter start, the brute walks the splits), and a
substring shorter than `limit` that does not reach the
end is a proper prefix of the candidate at its start, so
for `num_friends > 1` the substring maximum is a piece.
1500 random cases from the LCG (1..12 letters over the
first 1..4 letters, `num_friends` in `1..n`).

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

All 24,000 checks pass: `1500 cases: checksum 637654941,
24000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 random words from the
LCG (length 45000..50000 over the full alphabet,
`num_friends = n / 2`, so the cut is about half the
word), folding each answer's byte sum into the checksum.
Every implementation prints
`200 random cases: checksum 300077301`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation.

BENCHTAB


Measured by hand under the build lock (load average
about 0.9 at the start and 1.3 at the end, so the
medians are soft), one warmup run then medians of 5
runs: Kara 65 ms, Rust 49 ms, C 93 ms, and Python 7.2 s (median of 3).
The Go mirror is written but untested -- no Go toolchain
on this machine.

The Go mirror is written but untested -- no Go toolchain
on this machine.
