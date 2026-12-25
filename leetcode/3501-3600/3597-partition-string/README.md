# 3597. Partition String

Given a string `s` of lowercase English
letters, partition it into segments as
follows. Build the current segment one
character at a time; as soon as the
current segment is a string that has not
been seen before, emit it, mark it as
seen, and start a new segment. Continue
to the end of `s`. A trailing partial
segment that never became unseen is
dropped. Return the emitted segments in
order.

```
s = "abbccccd" -> ["a", "b", "bc", "c", "cc", "d"]
s = "aaaa" -> ["a", "aa"]
```

In the first example, `"a"` and `"b"`
are each unseen the moment they are
built, so both are emitted at once. The
next `"b"` has been seen, so the segment
grows to `"bc"`, which is unseen and
emitted. Then `"c"` is emitted, the next
`"c"` has been seen so the segment grows
to `"cc"` and is emitted, and finally
`"d"` is emitted. In the second example,
`"a"` is emitted, the next `"a"` has
been seen so the segment grows to `"aa"`
and is emitted, and the last `"a"` is a
trailing partial segment that has
already been seen, so it is dropped.

**Constraints:** `1 <= s.length <=
10^5`, and `s` consists of lowercase
English letters. Each arm is `fn
partition_string(s: String) ->
Vec[String]` (the solution arm as
`Solution.partition_string`; the brute
arm as `partition_string_brute`). The
empty string, below the constraint
floor, answers no segments in every arm.

## Approaches

Two facts shape every arm. First, the
emitted segments are pairwise distinct,
since a segment is emitted only when it
has not been seen before. Second, every
proper prefix of an emitted segment was
seen earlier: it was the current segment
at some earlier step, and it was not
emitted then precisely because it had
already been seen. So the current
segment is always a seen string plus one
more character (or a single new
character), and the only question at
each step is membership: has this exact
string been emitted before? The three
arms answer that question three
different ways. The star arm keeps the
seen segments in a `Set[String]` and
tests the current segment directly. The
Solution arm keeps them in a trie, where
membership is a walk from the root and
the terminal flag on the node reached.
The brute arm keeps them in a plain list
and scans it, comparing strings, exactly
as the statement describes. The
differential checks all three against an
oracle that keeps the seen segments
sorted and answers membership by binary
search.

| file | mechanism |
|---|---|
| `partition_string.kara` ★ | simulation with a `Set[String]` of seen segments: append each character to the current segment, and when the set does not contain it, insert it, emit it, and restart with an empty segment; a trailing partial segment is dropped |
| `partition_string_solution.kara` | the Solution template's arm: a trie of the seen segments (26 child slots and a terminal flag per node); walking the input extends the current path, the first non-terminal node reached marks the segment unseen, so it is marked terminal, the input slice since the segment started is emitted, and the walk restarts at the root; no segment string is hashed or compared |
| `partition_string_brute.kara` | the statement literally: the seen segments in a plain `Vec[String]`, scanned from the front with string comparisons after every character to decide whether the current segment has been seen; emit, append to the seen list, and restart when it has not |
| `differential.kara` | the three arms against an independent oracle (seen segments kept sorted, membership by binary search, each new segment inserted at its sorted position -- no hashing, no trie walk, no front-to-back scan), eighteen properties in all, exhaustive sweeps over small alphabets, and ceiling-length inputs |

Idiomatic probing notes.
`seen.contains(cur)` takes the owned
current segment directly, `cur.push(c)`
builds it a character at a time, the
trie arm emits `s[start..i +
1].to_string()` and builds its child
tables with `Vec.filled(26, -1)`, random
letters come from `char.try_from(97 +
k).unwrap()`, the oracle inserts with
`seen.insert(lo, cur.clone())`, and
answers compare and print through
`Vec[String]` equality and `join(",")`.
The one spelling that needs a typed
binding is `let chars: Vec[char] =
s.chars().collect();`, since a bare
`collect()` has no target type to settle
it. All of these idioms checked and ran
as written. No silent workarounds were
needed; gaps: none.

All three arms print the same 3 lines.
The first line is the answers of the two
examples above plus extras, segments
joined by commas and cases separated by
spaces, in order: `"a"` and `"z"`,
single letters emitted at once; `"aa"`,
whose second `"a"` is seen and dropped
as the trailing partial segment;
`"aaa"`; `"abc"`, three singles;
`"abca"`, the trailing `"a"` seen and
dropped; `"abab"`; `"aaaaa"`, the
trailing `"aa"` seen and dropped;
`"aaaaaa"`; `"abcab"`; `"zyx"`; the
empty string, shown as `-`; `"aab"`,
where the second `"a"` is seen so the
segment grows through it to `"ab"`; and
`"aaabaaa"`: `a,b,bc,c,cc,d a,aa a z a
a,aa a,b,c a,b,c a,b,ab a,aa a,aa,aaa
a,b,c,ab z,y,x - a,ab a,aa,b,aaa`; a big
case folding three structured inputs --
the alphabet repeated 40 times (1040
letters), `"a"` repeated 500 times
(segments of lengths 1 to 31, a trailing
`"aaaa"` dropped), and `"abc"` repeated
300 times (900 letters) (`big case:
checksum 965992022`); and 1000 random
cases from the LCG (seed `3597`: each
case draws a length uniform in `1..40`,
then that many letters uniform in
`"a".."d"`, a small alphabet so segments
repeat and grow) (`1000 random cases:
checksum 214110853`). Every checksum
folds an answer segment by segment as
`check = (check * 131 + got) %
1000000007`, folding first the segment
count, then for each segment its length
and its letter codes (`"a"` is 1, up to
`"z"` is 26). `partition_string.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it keeps the seen segments in a
sorted list and decides membership by
binary search, inserting each newly
emitted segment at its sorted position.
No hashing, no trie walk, and no
front-to-back scan. Cases are 1000
random cases from the LCG (seed `3597`,
the same generation as the harness), an
exhaustive sweep of every string over
`"a".."b"` of length `1..8` and over
`"a".."c"` of length `1..6`, the
structured harness cases including the
empty string, and ceiling-length inputs,
each checked on all three arms where
applicable (the brute arm and the oracle
are not fed the ceiling inputs).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `["a", "b", "bc", "c", "cc", "d"]` and `["a", "aa"]`, on the star arm |
| P6 | the segments are pairwise distinct |
| P7 | the segments concatenate to a prefix of the input, in order |
| P8 | the dropped trailing partial segment is empty or was already seen |
| P9 | every segment is nonempty and lowercase |
| P10 | segment lengths sum to at most the input length, and there are at most as many segments as letters |
| P11 | the first segment is the first letter alone |
| P12 | every proper prefix of every segment is an earlier segment |
| P13 | boundary metamorphism: appending the first segment to the concatenation of all segments emits nothing new |
| P14 | each generated case is in the valid domain: length `1..40` over `"a".."d"` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every string over `"a".."b"` of length `1..8` and over `"a".."c"` of length `1..6`, all arms against the oracle |
| P17 | the structured harness cases, the empty string included, all arms against the oracle; at the ceiling, a 100000-letter `"a".."z"` LCG input (seed `3597`) agrees on the star and Solution arms with 28780 segments, a prefix concatenation and an empty-or-seen tail, and `"a"` repeated 100000 times gives the Solution arm 446 segments of lengths `1..446` |
| P18 | structured exact answers: `"a"` repeated 500 times gives 31 segments of lengths `1..31`, the alphabet once gives its 26 letters as singles, and `"abc"` repeated 300 times gives 71 segments |

All 17,867 checks pass: `1000 cases:
checksum 214110853, 17867 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases of
100000 lowercase letters each (the
constraint ceiling length), generated in
the loop: letters are uniform in
`"a".."z"` from the LCG seeded `3597`
(`state = (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`,
letter `"a" + draw % 26`), with the
state carried across cases, so each case
is a fresh ceiling-length string and the
seen set starts empty for every case.
Generation is inside the timed region
for every implementation. The sink folds
every answer as `check = (check * 131 +
got) % 1000000007`, folding first the
segment count, then for each segment its
length and its letter codes. Every
implementation prints `20 cases:
checksum 98332462`; that sink was
verified on the Kara bench program
(`karac __mir-run`), the Rust mirror
(`rustc -O`), the C mirror (`clang -O3`,
with a hand-written open-addressing hash
set of owned strings as its
`Set[String]`) and the Python mirror.
The Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.0-1.3, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python
3): Kara 269 ms, Rust 361 ms (371 ms
overflow-checks), C 174 ms, Python 1681
ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no
Go toolchain.
