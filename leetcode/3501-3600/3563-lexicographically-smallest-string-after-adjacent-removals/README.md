# 3563. Lexicographically Smallest String After Adjacent Removals

You are given a string `s` of
lowercase English letters. Any
number of times (including zero),
remove a pair of adjacent characters
that are consecutive in the alphabet,
in either order, and shift the
remaining characters left to fill
the gap. The alphabet is circular,
so `'a'` and `'z'` are consecutive
too. Return the lexicographically
smallest string obtainable.

```
s = "abc"  -> "a"
s = "bcda" -> ""
s = "zdce" -> "zdce"
```

In the first example removing `"bc"`
leaves `"a"`. In the second,
removing `"cd"` leaves `"ba"`, and
removing that leaves `""`. In the
third, removing `"dc"` would leave
`"ze"`, but `"zdce"` is
lexicographically smaller than
`"ze"`, so removing nothing wins --
the trap of the problem: a removable
pair is not always worth removing.

**Constraints:** `1 <= s.length <=
250`, and `s` consists only of
lowercase English letters. Each arm
is `fn
lexicographically_smallest_string(s:
ref String) -> String` (the solution
arm as
`Solution.lexicographically_smallest_string`;
the brute arm as
`lexicographically_smallest_string_brute`),
keeping LeetCode's own method name
(`lexicographicallySmallestString`)
for the question.

## Approaches

Two questions are tangled together:
which substrings can vanish
entirely, and whether vanishing
helps lexicographically. Call a
substring `s[i..j]` (half-open)
deletable when it can be removed
completely. The empty substring is;
an odd-length one never is; an
even-length one is when `s[i]` can
be paired with some `s[k]` (`k - i`
odd, so the interior has even
length) consecutive to it, with both
`s[i+1..k]` and `s[k+1..j]`
deletable -- the pair becomes
adjacent once the interior is gone.
Given that table, the answer for a
suffix is the smallest of keeping
its first letter (the letter plus
the answer for the rest of the
suffix; removals there stay legal
with the letter kept) and deleting
a whole deletable prefix (if the
first letter is removed at all, its
partner closes some deletable
prefix, and nothing past that prefix
can pair back across it). Comparing
whole candidate strings, rather than
greedily deleting, is what makes
`"zdce"` stay `"zdce"`. The arms
differ in how they organise this:
the deletable table plus suffix DP,
an interval DP that stores every
substring's best string, and a
literal walk over removal
sequences, so the differential can
check them against an oracle that
walks subsets of positions.

| file | mechanism |
|---|---|
| `lexicographically_smallest_string.kara` ★ | deletable-interval table (flat `Vec[bool]`, `s[i]` paired with a consecutive `s[k]` at odd offset with both sides deletable) plus a suffix DP: `best[i]` is the smallest of `s[i] + best[i+1]` and `best[j]` over deletable prefixes `s[i..j]`; O(n^3) partner/candidate scans with whole-string comparisons, O(n^2) space |
| `lexicographically_smallest_string_solution.kara` | the Solution template's arm: interval DP storing the best string itself for every substring `s[i..j]` (flat `Vec[String]`), the smallest of keeping `s[i]` and pairing it with a consecutive `s[k]` whose interior answer is empty, leaving the answer for `s[k+1..j]`; no separate deletable table and no suffix-only DP |
| `lexicographically_smallest_string_brute.kara` | the statement literally: from the current string, remove each adjacent consecutive pair in turn, recurse on every shorter string, and keep the smallest string seen at any point (including the current one, for zero further removals); no memoisation, so exponential, and the harness keeps lengths at most 12 |
| `differential.kara` | the three arms against an independent oracle (breadth-first walk over bitmasks of surviving positions: a move deletes two survivors adjacent in the surviving order and consecutive in the circular alphabet, and the answer is the smallest surviving string over all reachable masks), fourteen more properties, an exhaustive sweep of every string over `{a, b, c, z}` of length 1..6, and the structured harness cases |

Idiomatic probing notes. Probed and
working as written: whole-string
comparison and concatenation (`best[j]
< cur`, `s + "ab"`, `"ab" + s`),
`s.bytes()` with indexing (`b[i]`),
byte arithmetic feeding an `i64`
(`b[i] - b'a'` pushed into a
`Vec[i64]`, and passed straight to a
`fn consecutive(x: i64, y: i64)`),
`(x - y).abs()` for the circular
distance test (`d == 1 or d == 25`),
flat DP tables from
`Vec.filled(w * w, false)` and
`Vec.filled(w * w, "")`, building a
candidate as
`f"{b[i] as char}{best[i + 1]}"`,
`best[j].clone()` and `s.clone()`
for `String`, the associated call
`Solution.consecutive(...)` from
inside the `Solution` impl, bitmask
arithmetic in the oracle
(`(mask >> i) & 1`, `1 << n`),
recursion over a `Vec[u8]` in the
brute arm, and quoting harness
answers with `f"\"{x}\""` so empty
answers show as `""`. No silent
workarounds were needed: every
construct in the arms is the natural
spelling probed above, and there are
no known gaps.

All three arms print the same 3
lines: the three examples above plus
`"a"` (a single letter stays),
`"ab"`, `"az"` and `"za"` (a
consecutive pair, the last two
across the circular `'a'`/`'z'`
seam, all `""`), `"aa"` (equal
letters are not consecutive, stays),
`"ac"` (a gap of two, stays),
`"abcd"` and `"dcba"` (both `""`),
`"abca"` (remove `"bc"`, giving
`"aa"`), `"ccba"` (remove the middle
`"cb"`, giving `"ca"`, which beats
`"cc"`), `"zabc"` (remove `"za"`,
then `"bc"`, giving `""`), `"azby"`
(removing `"az"` would give the
larger `"by"`, so it stays),
`"zyxwv"` (`"v"`) and `"aceg"` (no
consecutive pair, stays), in order:
`"a" "" "zdce" "a" "" "" "" "aa"
"ac" "" "" "aa" "ca" "" "azby" "v"
"aceg"`; a big case of eight
length-12 strings (`"abcdezabcdez"`,
`"abcdabcdabcd"`, `"ccbaabccbaab"`,
`"zdcezdcezdce"`, `"zyxwvutsrqpo"`,
`"acegikmoqsuw"`, `"aabbaabbaabb"`
and `"azbyazbyazby"`), length 12 so
the brute arm's removal tree stays
feasible, folding every answer (`big
case: checksum 863644570`); and 1000
random cases from the LCG (seed
`3563`: length uniform in 1..10,
then that many letters drawn from
`{a, b, c, d, e, z}` -- a small
alphabet with the circular seam
represented, so consecutive pairs
are common and the brute arm stays
feasible) (`1000 random cases:
checksum 150551467`). Every checksum
folds a string answer as `check =
(check * 131 + length) % 1000000007`,
then per letter `check = (check *
131 + (letter - 'a' + 1)) %
1000000007`, so the empty string
folds in only its zero length.
`lexicographically_smallest_string.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: a breadth-first walk over
bitmasks of surviving positions. A
move deletes two survivors that are
adjacent in the surviving order and
consecutive in the circular
alphabet; the answer is the smallest
surviving string over all reachable
masks, the full mask included for
zero removals. No deletable-interval
table or suffix DP (the star arm),
no interval DP storing answer
strings (the Solution arm), no
recursive removal tree over strings
(the brute arm). 1000 random strings
from the LCG (seed `3563`, the same
generation as the harness), plus an
exhaustive sweep of every string
over `{a, b, c, z}` of length 1..6
and the structured harness cases
(the 17 shown cases and the eight
length-12 big cases), each checked
against the oracle on all three
arms.

| | property |
|---|---|
| P1 | the three arms equal the oracle |
| P2 | the answer is at most `s` itself (zero removals is allowed) |
| P3 | the answer is no longer than `s` and has the same parity of length |
| P4 | the answer is a subsequence of `s` |
| P5 | the three examples, on every arm |
| P6 | idempotence: the answer is a fixed point |
| P7 | a removable `"ab"` tacked on either end never makes the answer larger |
| P8 | a string of one repeated letter is its own answer |
| P9 | the answer consists of lowercase letters |
| P10 | no single adjacent removal from `s` beats the answer |
| P11 | a removable `"ab"` inserted in the middle never makes the answer larger |
| P12 | each generated case is in the valid domain: length 1..10 over `{a, b, c, d, e, z}` |
| P13 | the arms agree with each other |
| P14 | the answer for `s + s` is at most the answer for `s` doubled |
| P15 | every string over `{a, b, c, z}` of length 1..6, plus the structured cases, all arms against the oracle |

All 42,455 checks pass: `1000 cases:
checksum 150551467, 42455 checks
over 3 arms: 0 failures`. The
checksum folds in each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 40
random strings of length 250 (the
constraint maximum) over `'a'..'z'`
generated in the loop from the LCG
(seed `3563`): 250 letters per case,
each `draw % 26`, folding every
answer into the checksum as in the
harness. Generation is inside the
timed region for every
implementation; per case the
deletable table scans a partner for
each of ~31k even-length intervals,
so the table dominates. Every
implementation prints `40 cases:
checksum 74567057`; that sink was
verified on the Kara bench source
(via `karac __mir-run`), the Rust
mirror (`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror,
and `bench.sh` checks the compiled
Kara sink against the Rust, C and Go
mirrors before timing. The Go mirror
is written but untested -- no Go
toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 1.1-1.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 56 ms, Rust 42 ms (40 ms overflow-checks), C 38 ms, Python 2971 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
