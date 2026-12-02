# 1967. Number of Strings That Appear as Substrings in Word

Given an array of strings `patterns` and a string `word`, return the
number of strings in `patterns` that exist as a substring in `word`. A
substring is a contiguous sequence of characters within a string.

```
patterns = ["a","abc","bc","d"], word = "abc"   ->  3
patterns = ["a","b","c"], word = "aaaaabbbbb"   ->  2
patterns = ["a","a","a"], word = "ab"           ->  3
```

**Constraints:** `1 <= patterns.length <= 100`; `1 <= patterns[i].length
<= 100`; `1 <= word.length <= 100`; `patterns[i]` and `word` consist of
lowercase English letters.

The arms are `fn num_of_strings(patterns: Vec[String], word: String) ->
i64`.

## Approaches

| file | mechanism |
|---|---|
| `num_of_strings.kara` ★ | each pattern tested with `word.contains(p)`, and those that pass counted with `filter` and `count`. O(n m k) |
| `num_of_strings_windows.kara` | every substring of the word, sliced with `word[i..j]`, gathered in a `Set[String]`, and each pattern looked up in it. O(m^3 + n k) |
| `num_of_strings_bytes.kara` | each pattern's bytes tried at every start in the word's bytes, until one start matches all of them. O(n m k) |
| `num_of_strings_kmp.kara` | each pattern searched for by Knuth-Morris-Pratt, the matched length falling back along a failure table on a mismatch, never rereading the word. O(n (m + k)) |
| `num_of_strings_solution.kara` | a Rust solution as LeetCode's Rust users write it (`filter` with `word.contains(p.as_str())`, `count() as i32`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Here `n` is the number of patterns, `m` the word's length and `k` a
pattern's.

Every arm prints the same 4 lines: LeetCode's three examples (`3 2 3`);
five edges, the pattern the word itself, a pattern longer than the word,
patterns that overlap themselves, one at the very end, and the letters
right but never together (`1 0 2 1 0`); the constraints' most, a word of
100 letters from `ab` with 50 of its own pieces and 50 random strings of
up to 100 letters (`the most: 54`); and 3000 random cases, a word of 1
to 10 letters and 1 to 6 patterns of 1 to 4 letters, all from `ab`
(`3000 random cases: 5205 found, checksum 4115939`). `num_of_strings.py`
mirrors the ★ arm, and its output is byte-identical; Python's literal
reading, every start and end in the word tried, agrees with it on 50000
random cases over three letters. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the four Kāra arms check clean as first written,
`word.contains(p)` on a pattern borrowed from the list and
`word.bytes().to_vec()` among them. The harness's first version built
its lists with a helper over `Vec[&str]`; check refuses `&str`, Rust's
borrowed string, with E0001, which names Kāra's `Str`, and a list of
string literals passes as a `Vec[String]` with no helper, after which
the harness checks clean. The Rust solution takes 5 fixes by `karac
fix`'s count, and its diff is: `struct Solution {}` added; `Vec<String>`
to `Vec[String]`; and in the adapter, `Solution::` to `Solution.` and an
`as i64` on the `i32` answer, which widens itself, dropped. Its
`p.as_str()` and `count() as i32` stand as written. Every arm's output
matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each pattern compared letter by letter with the piece at
every start and end in the word. It runs 2000 random cases drawn as the
harness's random ones are, each with a random piece of the word. Each
arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the patterns in reverse order give the same count |
| P3 | every pattern and the word read backwards give the same count |
| P4 | a piece of the word added as a pattern counts one more |
| P5 | the word grown at both ends with `c`, a letter no pattern holds, gives the same count, and the count is at most the number of patterns |
| P6 | the ★ arm's answer |

As first written, check gave it one finding: `check_case` hands the
piece on to the list of patterns, which keeps it, so `karac fix` makes
that parameter `own String`, 1 fix. All 60,000 checks pass on every arm:
`2000 cases: checksum 308088214, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. One first
edit survived, and the table holds the second edit tried in its place:
the failure table built with a fallback to 0 in place of `fail[k - 1]`.
It differs only when a border of two or more letters fails and a shorter
non-empty one then matches, and over two letters and patterns of up to 4
no pattern has one.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the word looked for in each pattern, not each pattern in the word | P1 1675, P4 1715, P5 369, P6 6700 |
| M2 | ★: a pattern counted only at the start of the word | P1 1126, P3 816, P4 972, P5 1080, P6 4504 |
| M3 | windows: no piece runs to the word's last letter | P1 451, P3 510, P4 566, P5 451, P6 451 |
| M4 | windows: only the pieces that start the word gathered | P1 1126, P3 816, P4 972, P5 1080, P6 1126 |
| M5 | bytes: a pattern never tried where it would end the word | P1 451, P3 510, P4 566, P5 451, P6 451 |
| M6 | bytes: a match one byte short accepted | P1 785, P3 673, P5 378, P6 785 |
| M7 | kmp: the failure table's first entry past the start never filled | P1 85, P3 143, P4 48, P6 85 |
| M8 | kmp: a mismatch in the search starting the match over, not falling back | P1 87, P3 146, P4 56, P6 87 |
| M9 | solution: the word looked for in each pattern | P1 1675, P4 1715, P5 369, P6 1675 |
| M10 | solution: a pattern counted only at the end of the word | P1 1125, P3 816, P4 708, P5 1092, P6 1125 |

## Benchmarks

The bench draws 100 words of 100 letters from `ab` once, each with 100
patterns, 50 pieces of the word and 50 random strings of up to 100
letters, and makes 20000 calls of the ★ arm, each on the word and
patterns the checksum so far picks. Each language uses its own substring
search: Kāra's `contains`, Rust's `str::contains`, C's `strstr`, Go's
`strings.Contains` and Python's `in`. Every implementation prints `20000
calls: checksum 495147855`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.51 s against Rust's 1.2 s (1.1 s with
overflow checks on), C's 0.16 s and Go's 0.25 s; Python takes 1.3 s.
