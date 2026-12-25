# 3571. Find the Shortest Superstring II

You are given two strings `s1` and `s2`
of lowercase English letters. Return
the shortest string that contains both
`s1` and `s2` as substrings. If there
are multiple such strings, return any
of them.

```
s1 = "aba", s2 = "bab" -> "abab"
s1 = "aa",  s2 = "aaa" -> "aaa"
```

In the first example `"abab"` contains
`"aba"` at the start and `"bab"` at
the end, and no length-3 string
contains both; `"baba"` would also do.
In the second, `"aaa"` already
contains `"aa"`, so it is the answer
by itself.

**Constraints:** each of `s1` and `s2`
has length between `1` and `100` and
consists only of lowercase English
letters. Each arm is
`fn shortest_superstring(s1: ref
String, s2: ref String) -> String` (the
solution arm as
`Solution.shortest_superstring`; the
brute arm as
`shortest_superstring_brute`), keeping
LeetCode's own method name
(`shortestSuperstring`) for the
question. The statement accepts any
shortest superstring, but so that all
arms print identical output they share
one canonical tie-break: under
containment the longer string wins
(`s1` when they are equal); otherwise
the shorter of the two merges wins,
and a tie between the merges goes to
the `s1`-first merge.

## Approaches

Once containment is settled, only two
candidates remain: `s1` followed by
the part of `s2` past their overlap
(the longest prefix of `s2` that is a
suffix of `s1`), and symmetrically
`s2` then `s1`. Any shortest
superstring either is one of the two
inputs (containment) or starts with
one of them and ends with the other,
overlapping them as much as possible,
so the shorter merge -- equivalently,
the direction with the larger overlap
-- is the answer. The arms differ in
how they get there: the star arm reads
both overlaps off KMP automata, the
Solution arm scans candidate overlap
lengths naively, and the brute arm
never computes an overlap at all,
enumerating every relative placement
of the two strings instead, so the
differential can check all three
against an independent length-formula
oracle.

| file | mechanism |
|---|---|
| `shortest_superstring.kara` ★ | containment by `String.contains`; otherwise the KMP automaton for pattern `s2` run over text `s1` ends in the overlap state (longest prefix of `s2` that is a suffix of `s1`, with a full match falling back through the failure link), and symmetrically for `s1` over `s2`; the direction with the larger overlap wins, ties to the `s1`-first merge; `O(n + m)` |
| `shortest_superstring_solution.kara` | the Solution template's arm: containment by a naive substring scan, then each direction's overlap found by trying candidate lengths from the largest down, comparing suffix against prefix character by character; same canonical choice; `O(n * m)` worst case |
| `shortest_superstring_brute.kara` | the statement literally, by placement: `s2` is placed at every offset `d` from `-len(s2)` to `len(s1)` relative to `s1`, the merged string over the union span is constructed character by character, placements where the strings disagree on a shared position are discarded, survivors are verified to contain both inputs by a naive scan, and the canonical minimum is kept (shortest, then `d >= 0` beats `d < 0`, which is exactly the shared tie-break); no overlap is ever computed |
| `differential.kara` | the three arms against an independent oracle (minimum length by formula -- `max(n, m)` under containment, else `n + m` minus the larger overlap -- with containment by slice-equality substring scan and overlap lengths by descending slice equality, the canonical string assembled from those lengths, and contains/length checks on every arm's result), thirteen more properties, the structured harness cases, and an exhaustive sweep of every pair of strings over `{a, b}` of length `1..4` |

Idiomatic probing notes. Probed and
working as written: `s1.contains(s2)`
with both sides `ref String`;
`s2[o12..]` and `b[..k]` slicing, and
slice equality `a[(a.len() - k)..] ==
b[..k]` in the oracle;
`text.chars().collect()` into a
`Vec[char]` for indexable letters;
`Vec.filled(m, 0)` for the KMP failure
table; `char.try_from(97 + v).unwrap()`
to build letters; a
`Vec[(String, String)]` of harness
cases read as `cases[i].0` and
`cases[i].1`; `shown.join(" ")` on a
`Vec[String]`; `1 << i` for the
exhaustive-sweep masks; and char
comparison `c < 'a' or c > 'z'` for
the domain property. Two natural first
guesses failed with exact diagnostics.
Appending a slice with `+`,
`s1.clone() + s2[1..]`, gives
`error[E0208]: '+' on 'String'
requires a 'String' right operand,
found 'Str': a 'Str' is a view and '+'
appends an owned 'String' ... Take an
owned copy with '.to_string()'`; the
arms instead clone and
`push_str(s2[o12..])`, which accepts
the view directly. And the tally
receiver written Rust-style,
`fn yes(self: mut ref Tally, ...)`,
gives `error[E0001]: 'self: mut ref
Tally' is Rust syntax -- a receiver's
mode goes before 'self': write 'mut
ref self'`, which is the spelling the
differential uses. No other workarounds
were needed.

All three arms print the same 3 lines.
The first line is the two examples
above (`abab` and `aaa`) plus extras,
space-joined in order: `a`/`a`; `a`/`b`
and `b`/`a` (no overlap either way,
tie to the `s1`-first merge); `abc`/
`bcd` and its swap (overlap 2 one way
only); `aaaa`/`aa` and its swap;
`abc`/`abc`; `abcd`/`bc` and its swap
(interior containment); `xyz`/`abc`
and its swap (disjoint alphabets, tie
to `s1`-first); `abab`/`baba` (overlap
3 both ways, tie to `s1`-first);
`aab`/`aa` and its swap; `abcab`/
`cabx` (overlap 3); `z`/`za` and its
swap; `aaaaab`/`aaab` (containment at
the end); `abcde`/`cdefg` and its
swap (overlap 3 one way); `ab`/`ba`
and its swap (overlap 1 both ways,
tie to `s1`-first); and `aaaa`/`aaaa`,
in order: `abab aaa a ab ba abcd abcd
aaaa aaaa abc abcd abcd xyzabc abcxyz
ababa aab aab abcabx za za aaaaab
abcdefg abcdefg aba bab aaaa`; a big
case folding every pair of strings
over `{a, b}` of length `1..5` (62
strings, 3844 pairs) and then every
pair of the five length-40 pattern
strings (alphabet cycle, reverse
cycle, all `a`, alternating `az`,
step-two `ace...`; 25 pairs) (`big
case: checksum 118072940`); and 1000
random pairs from the LCG (seed
`3571`: each length uniform in `1..12`,
an alphabet size in `{2, 3, 4, 26}`,
letters drawn as `a` plus an offset
modulo the alphabet size, so small
alphabets make containment and overlap
frequent) (`1000 random cases:
checksum 324047749`). A string result
folds into a checksum as its length,
then each letter's character code,
every step folding as `check = (check
* 131 + got) % 1000000007`.
`shortest_superstring.py` mirrors the
★ arm (the same KMP automaton and
canonical choice) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: the minimum length comes from a
formula -- `max(n, m)` under
containment, else `n + m` minus the
larger of the two overlaps -- with
containment decided by a slice-equality
substring scan and each overlap length
found by descending slice equality of
suffix against prefix, and the
canonical string is assembled from
those lengths by the shared tie-break.
No KMP automaton (the star arm), no
character-by-character naive scan (the
Solution arm), and no placement
enumeration (the brute arm). Cases are
1000 random pairs from the LCG (seed
`3571`, the same generation as the
harness), plus the structured harness
cases and an exhaustive sweep of every
pair of strings over `{a, b}` of length
`1..4` (30 strings, 900 pairs), each
checked on all three arms.

| | property |
|---|---|
| P1 | the star arm equals the oracle's canonical string |
| P2 | the Solution arm equals the oracle's canonical string |
| P3 | the brute arm equals the oracle's canonical string |
| P4 | the arms agree with each other |
| P5 | every arm's result contains both `s1` and `s2` |
| P6 | every arm's result has the oracle formula's minimum length |
| P7 | the minimum length lies between the longer input and `n + m` |
| P8 | the minimum length equals the longer input exactly under containment |
| P9 | swapping the inputs keeps the length, and the swapped result is the swapped canonical string |
| P10 | reversing both inputs, the reversed result contains both originals and has the same minimum length |
| P11 | absorption: pairing the result with either input returns the result itself |
| P12 | renaming every letter of both inputs by the same cyclic shift renames the result the same way |
| P13 | each generated case is in the valid domain: lengths in `1..12`, lowercase letters |
| P14 | the checksum folded from the oracle's canonical strings is the harness random checksum |
| P15 | the structured harness cases, the two examples included, all arms against the oracle |
| P16 | every pair of strings over `{a, b}` of length `1..4`, all arms against the oracle |

All 23,781 checks pass: `1000 cases:
checksum 324047749, 23781 checks over
3 arms: 0 failures`. The checksum folds
in each oracle canonical string as in
the harness.

## Benchmarks

The bench runs the ★ arm on 20000
pairs of length-100 strings over a
4-letter alphabet generated in the
loop from the LCG (seed `3571`,
continuing across pairs): `s1`'s 100
letters, then `s2`'s, each `a` plus a
draw modulo 4, so overlaps and
occasional containment occur.
Generation is inside the timed region
for every implementation. The sink
folds every result as its length, then
each letter's character code, every
step folding as `check = (check * 131
+ got) % 1000000007`. Every
implementation prints `20000 cases:
checksum 815895721`; that sink was
verified on the Kara bench source (via
`karac __mir-run`), the Rust mirror
(`rustc -O`), the C mirror (`clang
-O3`) and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go
mirrors before timing. The Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.4-4.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 132 ms, Rust 110 ms (108 ms overflow-checks), C 131 ms, Python 3344 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
