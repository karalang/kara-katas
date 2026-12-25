# 3412. Find Mirror Score of a String

Given a string `s` of lowercase English letters, the
mirror of a letter is its counterpart in the reversed
alphabet: `a` mirrors `z`, `b` mirrors `y`, and so on
(`chr(ord('a') + ord('z') - ord(c))`). All indices
start unmarked and the score at 0. Scanning left to
right, at each index `i` find the closest unmarked
index `j < i` holding the mirror of `s[i]`; if one
exists, mark both indices and add `i - j` to the
score, otherwise leave `i` unmarked and move on.
Return the final score.

```
s = "aczzx"  ->  5
s = "abcdef" ->  0
```

**Constraints:** `1 <= s.length <= 10^5`;
`s` consists only of lowercase English letters.
Each arm is `fn find_mirror_score(s: ref String) -> i64`
(the solution arm as `Solution.find_mirror_score`;
the brute arm as `find_mirror_score_brute`). The arms
also handle the out-of-constraint empty string,
returning 0. The score needs the `i64`: up to
`n / 2` pairs at distance up to `n - 1` is about
`5 * 10^9` at the length cap, past a 32-bit int.

"Closest unmarked" is the whole problem: indices of
one letter wait in increasing order, so the closest
waiting mirror is always the most recent one -- a
stack top, never a queue front. Taking the earliest
waiting mirror instead would still pair the same
indices eventually in many cases, but at larger
distances and a different score.

## Approaches

| file | mechanism |
|---|---|
| `find_mirror_score_of_a_string.kara` ★ | one stack of unmatched indices per letter, a `Vec[Vec[i64]]` of 26 stacks indexed by byte offset. At `i`, pop the mirror letter's stack if non-empty and add `i - j`; otherwise push `i` onto its own letter's stack. The current index is marked by the pairing itself and never pushed. O(n) time, O(n) space worst case |
| `find_mirror_score_of_a_string_solution.kara` | the Solution template's arm: the same scan with the waiting stacks in a `Map[char, Vec[i64]]` keyed by letter, the mirror computed as a `char` from code points, and the entry API (`waiting.entry(mirror).or_insert(Vec.new()).pop()`) doing lookup-or-create on both sides; only letters that occur get an entry. O(n) average time, O(n) space, hashing where the star indexes a fixed table |
| `find_mirror_score_of_a_string_brute.kara` | the statement literally: a `marked` flag per index, and for each `i` a backward scan `j = i - 1, i - 2, ...` for the first unmarked mirror byte, marking both on a hit. O(n^2) worst case, O(n) space |
| `differential.kara` | the three arms against a thirteen-pass oracle (one pass per mirror pair, extracting just its two letters), nine more properties |

Idiomatic probing notes. The gaps: there is no char
arithmetic -- `'a' + 'z' - c` is rejected with
`error[E0208]: type 'char' does not implement trait
Add`, so the solution arm spells the mirror as
`('a' as i64 + 'z' as i64 - c as i64) as u8 as char`;
the Rust spelling `char.from_u32` does not exist
either (`error[E0236]: no associated function
'from_u32' on type 'char'`, with a helpful pointer to
`char.try_from(n)` and `.ok()`), and neither does a
`String.reverse` (`error[E0236]: no method 'reverse'
on type 'String', did you mean 'reserve'?`) -- the
mirrored string in the differential is a
`chars().map(...)` collect, and
`s.chars().rev().collect()` checks too (probed). Indexing a string is
refused with a reason: `error[E0268]: String does not
support indexing with []`, pointing at `char_at(i)`
or `s.bytes()[i]`, which is why the star and brute
arms work on bytes. There is also no
`Vec.filled_with` (`error[E0236]: no associated
function 'filled_with' on type 'Vec'`; ledger
row B-2026-12-24-12), but it is not
needed: `Vec.filled(26, Vec.new())` checks and its
rows are independent (probed -- pushing onto rows 0
and 25 leaves row 1 empty), so the 26 stacks are one
expression. Everything else probed is there:
`s.chars().enumerate()`, `stacks[25 - c].pop()` and
`stacks[c].push(i)` through the nested index,
`Map[char, Vec[i64]]` with `entry(...).or_insert(...)`
returning something `pop`/`push` can be called on
directly (and `or_insert_with`, and `get_mut`),
`chars().take(n - 1).collect()` for a prefix,
`Vec.filled(n, byte)` into `String.from_utf8`, and a
`match` on `char` with a wildcard arm for the
pair-permutation property. `karac fmt --check` would
collapse the harness's shown-case list onto one line,
exactly as it would for the neighbouring katas; the
list stays in the pattern's one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `""`, `"a"`, `"az"`, `"za"`, `"aa"`,
`"azza"`, `"abyz"`, `"aazz"`, `"zzaa"`, `"abcxyz"`,
`"azby"`, `"mn"`, `"azazaz"`, `"aaazzz"`, `"acx"` and
`"xca"`
(`5 0 0 0 1 1 0 2 4 4 4 9 2 1 3 9 1 1`); a big case
of 500 copies of `a` then 500 of `z`, pairing
nearest-first at distances `1, 3, 5, ..., 999` for
`500^2` (`big case: 250000`) -- chosen so all three
arms can run it, the brute arm's backward scans
totalling about 500k steps there; and 2000 random
cases from the LCG (length 1..14 over the first 1..8
letters of `"azbycxdw"`, four interleaved mirror
pairs, so mirrors are dense and odd pool sizes leave
one letter mirrorless)
(`2000 random cases: checksum 119055771`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`find_mirror_score_of_a_string.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a thirteen-pass oracle: mirror pairs never interact,
so each pass extracts one pair's two letters and
simulates them alone, where the waiting indices are
always all the same letter (a waiting `a` and a
waiting `z` cannot coexist -- the later would have
paired with the earlier), so one stack plus the letter
it holds is the whole state. No arm decomposes by
pair. 1500 random cases from the LCG (length 1..14
over the first 1..8 letters of `"azbycxdw"`).

| | property |
|---|---|
| P1 | the three arms equal the thirteen-pass oracle |
| P2 | bounds: at least 0, at most `(n / 2) * (n - 1)` |
| P3 | mirror invariance: mirroring every letter changes nothing |
| P4 | dropping the last letter loses at most `n - 1` and never gains |
| P5 | a constant string scores 0 (no letter is its own mirror) |
| P6 | alternating `"azaz..."` of length `n` scores `n / 2` |
| P7 | `n` copies of `a` then `n` of `z` score `n^2` |
| P8 | permuting whole mirror pairs changes nothing |
| P9 | appending `"mn"`, a pair absent from the pool, adds exactly 1 |
| P10 | the arms agree |

All 19,500 checks pass: `1500 cases: checksum
310928594, 19500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 queries from the LCG,
each of length 100000 (the constraint maximum) over
the full alphabet, folding each answer into the
checksum. Every implementation prints
`100 queries: checksum 822782269`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for
every implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 1.2 at the start and 1.3 at the end, so the
medians are soft), one warmup run then medians of 5
runs: Kara 147 ms, Rust 141 ms, C 127 ms, and Python
6.6 s (median of 3). The Go mirror is written but
untested -- no Go toolchain on this machine.
