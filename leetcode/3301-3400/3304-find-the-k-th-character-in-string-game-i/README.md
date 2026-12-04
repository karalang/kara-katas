# 3304. Find the K-th Character in String Game I

Alice starts with the word `"a"`. Each operation takes every character
of the word, moves it on to the next letter of the alphabet, and
appends the result to the word: `"c"` becomes `"cd"` and `"zb"` becomes
`"zbac"`, since `'z'` moves on to `'a'`. After enough operations the
word has at least `k` characters. Return its `k`-th character.

```
k = 5   ->  "b"     (word "abbcbccd")
k = 10  ->  "c"
```

**Constraints:** `1 <= k <= 500`.

## Approaches

| file | mechanism |
|---|---|
| `character.kara` ★ | the character at 0-based index `k - 1` was shifted once for each 1 bit of `k - 1`, so `(k - 1).count_ones() % 26` letters on from `'a'`. O(1) |
| `character_build.kara` | the game played out on a `Vec[u8]`, each shifted copy made by `.map(..).collect()` and appended with `extend`. O(k) |
| `character_halves.kara` | recursion by halves: past the largest power of two below `k`, the letter is the one at `k - half` moved on by one. O(log k) |
| `character_bits.kara` | the 1 bits cleared one at a time with `x & (x - 1)`, and the letter taken from a `Str` constant of the alphabet with `.chars().nth(..)`. O(log k) |
| `character_solution.kara` | a Rust solution as LeetCode's Rust users write it: the word kept as offsets in a `vec![0u8]`, each operation pushing every offset plus one, modulo 26; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and two more
(`k = 1` and `k = 500`, the constraints' most), on one line; then every
`k` from 1 to 500 folded into a checksum, with how often each letter
comes up. `character.py` mirrors the ★ arm, and its output is
byte-identical.

```
[b, c, a, h]
k from 1 to 500: checksum 155634468, a=1 b=9 c=36 d=84 e=126 f=126 g=82 h=31 i=5
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a `String` that starts as `"a"` and, while it is shorter
than `k`, has a copy with every letter moved on appended, then its
`k`-th letter. It runs every `k` from 1 to 500.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | a letter from `'a'` to `'i'`: `k - 1` below 512 has at most nine 1 bits |
| P3 | `k + 256`, for `k` up to 256: the letter after the answer for `k` |
| P4 | `2k - 1`: the same letter as for `k` |
| P5 | `2k`: the letter after the answer for `k` |
| P6 | each arm agrees with at least three of the other four |

It prints `k from 1 to 500: checksum 155634468, 15000 checks over 5
arms: 0 failures` under every lane in Verification; the checksum is the
literal reading's, the same as the ★ arm's line. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the 1 bits of k counted, not of k - 1 | P1 375, P3 1, P4 250, P5 500, P6 375 |
| M2 | ★: the letters counted from 'b' | P1 500, P2 5, P6 500 |
| M3 | build: each copy moved on by two letters | P1 499, P2 244, P3 256, P5 500, P6 499 |
| M4 | build: the letter read at half the index | P1 250, P4 250, P5 250, P6 250 |
| M5 | halves: the first letter 'b' | P1 500, P2 5, P6 500 |
| M6 | halves: the second half moved on by two | P1 499, P2 244, P3 256, P5 500, P6 499 |
| M7 | bits: each cleared bit counted twice | P1 499, P2 244, P3 256, P5 500, P6 499 |
| M8 | bits: the bits of k, not k - 1 | P1 375, P3 1, P4 250, P5 500, P6 375 |
| M9 | solution: the copy pushed unshifted | P1 499, P3 256, P5 500, P6 499 |
| M10 | solution: the letter read at k / 2 | P1 125, P3 1, P4 125, P5 250, P6 125 |

## Benchmarks

The bench runs the ★ arm on every `k` from 1 to 500, the constraints'
range, 36000 times over, in all five languages. Every implementation
prints `36000 rounds of k from 1 to 500: checksum 500353087`. The work
is a population count and a modulo per call, so this measures call and
loop overhead more than the algorithm.

BENCHTAB

## Verification

All five arms print the same output as `character.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★ and build arms checked clean as written: `(k - 1).count_ones()`
on an `i64`, `b'a' + shifts as u8` cast to `char`, and a `Vec[u8]`
grown by `extend` with a mapped copy of itself.

Two arms took one fix each from `karac fix`. In the halves arm, `before
as u8` on a `char` was refused E_CHAR_AS_NARROW_INT, since a Unicode
scalar does not fit in 8 bits, and the fix wrote `before as u32 as u8`.
In the bits arm, `const ALPHABET: &str` was refused E0001 as Rust's
borrowed string, and the fix wrote `Str`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 4 fixes; a second run found nothing left. `struct Solution {}`
was added; `vec![0u8]` became the list literal `[0u8]`, which `push`
then grows; `word[(k - 1) as usize]` lost its cast; and `Solution::`
became `Solution.`. `(word.len() as i32) < k`, `word.push((word[i] + 1)
% 26)` inside a loop that reads `word[i]`, and `(b'a' + ..) as char`
passed as written.
