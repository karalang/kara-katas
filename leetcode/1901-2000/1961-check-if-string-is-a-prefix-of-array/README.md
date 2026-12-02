# 1961. Check If String Is a Prefix of Array

Given a string `s` and an array of strings `words`, determine whether
`s` is a prefix string of `words`. A string `s` is a prefix string of
`words` if `s` can be made by concatenating the first `k` strings in
`words` for some positive `k` no larger than `words.length`. Return
`true` if `s` is a prefix string of `words`, or `false` otherwise.

```
s = "iloveleetcode", words = ["i","love","leetcode","apples"]  ->  true
s = "iloveleetcode", words = ["apples","i","love","leetcode"]  ->  false
```

**Constraints:** `1 <= words.length <= 100`; `1 <= words[i].length <=
20`; `1 <= s.length <= 1000`; `words[i]` and `s` consist of only
lowercase English letters.

The arms are `fn is_prefix_string(s: String, words: Vec[String]) ->
bool`.

## Approaches

| file | mechanism |
|---|---|
| `is_prefix_string.kara` ★ | the words joined one at a time with `push_str`, and `s` compared once the joined text is as long as it. O(\|s\|) |
| `is_prefix_string_offsets.kara` | each word stripped from the front of what is left of `s` with `strip_prefix`, a view that moves along `s`; true when nothing is left at a word's end. O(\|s\|) |
| `is_prefix_string_bytes.kara` | the words' bytes walked against the bytes of `s` with one index, which must reach the end of `s` at the end of a word. O(\|s\|) |
| `is_prefix_string_join.kara` | each count of words from 1 up joined whole with `words[0..k].join("")` and compared, under `any`. O(n \|s\|) |
| `is_prefix_string_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `String` grown by `push_str(&word)`, true when it equals `s`, false once longer), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`true
false`); six edges, every word, `s` ending inside a word, `s` longer
than all the words, one word, the same word repeated, and a first word
that runs past `s` (`true false false true true false`); the
constraints' most, 100 words of 20 letters and `s` the first 50 joined,
1000 letters, the same with its last letter changed, and the 990 letters
that end 10 letters into the 50th word (`the most: true false false
990`); and 3000 random cases, 1 to 6 words of 1 to 3 letters from `ab`
and `s` the first few joined, then half the time a letter dropped from
its end, added to it, or changed (`3000 random cases: 1691 true,
checksum 788331363`). `is_prefix_string.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, every `k` tried,
agrees with it on 50000 random cases. Every arm gives the same output
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written, string slices such as `s[0..at]` and `words[0..k]` among them.
The Rust solution takes 6 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `Vec<String>` to `Vec[String]`;
`String::new()` to `String.new()`; `push_str(&word)` to
`push_str(word)`; and in the adapter, `Solution::` to `Solution.`. Its
`for word in words` over the borrowed list stands as written. Every
arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each `k` from 1 to the number of words tried, the first `k`
words concatenated letter by letter and compared with `s`. It runs 2000
random cases drawn as the harness's random ones are. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | one more word at the end keeps a true answer true |
| P3 | the first `k` words joined, for the `k` the draw chose, are a prefix string |
| P4 | a true answer's length is where some word ends |
| P5 | the letters renamed alike in `s` and the words, `a` to `z` and `b` to `y`, give the same answer |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 883416305,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the words joined past the length of `s` before comparing | P1 1104, P3 2000, P6 4416 |
| M2 | ★: `s` ending inside the joined words accepted | P1 311, P4 311, P6 1244 |
| M3 | offsets: one letter of `s` left over accepted | P1 416, P4 360, P6 416 |
| M4 | offsets: each word stripped from the front of `s`, not of what is left | P1 652, P3 1187, P4 8, P6 652 |
| M5 | bytes: done one letter before the end of `s` | P1 416, P4 360, P6 416 |
| M6 | bytes: only a smaller letter of `s` taken as a mismatch | P1 165, P5 369, P6 165 |
| M7 | join: every word together never tried | P1 422, P3 822, P6 422 |
| M8 | join: the first word left out of each join | P1 1086, P3 1936, P4 15, P6 1086 |
| M9 | solution: any joined text as long as `s` accepted | P1 369, P6 369 |
| M10 | solution: words that run out before `s` does accepted | P1 316, P2 316, P4 138, P6 316 |

## Benchmarks

The bench draws 100 lists of 100 random words of 1 to 20 letters once,
each with five strings to try, the first 10, 30 and 50 words joined, the
50 joined less a letter, and a random 500 letters, and makes 10^6 calls
of the ★ arm, each on the list and string the checksum so far picks.
Each language grows the joined text its own way: Kāra and Rust a
`String`, C a `realloc`'d buffer, Go a `strings.Builder`, Python a list
joined at the end. Every implementation prints `1000000 calls: checksum
886712142`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.47 s against Rust's 0.46 s (0.54 s with overflow checks
on), C's 0.51 s and Go's 1.2 s; Python takes 4.2 s.
