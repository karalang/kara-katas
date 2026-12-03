# 3271. Hash Divided String

You are given a string `s` of length `n` and an integer `k`, where `n`
is a multiple of `k`. Your task is to hash the string `s` into a new
string called `result`, which has a length of `n / k`. First, divide `s`
into `n / k` substrings, each with a length of `k`. Then, initialize
`result` as an empty string. For each substring in order from the
beginning: the hash value of a character is the index of that character
in the English alphabet (e.g., `'a' -> 0`, `'b' -> 1`, ..., `'z' ->
25`); calculate the sum of all the hash values of the characters in the
substring; find the remainder of this sum when divided by 26, which is
called `hashedChar`; identify the character in the English lowercase
alphabet that corresponds to `hashedChar`; append that character to the
end of `result`. Return `result`.

```
s = "abcd", k = 2  ->  "bf"
s = "mxz", k = 3   ->  "i"
```

**Constraints:** `1 <= k <= 100`, `k <= s.length <= 1000`, `s.length %
k == 0`, `s` consists only of lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `hash.kara` ★ | over the bytes, block by block: each byte's place `bytes[i] - b'a'` added up, the sum mod 26 added to `b'a'` and pushed as a `char`. O(n) |
| `hash_chunks.kara` | the characters cut into blocks with `chunks(k)`, each block mapped to its letter: the places summed with `map` and `sum`, mod 26, back to a `char` with `char.try_from`. O(n) |
| `hash_prefix.kara` | prefix sums of the letters' places, each block's sum a difference of two of them, its letter looked up in the alphabet. O(n) |
| `hash_running.kara` | one pass with a running sum kept mod 26, a letter emitted and the sum reset each time a block of `k` characters ends. O(n) |
| `hash_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s.as_bytes().chunks(k as usize)`, each block's places summed as `u32` with `sum::<u32>()`, mod 26, and back to a letter; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one letter a block, a block summing past 26, and the whole string
one block), on one line; then 1000 random letters, the constraints'
most, hashed with blocks of 1 and 10 (each folded to a hash) and of 100
and 1000 (printed), on one line; then 5000 random strings of 1 to 10
blocks of 1 to 10 letters, folded into a length sum and a checksum.
`hash.py` mirrors the ★ arm, and its output is byte-identical.

```
[bf, i, zyxw, yy, w]
502300388 506077058 kasvvgqlht z
5000 random strings: hash length sum 27157, checksum 616666708
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: `s` divided into its `n / k` substrings with
`substring`, each character's hash value found by its position in the
text `"abcdefghijklmnopqrstuvwxyz"`, their sum mod 26 looked up in that
text again, and the letter appended. It draws 5000 random strings of 1
to 8 blocks of 1 to 8 letters, all before any arm answers.

| | property |
|---|---|
| P1 | the result is the literal reading's |
| P2 | the result has `n / k` characters, every one a lowercase letter |
| P3 | blocks of one letter: the string itself |
| P4 | the string followed by its own reverse: the two results joined |
| P5 | the result hashed again in one block: the string hashed in one block |
| P6 | each arm agrees with at least three of the other four |

It prints `5000 strings, hash length sum 22191: checksum 480121763,
150000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings, with `str.index`
on the alphabet, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the block sum taken mod 25 | P1 4388, P3 2328, P6 4388 |
| M2 | ★: each block's first letter left out | P1 4978, P3 4999, P5 4734, P6 4978 |
| M3 | chunks: the block sum taken mod 27 | P1 4267, P2 647, P6 4267 |
| M4 | chunks: blocks one letter too long | P1 4326, P2 2150, P3 4915, P4 4069, P6 4326 |
| M5 | prefix: the block's start read at the block number | P1 3783, P4 4349, P5 3653, P6 3783 |
| M6 | prefix: every letter counted one place up | P1 5000, P3 5000, P5 5000, P6 5000 |
| M7 | running: the sum carried into the next block | P1 4314, P3 4911, P4 4819, P5 4170, P6 4314 |
| M8 | running: a block closed one letter early | P1 4351, P2 2697, P4 2900, P5 3690, P6 4351 |
| M9 | solution: the block sum taken mod 25 | P1 4388, P3 2328, P6 4388 |
| M10 | solution: each block's first letter skipped | P1 4978, P3 4999, P5 4734, P6 4978 |

M6 first set each prefix to the letter's own place, never accumulated.
A block's sum, a difference of two prefixes, then went negative and
indexed the alphabet below 0: a crash under both backends rather than a
kill, so it was replaced by the edit above.

## Benchmarks

The bench runs the ★ arm on 200 random strings of 1000 letters, the
constraints' most, each hashed with every block length that divides
1000, 16 rounds, all drawn before any is answered, in all five
languages. Each language builds a fresh result string per hash. Every
implementation prints `200 strings of 1000 letters, 16 block lengths, 16
rounds: hash length sum 7488000, checksum 919060286`.

BENCHTAB

## Verification

All five arms print the same output as `hash.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

I wrote the four arms of my own with Rust habits, and `karac fix`
carried them; a second run found nothing left in any. In the ★ arm (2
fixes) `s.as_bytes()` became `s.bytes()`, a `Slice[u8]`, and `(bytes[i]
- b'a') as i64` lost its cast, the widening from `u8` being implicit. In
the chunks arm (2 fixes) `.chunks(k)` gained the `.into_iter()` that
iterator adaptors need, and `char.from_u32(..).unwrap()` became
`char.try_from(..).ok().unwrap()`; the E0210 the closure's `c as i64`
had drawn ("cannot cast a value whose type nothing has fixed yet") was
gone after the two. The running arm took the same `char.try_from` fix.
The prefix arm checked clean as written. My first harness built its
random letters as `('a' as u32 + r as u32) as char`, which Kāra refuses
E_INT_AS_CHAR, as Rust does; it now casts a `u8`, `(b'a' + r as u8) as
char`, as both languages allow.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 10 fixes; a second run found nothing left. `struct Solution {}`
was added; `s.as_bytes()` became `s.bytes()`; `.chunks(k as usize)`
became `.chunks(k).into_iter()`; `|&b|` lost its `&`; `sum::<u32>()`
became `sum()`; and in the glue `&String` became `ref String`,
`Solution::` became `Solution.` and `s.clone()` became `s`, the clone
being redundant for a parameter that borrows. The `(b'a' + .. as u8) as
char` and the `as u32` per byte passed as written.
