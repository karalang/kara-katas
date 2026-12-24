# 1910. Remove All Occurrences of a Substring

Given strings `s` and `part`, repeatedly remove the leftmost
occurrence of `part` from `s` until `part` no longer occurs, and
return the resulting string. Removing one occurrence can join the
text around it into a new one.

```
s = "daabcbaabcbc", part = "abc"  ->  "dab"
s = "axxxxyyyyb",   part = "xy"   ->  "ab"
```

**Constraints:** `1 <= s.length <= 1000`, `1 <= part.length <= 1000`,
lowercase English letters. The harness big line uses 100000 chars
over the alphabet `abc` with `part = "abc"`, past the stated bound,
to exercise the arms at scale; the brute arm's recursion keeps its
random cases to 1 to 20 chars.

Each arm is `fn remove_occurrences(s: String, part: String) ->
String` (the solution arm as `Solution.remove_occurrences`, taking
`own String` params; the brute arm as `remove_occurrences_brute`,
also `own`). One pass with a stack suffices: a removal can only
create a new occurrence ending at the stack's new top, and the next
pushed char re-checks that suffix, so truncating whenever the suffix
equals `part` removes exactly what deleting the leftmost occurrence
over and over would.

**Gap:** `String` has no `replace_first` -- probing
`"abcabc".replace_first("abc", "")` gives `error[E0236]: no method
'replace_first' on type 'String'`. The solution and brute arms
therefore spell the splice out as `f"{s[..i]}{s[i + plen..]}"` after
`s.find(part)`; nothing silently works around the missing method
beyond that explicit splice.

## Approaches

| file | mechanism |
|---|---|
| `remove_occurrences.kara` ★ | stack of `char`: push each char, compare the suffix against `part`, `truncate` on a match, collect into a `String`. O(n * \|part\|) |
| `remove_occurrences_solution.kara` | the Solution template's arm: `find` the leftmost occurrence and splice it out with two slices, looping until `find` returns `None`. O(n^2) worst case, every splice copies |
| `remove_occurrences_brute.kara` | the same find-and-splice by recursion: remove the leftmost occurrence and recurse on what is left |
| `differential.kara` | the three arms against the literal find-and-splice oracle, five more properties |

The star and solution arms print the same 3 lines: LeetCode's two
examples, a doubled `aa`, an overlapping `aba`, an absent part, a
single-char part, and two whole copies, bracketed so empty results
show (`[dab] [ab] [] [ba] [xyz] [] []`); 100000 chars over `abc`
from the LCG (seed 1910) with `part = "abc"` (`100000 chars: length
87826, checksum 307077789`, the checksum folding each result char
code as `(check * 131 + code) % 1000000007`); and 2000 random cases
of 1 to 30 chars over `abc`, `part` drawn by the LCG from
`[abc, ab, aa, bc, aab]` (`2000 random cases: total length 25996,
checksum 331399503`). `remove_occurrences.py` mirrors the ★ arm, and
its output is byte-identical. The brute arm prints the same first
line, then 2000 small random cases of 1 to 20 chars (`2000 small
random cases: total length 17852, checksum 486936578`), since its
recursion copies the string at every level.

## Differential

`differential.kara` holds copies of the three arms and the oracle:
the problem statement literally, a find-and-splice loop. 1500 random
cases of 1 to 30 chars over `abc`, `part` drawn by the LCG from
`[abc, ab, aa, bc, aab]`. Every case is drawn before any arm
answers.

| | property |
|---|---|
| P1 | all three arms equal the find-and-splice oracle |
| P2 | the result contains no `part` |
| P3 | removing again changes nothing (idempotent) |
| P4 | the length removed is a whole number of copies of `part` |
| P5 | the result is a subsequence of `s` |
| P6 | the arms agree with each other |

All 13,500 checks pass: `1500 cases: checksum 188777636, 13500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of 20000 chars over the
alphabet `abc` from the LCG, `part = "abc"`, stack suffix-truncate
in every language. The sink folds each round's result length and
then its char codes into the checksum. Every implementation prints
`200 rounds of 20000 chars: checksum 822995948` (verified for the
Kara, Python and C versions; the Rust and Go versions are written to
the same generation and sink but were not run -- no `rustc` or `go`
on this machine, so the Go mirror in particular is untested).

BENCHTAB

Measured by hand under the build lock (1-minute load average about 3.8
at the start and 3.2 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 120 ms, Rust 196 ms (202 ms with overflow checks on),
C 100 ms, and Python 3.47 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
