# 3582. Generate Tag for Video Caption

You are given a string `caption`
representing the caption for a video.
Generate a tag for the video by
combining all the words in the caption
into a single camelCase string prefixed
with `'#'`. The first word is all
lowercase; in every later word the first
letter is uppercase and the remaining
letters are lowercase. Remove every
character that is not a letter, except
the leading `'#'`, and truncate the
result to 100 characters.

```
caption = "Leetcode daily streak achieved"
    -> "#leetcodeDailyStreakAchieved"
caption = "can I Go There"
    -> "#canIGoThere"
caption = 101 copies of 'h'
    -> '#' followed by 99 copies of 'h'
```

In the first example the words are
`Leetcode`, `daily`, `streak` and
`achieved`: the first lowercases whole
and each later word contributes a
capital followed by lowercase. In the
second, `I` is a one-letter later word,
so it stays uppercase, and `Go` and
`There` re-case to `Go` and `There`
behind the lowercase `can`. In the
third, the single word would give `'#'`
plus 101 letters, and truncation to 100
characters cuts it to `'#'` plus 99.

**Constraints:** `1 <= caption.length <=
150`, and `caption` consists only of
English letters and spaces. Each arm is
`fn generate_tag(caption: String) ->
String` (the solution arm as
`Solution.generate_tag`; the brute arm
as `generate_tag_brute`). Spaces may
lead, trail or repeat: empty split
pieces are not words, so they contribute
nothing and never make the first real
word a "later" word -- a caption of
spaces alone answers `"#"`. Every arm
handles that the same way, and the
harness and differential pin it.

## Approaches

The whole problem is deciding, for each
letter, whether it is uppercased:
exactly the first letter of each word
after the first. Everything else is
lowercased, spaces vanish, and the tag
stops at 100 characters. The arms differ
in how they find those word-initial
letters. The star arm carries two flags
through one scan -- whether the previous
character was a letter, and whether any
word has contributed yet -- and stops
scanning at the truncation limit. The
Solution arm splits the caption into
words first, transforms each word, joins
them behind `'#'` and truncates at the
end. The brute arm applies the rules one
at a time as separate string rebuilds,
so the differential can check all three
against an oracle that decides each
letter's case from its position alone.

| file | mechanism |
|---|---|
| `generate_tag.kara` ★ | single-pass char scan: `in_word` (previous character was a letter) marks word-initial letters and `seen_word` (an earlier word contributed) marks later words, so a letter is uppercased exactly when it is initial and `seen_word` holds; spaces only clear `in_word`, and the scan breaks once the tag reaches 100 characters; `O(n)` time |
| `generate_tag_solution.kara` | the Solution template's arm: `split_whitespace()` into words (empty pieces dropped, so repeated/leading/trailing spaces are inert), first word `to_lowercase()` whole, each later word first letter `to_ascii_uppercase()` plus `w[1..].to_lowercase()`, `join("")` behind `'#'`, then `truncate(100)`; `O(n)` time and space |
| `generate_tag_brute.kara` | the statement literally, one rule at a time, rebuilding the string at every step: split into words by hand (current word rebuilt letter by letter), fix each word's case by rebuilding it, combine the words rebuilding at every word, prefix `'#'` by rebuilding, remove non-letters except the leading `'#'` by rebuilding the survivors, truncate to 100 by rebuilding the prefix; no flags across rules, no `split_whitespace`, no early stop; `O(n^2)` character copies |
| `differential.kara` | the three arms against an independent oracle (positional characterisation over a `Vec[char]`: a letter is uppercased exactly when it is word-initial -- first character or preceded by a non-letter -- and some letter occurs earlier in the caption, rescanning the prefix at every position; no scan flags, no word split, no rebuilds), eighteen properties in all, and an exhaustive sweep of every string over `{'a', 'B', ' '}` of length 1..6 plus the structured harness cases |

Idiomatic probing notes. Probed and
working as written:
`caption.split_whitespace()` (drops
empty pieces -- on `"  Hello   WORLD
again "` it yields exactly `Hello`,
`WORLD`, `again`), `caption.split(" ")`
(keeps the empty pieces: the same
caption yields eight pieces, five of
them empty), iterating either split
directly, `.enumerate()` over
`split_whitespace()`, collecting
`split_whitespace()` into a
`Vec[String]` via `.map(|p|
p.to_string()).collect()`,
`w.to_lowercase()` and
`s.to_uppercase()` on strings,
`w[1..].to_lowercase()` on a slice,
`w.chars().next().unwrap()`,
`c.to_ascii_uppercase()` /
`c.to_ascii_lowercase()` and also
`c.to_uppercase()` / `c.to_lowercase()`
on a `char`, `c.is_ascii_alphabetic()`,
`c.is_ascii_uppercase()`,
`c.is_ascii_lowercase()`,
`c.is_alphabetic()` and
`c.is_whitespace()`, `parts.join("")`,
`String.new()` with `push` / `push_str`,
mutating `out.truncate(100)`, and
`chars().skip(1).collect()` /
`chars().take(100).collect()` into a
`String` where the target type is known.
Gaps, exact: the character spelling
`s.split(' ')` fails with `error[E0200]:
expected 'Str', found 'char': write it
as the string literal " "` (the
diagnostic itself suggests the working
form); there is no capitalise helper --
`"hello".capitalize()` fails with
`error[E0236]: no method 'capitalize' on
type 'String'`, so the Solution arm
spells a capitalised word as first
letter plus lowered rest; collecting
straight into `println`,
`println(s.chars().take(5).collect())`,
fails with `error[E0238]: cannot infer
type parameter 'C' ... bind the result
with a type annotation`, so collects are
bound with `: String` first; and moving
elements out of a `Vec[String]` with a
bare `for s in extras` fails with
`error[borrow_projection_copy]: cannot
move 's': it borrows its value ...
iterate with '.into_iter()'`, so the
harness writes `extras.into_iter()`.
`truncate` returns `()`, so it is a
statement, not an expression. No silent
workarounds were needed.

All three arms print the same 3 lines.
The first line is the three examples
above plus extras, in order: `'a'` and
`'A'` (a single letter, lowercased);
`'HELLO WORLD'` (both words re-cased);
`'hello'` (one word); `'a b c'` (single-
letter words: only the first stays
lowercase); `'  hello WORLD  again '`
with leading, repeated and trailing
spaces (`'#helloWorldAgain'` -- empty
split pieces contribute nothing); one
space and three spaces (no words at all,
just `'#'`); `'AbC dEf G'` (mixed case
in every word); `'z Z'`; `'Aa Bb Cc'`;
and three generated boundary cases -- 99
copies of `'a'` (the tag is exactly 100
characters, nothing cut), 100 copies of
`'a'` (one letter cut), and 98 copies of
`'a'` followed by `' Bcdef'` (the
capital `'B'` is the 100th character and
the rest of its word is cut). Tags
contain no spaces, so the space-
separated line stays unambiguous:
`#leetcodeDailyStreakAchieved
#canIGoThere #hhhhhhhhhhhhhhhhhhhhhhhhhh
hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh
hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh #a #a
#helloWorld #hello #aBC #helloWorldAgain
# # #abcDefG #zZ #aaBbCc #aaaaaaaaaaaaaa
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
aaaaa #aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
aaaaaaaaaaaaaaaaaaaaaaaaaa #aaaaaaaaaaaa
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
aaaaaaB`; a big case folding every
string over `{'a', 'B', ' '}` of length
1..6 (1092 captions, so leading,
repeated and trailing spaces and both
cases occur in every arrangement), plus
structured captions at lengths 1, 2, 50,
98, 99, 100, 101, 120 and 150 in five
patterns (all `'h'`, all `'H'`, the
cycle `'AbC dEf '`, the single-letter-
word cycle `'a B c D '`, and a long
lowercase word, a space, then a long
uppercase word), so truncation is
exercised from both sides (`big case:
checksum 221853655`); and 1000 random
captions from the LCG (seed `3582`:
length uniform in 1..150, then each
character from one draw `t` -- a space
when `t % 8 == 0`, otherwise the letter
`(t / 8) % 26`, uppercase exactly when
`(t / 208) % 2 == 1` -- so spaces, both
cases and truncation all occur often)
(`1000 random cases: checksum
911427588`). A string result folds into
a checksum as its length, then each
character's code (`'#'` is 35,
`'A'..'Z'` are 65..90, `'a'..'z'` are
97..122), every step folding as `check =
(check * 131 + got % 1000000007 + 1) %
1000000007`, the same fold in every arm,
the mirror, the differential and the
bench. `generate_tag.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: no scan flags (the star arm), no
split into words (the Solution arm), no
rule-by-rule rebuilds (the brute arm).
It works on the caption as a `Vec[char]`
and decides each letter's case
positionally -- a letter is uppercased
exactly when it is word-initial (first
character, or preceded by a non-letter)
and some letter occurs earlier in the
caption, so its word is not the first --
rescanning the prefix for that earlier
letter at every position; every other
letter is lowercased. Cases are 1000
random captions from the LCG (seed
`3582`, the same generation as the
harness), plus an exhaustive sweep of
every string over `{'a', 'B', ' '}` of
length 1..6, the structured harness
cases, and closed forms, each checked on
all three arms where applicable.

| | property |
|---|---|
| P1 | the star arm's tag agrees with the oracle |
| P2 | the Solution arm's tag agrees with the oracle |
| P3 | the brute arm's tag agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, on the star arm |
| P6 | exactly one `'#'`, at the front, and the first letter after it (if any) is lowercase |
| P7 | the length is one plus the caption's letter count, truncated at 100 |
| P8 | every character after the `'#'` is a letter |
| P9 | the tail, lowercased, is the caption's letters lowercased and truncated to 99 -- case is the only thing the tag changes |
| P10 | padding with spaces and doubling every internal space changes nothing |
| P11 | the caption's own casing is irrelevant: uppercasing or lowercasing the whole caption preserves the tag |
| P12 | removing every space leaves one word: the tag is `'#'` plus the lowered letters, with no uppercase |
| P13 | appending spaces changes nothing; appending a word appends it capitalised (truncated at 100), or lowercase when the caption had no word yet |
| P14 | uppercase letters are exactly the later words' initials: `words - 1` of them when nothing is truncated, no more than that when it is, and none for a wordless caption |
| P15 | each generated case is in the valid domain: length 1..150, letters and spaces only |
| P16 | the checksum folded from the oracle's tags is the checksum folded from the star arm's (the harness random checksum) |
| P17 | every string over `{'a', 'B', ' '}` of length 1..6, plus the structured cases, all arms against the oracle |
| P18 | closed forms: all-space captions answer `'#'`; single letters lowercase behind `'#'`; an `'h'` or `'H'` run of length `n` in `{1, 2, 98, 99, 100, 101, 150}` answers `'#'` plus `min(n, 99)` copies of `'h'`; two-word captions capitalise exactly the second word's first letter, with or without padding spaces |

All 19,354 checks pass: `1000 cases:
checksum 911427588, 19354 checks over 3
arms: 0 failures`. The checksum folds in
each oracle tag as in the harness
(length, then character codes).

## Benchmarks

The bench runs the ★ arm on 100,000
captions of length 150 (the constraint
ceiling) generated in the loop from the
LCG (seed `3582`, continuing across
cases): each character from one draw `t`
-- a space when `t % 8 == 0`, otherwise
the letter `(t / 8) % 26`, uppercase
exactly when `(t / 208) % 2 == 1` -- so
most tags hit the 100-character
truncation. Generation is inside the
timed region for every implementation.
The sink folds every tag as in the
harness (length, then character codes).
Every implementation prints `100000
cases: checksum 308776591`; that sink
was verified on the Kara bench source
(via `karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks
twin), the C mirror (`clang -O3`) and
the Python mirror. The Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.4-1.7, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 294 ms, Rust 412 ms (410 ms overflow-
checks), C 305 ms, Python 11260 ms. Sinks
identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
Kara/Rust/C/Python; Go mirror untested,
no Go toolchain.
