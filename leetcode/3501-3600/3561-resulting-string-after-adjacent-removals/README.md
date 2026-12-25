# 3561. Resulting String After Adjacent Removals

You are given a string `s` of
lowercase English letters. Repeatedly
remove the **leftmost** pair of
adjacent characters that are
consecutive in the alphabet, in either
order (e.g. `'a'` and `'b'`, or `'b'`
and `'a'`), shifting the remaining
characters left to fill the gap, until
no such pair remains. The alphabet is
circular, so `'a'` and `'z'` are
consecutive. Return the resulting
string.

```
s = "abc"  -> "c"
s = "adcb" -> ""
s = "zadb" -> "db"
```

In the first example `"ab"` is
removed, leaving `"c"`. In the second,
`"dc"` is removed first, leaving
`"ab"`, which then cancels to the
empty string. In the third, the
circular pair `"za"` is removed,
leaving `"db"`, whose letters are not
consecutive.

**Constraints:** `1 <= s.length <= 10^5`,
`s` consists only of lowercase English
letters. Each arm is
`fn resulting_string(s: String) -> String`
(the solution arm as
`Solution.resulting_string`; the brute arm
as `resulting_string_brute`), keeping
LeetCode's own method name
(`resultingString`) for the question.

## Approaches

The leftmost rule is the whole
subtlety: the process is not
confluent, since `"abc"` reduces to
`"c"` by removing `"ab"` first but
would give `"a"` if `"bc"` went first.
A single left-to-right stack pass
respects the rule. The stack always
holds the fully reduced form of the
prefix read so far -- no adjacent
consecutive pair inside it -- so a new
letter can only pair with the stack
top: if the two are consecutive (codes
differing by 1, or by 25 for the
circular `'a'`/`'z'` pair) the top
pops, otherwise the letter pushes, and
the cascade the statement describes is
just later letters testing the newly
exposed top. The arms differ in
mechanism: a `Vec[char]` stack, an in-
place code buffer compacted by a write
pointer, and the literal rebuild-and-
rescan simulation, so the differential
can check them against a linked-list
oracle that extracts the leftmost
candidate pair each round.

| file | mechanism |
|---|---|
| `resulting_string.kara` ★ | one left-to-right pass over a `Vec[char]` stack: pop when the new letter is consecutive with `stack.last()` (code difference 1 or 25), else push; the stack collected back into a `String` is the answer |
| `resulting_string_solution.kara` | the Solution template's arm: copy the letters into a `Vec[i64]` of codes 0..25 and compact it in place with a write pointer `w` -- a code consecutive with `buf[w - 1]` decrements `w`, otherwise it is stored at `buf[w]` -- then turn `buf[0..w]` back into letters; no stack type, no push/pop |
| `resulting_string_brute.kara` | the statement literally: keep the current string as a `Vec[char]`, scan from the left for the first adjacent consecutive pair, rebuild the vector without it (the rest shift left), and restart the scan; stop when a full scan finds no pair. `O(n^2)` worst case |
| `differential.kara` | the three arms against an independent oracle (the string as a doubly linked list over `prev`/`next`/`alive` index arrays plus a candidate list of adjacent consecutive pairs, repeatedly extracting the candidate with the smallest left index -- the leftmost pair -- deleting both nodes and recording the newly adjacent pair), fourteen more properties, and an exhaustive sweep of every string over `{a, b, c, z}` of length 1..6 |

Idiomatic probing notes. Probed and
working as written: `s.chars()`
iteration, `c as i64` for a letter's
code, `(top as i64 - c as i64).abs()`,
`stack.last()` returning an
`Option[char]` that `if let Some(top)
= ...` destructures, `stack.pop()` /
`stack.push(c)`, collecting a
`Vec[char]` back into a `String` with
`stack.iter().map(|c| *c).collect()`
(the return type drives the collect),
`String.new()` with `out.push(c)`,
`s.chars().take(n).collect()` and
`.skip(n).collect()` into a `String`,
string equality against literals, and
f-string concatenation `f"ab{s}"`. A
bare `String` parameter borrows, so
passing a `ref String` from
`cases.iter()` needs no clone --
writing `s.clone()` there only earns a
`warning[redundant_clone]`. One gap,
exact: there is no direct integer-
to-`char` cast. Writing `(97 + v) as
char` fails with
`error[E_INT_AS_CHAR]: cannot cast
'i64' to 'char' directly because not
every integer is a valid Unicode
scalar (surrogate range, values above
'0x10FFFF'); help: 'char.try_from(n)'
returns 'Result[char, _]'`, so
generated letters are built as
`char.try_from(97 + v).unwrap()`
throughout (the harness, the Solution
arm's rebuild, and the oracle). That
is the compiler's suggested spelling,
not a workaround. No silent
workarounds were needed otherwise.

All three arms print the same 3 lines:
the three examples above plus extras
`"a"` (unchanged), `"az"` and `"za"`
(the circular pair cancels), `"aa"`
(equal letters stay), `"ab"` and
`"ba"`, `"abcd"` (two pairs, `""`),
`"abca"` (`"ca"` -- this pins the
leftmost rule), `"acb"` (`"a"`),
`"zab"` and `"azb"` (`"b"`), `"ace"`
(unchanged), `"zyx"` (`"x"`),
`"abccba"` (`"ca"`), `"aaaa"`, the
full alphabet and its reverse (both
`""`), `"bazzab"` (`"zb"`) and `"c"`,
in order, bracketed so empty results
stay visible: `[c] [] [db] [a] [] []
[aa] [] [] [] [ca] [a] [b] [b] [ace]
[x] [ca] [aaaa] [] [] [zb] [c]`; a big
case of, for each length in {1, 2, 3,
4, 5, 10, 26, 27, 52, 100, 500, 1000}
and each of five patterns (alphabet
cycle, reverse cycle, all `'a'`,
alternating `'az'`, step-two
`'ace...'`), the reduced string,
lengths at most 1000 so the brute
arm's `O(n^2)` rescans stay feasible,
folding every result (`big case:
checksum 609172152`); and 1000 random
strings from the LCG (seed `3561`:
length 1..20, an alphabet size in {2,
3, 5, 26} and a base letter, letters
drawn as base plus an offset modulo
the alphabet size, mod 26, so
cancellations and cascades are
frequent and the `'a'`/`'z'` wrap
occurs) (`1000 random cases: checksum
792371439`). A string result folds
into a checksum as its length, then
each letter's value 1..26 (`'a'` is
1), every step folding as `check =
(check * 131 + got % 1000000007 + 1) %
1000000007`. `resulting_string.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: the string as a doubly linked
list over `prev`/`next`/`alive` index
arrays, with a candidate list of
adjacent pairs that are consecutive.
Each round extracts the candidate with
the smallest left index -- the
leftmost removable pair, as the
statement demands -- deletes both
nodes, links their neighbours, and
records the newly adjacent pair as a
candidate if it is consecutive; stale
candidates (a node already deleted, or
no longer neighbours) are skipped when
extracted. No stack pass (the star
arm), no write-pointer compaction (the
Solution arm), no rebuild-and-rescan
(the brute arm). 1000 random strings
from the LCG (seed `3561`, the same
generation as the harness), plus an
exhaustive sweep of every string over
`{a, b, c, z}` of length 1..6 (`'c'`
is non-consecutive with `'a'`; `'z'`
exercises the circular pair) and the
structured harness cases, each checked
against the oracle on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the oracle |
| P2 | the result is a subsequence of the input |
| P3 | the result is irreducible: no adjacent consecutive pair remains |
| P4 | the length drops by an even number and never grows |
| P5 | the three examples, on every arm |
| P6 | idempotence: reducing the result again changes nothing |
| P7 | alphabet rotation invariance: shifting every letter by one (mod 26) shifts the result the same way |
| P8 | split homomorphism: reducing the concatenation equals reducing (reduced prefix + suffix), split at the midpoint |
| P9 | a cancelling pair prepended (`"ab"` or the circular `"za"`) is removed first and changes nothing |
| P10 | every result letter is lowercase `a`..`z` |
| P11 | an already irreducible input is returned unchanged; otherwise the result is strictly shorter |
| P12 | each generated case is in the valid domain: length 1..20, all letters lowercase |
| P13 | the arms agree with each other |
| P14 | appending the result: reducing `s + result` equals reducing `result + result` |
| P15 | every string over `{a, b, c, z}` of length 1..6, plus the structured cases, all arms against the oracle |

All 42,446 checks pass: `1000
cases: checksum 792371439, 42446
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
result as in the harness (length,
then letter values 1..26).

## Benchmarks

The bench runs the ★ arm on 100,000
strings generated in the loop from the
LCG (seed `3561`): length 48..80, an
alphabet size in {3, 5, 26} and a base
letter, letters drawn as base plus an
offset modulo the alphabet size (mod
26), so cancellations and cascades are
frequent and the circular pair occurs.
Generation is inside the timed region
for every implementation. Every
implementation prints `100000 cases:
checksum 173906942`; that sink was
verified on the Kara bench source (via
`karac __mir-run`), the Rust mirror
(`rustc -O`), the C mirror (`clang
-O3`) and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go
mirrors before timing.

BENCHTAB

Measured by hand under the build lock (load about 1.1-1.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 130 ms, Rust 149 ms (166 ms overflow-checks), C 132 ms, Python 5736 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
