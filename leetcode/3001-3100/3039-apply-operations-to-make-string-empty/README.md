# 3039. Apply Operations to Make String Empty

You are given a string `s`.

Consider performing the following operation until `s` becomes
**empty**:

- For **every** alphabet character from `'a'` to `'z'`, remove the
  **first** occurrence of that character in `s` (if it exists).

Return *the value of the string* `s` *right **before** applying the
**last** operation*.

```
s = "aabcbbca"  ->  "ba"
s = "abcd"      ->  "abcd"
```

**Constraints:** `1 <= s.length <= 5 * 10^5`; `s` consists only of
lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `empty.kara` ★ | each round takes one of every letter still there, so the last round takes exactly the letters seen the most times, each at its last place: the counts and last places found in one pass over `bytes()` into two `[0; 26]`, then a second pass keeps each letter of the largest count at its last place, in order. O(n) |
| `empty_rank.kara` | by rank: each place given how many of the same letter came before it, counted in a `Map[char, i64]` inside a `map` closure, the round that removes it; the answer is the places of the highest rank, read in order. O(n) |
| `empty_sorted.kara` | by sorting: the counts and last places in two `Map`s, the letters of the largest count paired with their last place, sorted with `sort_by_key`, and collected. O(n + 26 log 26) |
| `empty_backward.kara` | backwards: the counts first, then the string read from its end with `chars().rev()`, each letter of the largest count kept the first time it is met there, its last place; the kept letters reversed. O(n) |
| `empty_solution.kara` | a Rust solution as LeetCode's Rust users write it: counts and last places in two `[0; 26]` over `s.bytes()`, the letters of the largest count paired with their last place in a `Vec<(usize, u8)>`, sorted and mapped back to `char`s, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 500000
letters, LeetCode's most, the alphabet over and over, and 500000 times
`z`; then the letters left and a checksum over 20000 random strings of
1 to 5, 50 or 500 letters from the first 2, 5 or 26, each answer's
letters and length folded in. `empty.py` mirrors the ★ arm and its
output is byte-identical.

```
ba abcd
abcdefghijklmnopqrst z
20000 random strings: 30061 letters left, checksum 283973120
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the operation done over and over on a `Vec[char]`, for
every letter from `'a'` to `'z'` the first one there found with
`position` and removed, the string kept before each operation, until
nothing is left; the answer is the last string kept. It draws 2000
random strings of 1 to 12 letters from the first 2, 3 or 26, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every letter moved one along the alphabet: the answer moved the same way |
| P3 | every letter written twice where it stands: the same answer |
| P4 | the string written twice over: the same answer |
| P5 | the answer is not empty, and the answer's own answer is itself |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, 3632 letters left: checksum
217261449, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same strings gives the
same count and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each letter's first place kept, not its last | P1 127, P6 127 |
| M2 | ★: the letters one short of the most kept too | P1 722, P3 722, P4 722, P6 722 |
| M3 | rank: the places one rank short kept too | P1 1462, P3 1346, P4 1260, P6 1462 |
| M4 | rank: the ranks stopped at 1 | P1 988, P3 1462, P4 1462, P5 988, P6 988 |
| M5 | sorted: each letter's first place kept | P1 127, P6 127 |
| M6 | sorted: every letter seen kept | P1 1257, P6 1257 |
| M7 | backward: the kept letters not turned back | P1 685, P5 685, P6 685 |
| M8 | backward: a letter never marked taken | P1 1462, P3 2000, P4 2000, P6 1462 |
| M9 | solution: the letters never sorted by place | P1 488, P2 77, P6 488 |
| M10 | solution: every letter seen kept | P1 1257, P6 1257 |

## Benchmarks

The bench draws 10 strings of 500000 random letters, LeetCode's
longest, all first, then answers each 12 times by the ★ arm in all
five languages, each answer's letters and length folded into the
checksum. Every implementation prints `10 strings of 500000 letters, 12
rounds: checksum 671586237`.

BENCHTAB

## Verification

All five arms print the same output as `empty.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `count[b - b'a']`
indexed by a `u8` difference, `b as char` pushed onto a `String`, a
closure that reads and writes a `Map` from inside `map`, tuple patterns
in `filter` and `sort_by_key`, and `chars().rev()`. Both
`count.iter().max().unwrap()` compared with an `i64` as it is and
`*count.iter().max().unwrap()` passed.

LeetCode's Rust template took 11 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`s.bytes().enumerate()` became `s.bytes().iter().enumerate()`, as
Kāra's `bytes` gives a `Vec`; the two `(c - b'a') as usize` indices
lost their casts; `Vec<(usize, u8)>` became `Vec[(i64, u8)]`; the
`|&i|` lost its `&`; the `&String` parameter became `ref String`, and
`Solution::` took `.` with the `s.clone()` gone, as a parameter
borrows. `b'a' + i as u8`, `v.sort()` on the pairs and
`.map(|(_, c)| c as char).collect()` into a `String` passed as
written.
