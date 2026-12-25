# 3612. Process String with Special Operations I

You are given a string `s` of
lowercase letters and the special
characters `*`, `#` and `%`. Process
`s` from left to right, building a
result that starts empty: a
lowercase letter appends itself to
the result, `*` removes the last
character of the result if there is
one, `#` duplicates the result and
appends the copy to itself, and `%`
reverses the result. Return the
final string.

```
"a#b%*" = "ba"
"z*#" = ""
```

In the first example `a` gives
`"a"`, `#` duplicates it to `"aa"`,
`b` appends to give `"aab"`, `%`
reverses it to `"baa"`, and `*`
removes the last character, leaving
`"ba"`. In the second, `z` gives
`"z"`, `*` removes it, and `#`
duplicates the empty result, leaving
`""`.

**Constraints:** `1 <= s.length <=
20`; `s` consists of lowercase
English letters and the characters
`*`, `#` and `%`. Each arm is `fn
process_str(s: ref String) ->
String` (the solution arm as
`Solution.process_str`; the brute
arm as `process_str_brute`).

## Approaches

The whole difficulty is that `#` can
make the result exponentially longer
than the input -- twenty characters
with nineteen `#` would name over
half a million characters -- while
`%` and `*` act on whatever that
large result currently is. Reversal
is the operation to defer. Keeping
the result in a deque with a
reversal flag recording whether the
deque's physical order is the result
or its mirror image makes `%` a flag
flip, and letters and `*` act at
whichever physical end is currently
the logical end, all O(1). Only `#`
has to materialize: it rebuilds the
deque in logical order when the flag
is set, clears the flag, and extends
the deque by a clone of itself. That
copy is unavoidable, because `#`
doubles the output, so the star
arm's total work is O(final length)
and no reversal is ever paid for
physically. The Solution arm keeps a
`Vec[char]` in logical order at all
times and does everything physically
where it stands: push for a letter,
pop for `*`, extend-by-clone for
`#`, and an in-place `reverse()` for
`%`, so a `%` on a large duplicated
result costs O(current length) each
time. The brute arm assumes nothing
and holds the result as an immutable
`String` rebuilt at every step --
concatenation for a letter and for
`#`, `substring` for `*`, and
collecting the characters in reverse
for `%` -- copying the whole result
per input character. The
differential checks all three
against an independent oracle that
rebuilds a fresh `Vec[char]` from
scratch at every step, including an
exhaustive sweep of every string
over `{a, b, *, #, %}` of length
1..6.

| file | mechanism |
|---|---|
| `process_str.kara` ★ | lazy deque with reversal flag: result in a `VecDeque[char]` plus a flag for whether physical order is the result or its mirror; letters push and `*` pops at the current logical end (`push_back`/`pop_back`, or `push_front`/`pop_front` while reversed), `%` flips the flag in O(1), and only `#` materializes -- rebuild in logical order if reversed, then extend by a clone of itself; O(final length) total |
| `process_str_solution.kara` | the Solution template's arm: direct simulation on a `Vec[char]` always in logical order -- `push` for a letter, guarded `pop` for `*`, extend by a clone for `#`, physical in-place `reverse()` for `%`; O(final length) plus O(current length) per `%` |
| `process_str_brute.kara` | the statement literally: result as an immutable `String` rebuilt each step -- concatenation for a letter (`result + f"{c}"`) and for `#` (`result + result.clone()`), `substring` slice for `*`, `chars().rev().collect()` for `%`; copies the whole result per input character |
| `differential.kara` | the three arms against an independent oracle (a fresh `Vec[char]` rebuilt from scratch at every step -- copy-and-append, copy-all-but-last, copy-twice, copy-backwards -- no deque, no reversal flag, no in-place reverse, no string concatenation), twenty properties in all, plus the structured harness cases, the 200 big cases, operations-only strings, and an exhaustive sweep of all strings over `{a, b, *, #, %}` of length 1..6 |

Idiomatic probing notes.
`VecDeque[char]` with
`VecDeque.new()`, `push_front` /
`push_back`, `pop_front` /
`pop_back` (answering an `Option`),
`iter().rev()`, `extend` and `clone`
are all std, as are `Vec[char]`
`push` / `pop` / `reverse()` /
`extend(clone())`, `String`
concatenation and `substring`,
`chars().rev().collect()`, `f"{c}"`
for a one-character string,
`c.is_ascii_lowercase()`, and
`ans.bytes()[i]` for O(1) byte
access into a result; all were
probed with `karac check` and a run
and work as written. Three natural
spellings do not exist.
`v.reversed()` on a `Vec[char]`
fails with `error[E0236]: no method
'reversed' on type 'Vec', did you
mean 'reverse'?`, and the in-place
`reverse()` it names is what the
Solution arm uses. `t.reversed()` on
a `String` fails with `error[E0236]:
no method 'reversed' on type
'String'`, so string reversal is
`chars().rev().collect()`, as in the
brute arm. And `t + 'c'` for a
`String` `t` and a `char` fails with
`error[E0208]: '+' on 'String'
requires a 'String' right operand,
found 'char'`, so the brute arm
concatenates `f"{c}"` (a `push` on a
mutable string also exists, but the
brute arm's point is rebuilding).
All three are designed API shapes
with the alternative named in the
diagnostic or at hand, not language
gaps (classification: none).
Ledger row B-2026-12-24-10
cites the missing
`reversed()` spellings.

All three arms print the same 3
lines. The first line is the answers
of the two examples above (`[ba]`,
`[]`) plus extras, in order: a lone
letter (`[a]`), each operation alone
on the empty result (`[]` three
times), repeated removal on empty
(`[]`), plain letters (`[abc]`),
reversal (`[cba]`), double reversal
cancelling (`[abc]`), removal after
letters (`[ab]`, then `[a]`),
duplication once and twice
(`[abab]`, `[abababab]`),
duplication then reversal and
reversal then duplication (both
`[baba]`), a letter after
duplication (`[aab]`), a letter
appended after reversal (`[bac]`),
removal after reversal (`[b]`),
removal emptying the result before a
fresh letter (`[c]`), operations
before any letter (`[a]`, `[a]`,
`[aa]`), removal and reversal after
duplication (`[abcab]`, `[cbacb]`),
duplication, reversal and removal
combined (`[dcbadcb]`), a letter
duplicated twice (`[aaaa]`),
duplication inside a longer string
(`[acac]`, `[dcbaba]`), reversal and
removal then duplication (`[zyzy]`),
letters each removed before the next
(`[c]`), operations only (`[]`),
double reversal then duplication
(`[abab]`), letters after reversal
(`[cbadef]`), reversal, removal and
reversal again (`[zz]`, `[bcd]`),
duplication twice with letters
between (`[aabaabc]`), and
duplication, removal, reversal and a
letter (`[abac]`), each answer
printed as `[result]` with the empty
result as `[]`: `[ba] [] [a] [] []
[] [] [abc] [cba] [abc] [ab] [a]
[abab] [abababab] [baba] [baba]
[aab] [bac] [b] [c] [a] [a] [aa]
[abcab] [cbacb] [dcbadcb] [aaaa]
[acac] [dcbaba] [zyzy] [c] [] [abab]
[cbadef] [zz] [bcd] [aabaabc]
[abac]`; a big case folding the
results of 200 strings of length 20
from the LCG (seed `3612`, each
character a draw modulo 32 -- 0..25
a letter, 26..27 `*`, 28..29 `%`,
30..31 `#` -- with `#` capped at 7
per string, a `#` past the cap
becoming the letter the same draw
names modulo 26) (`big case:
checksum 452364309`); and 1000
random cases from the LCG (seed
`3612`: length uniform in 1..12,
characters drawn the same way with
`#` capped at 4) (`1000 random
cases: checksum 6987322`). Every
checksum folds a result as
`fold(check, result length)` then
`fold(check, char code)` per
character, where `fold(check, v) =
(check * 131 + v) % 1000000007`.
`process_str.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no
mechanism with any arm: it rebuilds
a fresh `Vec[char]` from scratch at
every step -- copying the current
characters and appending for a
letter, copying all but the last for
`*`, copying the sequence twice for
`#`, copying it backwards for `%` --
with no deque, no reversal flag, no
in-place reverse and no string
concatenation. Cases are 1000 random
cases from the LCG (seed `3612`, the
same generation as the harness), the
200 big cases, the structured
harness cases, operations-only
strings, and an exhaustive sweep of
every string over `{a, b, *, #, %}`
of length 1..6 (19530 cases, all
three arms against the oracle in
each).

| | property |
|---|---|
| P1 | the star arm's result agrees with the oracle |
| P2 | the Solution arm's result agrees with the oracle |
| P3 | the brute arm's result agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `ba` and the empty string, on the star arm |
| P6 | the result is all lowercase letters |
| P7 | the result is no longer than the letter count doubled once per `#` |
| P8 | appending `%%` to the input changes nothing |
| P9 | appending `#` to the input duplicates the result |
| P10 | appending `%` to the input reverses the result |
| P11 | appending `*` to the input drops the result's last character, or stays empty |
| P12 | appending a letter to the input appends it to the result |
| P13 | operations-only strings, with no letter ever appended, give the empty result |
| P14 | each generated case is in the valid domain: length 1..12 over lowercase letters and `*`, `#`, `%` |
| P15 | the checksum folded from the oracle's results is the checksum folded from the star arm's, at the harness random checksum |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | the 200 big cases, star arm against the oracle, each result within its length bound, folding to the harness big checksum |
| P18 | exhaustive: every string over `{a, b, *, #, %}` of length 1..6, all three arms against the oracle |
| P19 | processing the result itself (letters only) returns it unchanged |
| P20 | empty, nonempty and long (at least 8 characters) results all actually occur among the random cases |

All 33,058 checks pass: `1000 cases:
checksum 6987322, 33058 checks over
3 arms: 0 failures`. The checksum
folds in each oracle result as in
the harness.

## Benchmarks

The bench runs the ★ arm on 1000
strings generated in the loop from
the LCG seeded `3612` (`state =
(state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across cases. Each string
is `4 + draw % 3` lowercase letters
(each letter a draw modulo 26), then
fourteen `#` operations with a `%`
interleaved after the fifth and
tenth `#`, for a length of 20..22.
The fourteen doublings grow the 4..6
starting letters to a result of
65536..98304 characters, and the two
reversals exercise the star arm's
lazy flag at large sizes: `#`
materializes the logical order and
duplicates it, while `%` itself is
O(1). Generation is inside the timed
region for every implementation. The
sink folds each result's length and
the character codes at positions
`0`, `len/4`, `len/2`, `3*len/4` and
`len-1`, each as `check = (check *
131 + value) % 1000000007`. Every
implementation prints `1000 cases:
checksum 68097558`; that sink
was verified on the Rust mirror
(`rustc -O`), the C mirror (`clang
-O3`) and the Python mirror, and the
Kara bench source passes `karac
check`. The Kara bench binary is
built, sink-checked and measured by
the coordinator; the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.1-1.2, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 599 ms, Rust 362 ms (442 ms overflow-checks), C 608 ms, Python 2060 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
