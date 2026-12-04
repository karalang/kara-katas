# 3110. Score of a String

You are given a string `s`. The **score** of a string is defined as the
sum of the absolute difference between the ASCII values of adjacent
characters.

Return the **score** of `s`.

```
s = "hello"  ->  13
s = "zaz"    ->  50
```

**Constraints:** `2 <= s.length <= 100`; `s` consists only of
lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `score.kara` ★ | the bytes zipped with their own tail (`skip(1)`), each pair's absolute difference summed. O(n) |
| `score_index.kara` | the letters collected into a `Vec[char]` and walked by index, each against the one before as code points. O(n) |
| `score_fold.kara` | one `fold` over the letters carrying the score and the letter before, `None` at the start. O(n) |
| `score_split.kara` | divide and conquer over the byte positions: each half's score plus the step across the cut, a recursion log n deep. O(n) |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes().windows(2)`, each pair's difference as `i32` made absolute and summed; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 200000
random letters, and the alphabet there and back 4000 times (200000
letters, every step 1); then 20000 random strings of 2 to 30 letters,
the scores summed and a checksum. The long cases run past the
constraints' 100 letters on purpose. `score.py` mirrors the ★ arm, and
its output is byte-identical.

```
13 50
1730605 199999
20000 random strings: score sum 2614271, checksum 348772268
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each letter's place is found by walking the alphabet
`"abc...z"` until it matches, and each pair of neighbours adds the
larger place minus the smaller. It draws 2000 random strings of 2 to
20 letters, all before any arm answers.

| | property |
|---|---|
| P1 | the score is the literal reading's |
| P2 | the string reversed: the same score |
| P3 | every letter mirrored, a for z, b for y: the same score |
| P4 | the string followed by its own reverse: twice the score |
| P5 | the first letter written twice: the same score |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, score sum 167677: checksum
734344637, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same strings, `abs(ord(a) -
ord(b))` over the neighbours, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each byte paired with the one two ahead | P1 1918, P4 1937, P5 1924, P6 1918 |
| M2 | ★: the differences summed with their signs | P1 1913, P2 1935, P3 1935, P4 1935, P6 1913 |
| M3 | index: the first pair skipped | P1 1924, P2 1795, P4 1924, P5 1924, P6 1924 |
| M4 | index: every letter measured from the first | P1 1843, P2 1751, P6 1843 |
| M5 | fold: the letter before never carried | P1 1999, P6 1999 |
| M6 | fold: the first letter counted from 'a' | P1 1917, P2 1935, P3 2000, P4 1917, P6 1917 |
| M7 | split: spans of two bytes scored 0 | P1 1990, P2 1097, P4 1097, P5 1285, P6 1990 |
| M8 | split: the step across the cut dropped | P1 1999, P6 1999 |
| M9 | solution: windows of three, the last pair never read | P1 1937, P2 1795, P4 1942, P6 1937 |
| M10 | solution: only the rising steps counted | P1 1913, P2 1935, P3 1935, P4 1935, P6 1913 |

## Benchmarks

The bench runs the ★ arm on 12 random strings of 1000000 letters,
built first, in all five languages, every score folded into the
checksum. Python's time is mostly building the strings. Every
implementation prints `12 strings of 1000000 letters: checksum
296524888`.

BENCHTAB

## Verification

All five arms print the same output as `score.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★ and split arms were first written with `s.as_bytes()`, as Rust
writes it; `karac check` names it E0236 (a string's bytes are
`.bytes()`, a `Slice[u8]`), with a machine fix. The split arm's helper
was first written `fn span(bytes: ref [u8], ..)`: `karac check` refuses
`[T]` with E0001 and names `Slice[T]`, but carries no machine fix, so
it was written by hand as `bytes: Slice[u8]`.

The fold arm is written as Rust writes it, `fold((0, None),
|(score, before), c| ..)` with `Some(b) => (c as i64 - b as i64).abs()`
inside. `karac check` first refused the cast with E0210 ("cannot cast a
value whose type nothing has fixed yet"), with no machine fix, although
the closure's own result `Some(c)` fixes the type and rustc accepts the
same text; the arm was annotated `|(score, before): (i64, Option[char]),
c|` to run. kara B-2026-12-04-63 judges such a cast once the body is
done, as Rust's deferred cast check does, and the annotation is gone.

The differential's mirrored letter was first written `c as u8`;
`karac check` refuses a `char` cast to `u8` (E_CHAR_AS_NARROW_INT) and
`karac fix` wrote `c as u32 as u8`.

LeetCode's Rust template, with the glue, took one `karac fix` run of 7
fixes; a second run found nothing left. `struct Solution {}` was added,
`s.as_bytes().windows(2)` became `s.bytes().windows(2).into_iter()`,
and in the glue `&String` became `ref String`, `Solution::` became
`Solution.`, and `Solution::score_of_string(s.clone()) as i64` lost its
clone and its cast: `Solution.score_of_string(s)`.
