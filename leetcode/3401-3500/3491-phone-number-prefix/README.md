# 3491. Phone Number Prefix

You are given an array `numbers` of digit strings.
Return `true` if no number in the array is a
prefix of another number, and `false` otherwise.
Equal strings are prefixes of each other, so any
duplicate makes the answer `false`.

```
numbers = ["911", "91125", "222"]  ->  false
numbers = ["123", "456", "789"]    ->  true
```

**Constraints:** not publicly verified (the
problem is premium; the statement and examples
above are the publicly confirmed part), so no
official bounds are claimed here. The arms are
designed for `n` up to at least `10^4` with string
lengths up to about 15: the star arm is linear in
the total length, and the harness and bench below
exercise `n = 2000` (length 8) and `n = 5000`
(length 10) respectively. Each arm is
`fn phone_prefix(numbers: Vec[String]) -> bool`
(the solution arm as `Solution.phone_prefix`; the
brute arm as `phone_prefix_brute`), keeping
LeetCode's own method name (`phonePrefix`) for the
question.

## Approaches

A conflict is a pair of distinct indices `i != j`
with `numbers[i]` a prefix of `numbers[j]`. The
three arms look for that pair three different
ways: by walking a shared trie, by sorting so
conflicts become adjacent, and by testing every
ordered pair outright.

| file | mechanism |
|---|---|
| `phone_number_prefix.kara` ★ | digit-trie arena: `children` is a `Vec[Vec[i64]]` of rows of 10 child node indices (`-1` absent, node 0 the root) and `terminal` a `Vec[bool]` marking ends of inserted numbers; inserting each number detects a walk through a terminal node (an earlier number is its prefix), ending on a terminal node (a duplicate), or ending on a node with a child (it is a prefix of an earlier, longer number); O(total length) time, O(total length · 10) arena space worst case |
| `phone_number_prefix_solution.kara` | the Solution template's arm: sort a copy of the numbers and check adjacent pairs only -- in lexicographic order the strings having a given string as a prefix form a contiguous block starting right after it, so any conflict (duplicates included) already shows up as `sorted[i + 1].starts_with(sorted[i])` for some `i`; O(n log n · length) time, O(n) space for the copy |
| `phone_number_prefix_brute.kara` | no trie, no sorting: for every ordered pair `i != j`, test `numbers[j].starts_with(numbers[i])` directly, catching shorter-first, longer-first and duplicate conflicts with the same test; O(n² · length) time, O(1) extra space |
| `differential.kara` | the three arms against a literal oracle that defines prefix character by character (no `starts_with`, no trie, no sorting) over all ordered pairs, twelve more properties |

Idiomatic probing notes. Almost everything probed
worked as written: `Vec[String]` arguments built
from string literals, `sorted.sort()` on a
`Vec[String]` copy, `sorted[i + 1].starts_with(
sorted[i].as_str())`, `for c in s.chars()` with
digit value `(c as i64) - 48`, the trie arena as
`Vec[Vec[i64]]` rows from `Vec.filled(10, -1)`
plus a `Vec[bool]` of terminal flags, building
digit strings with `String.new()` and `s.push(
digits[d])` where `digits` is
`"0123456789".chars().collect()`, string
concatenation with `+`, `chars().map(...).
collect()` into a `String` in the differential,
an `if` expression yielding a `Vec[String]`, and
printing booleans through `f"{x}"`. Two natural
first attempts were rejected with exact
diagnostics, and the code above is written the
way the compiler directs rather than around a
silent workaround: `(48 + d) as char` fails with
`error[E_INT_AS_CHAR]: cannot cast 'i64' to 'char'
directly because not every integer is a valid
Unicode scalar (surrogate range, values above
'0x10FFFF'); help: 'char.try_from(n)' returns
'Result[char, _]'` (the digit lookup table avoids
the cast entirely), and collecting `Vec[String]`
pieces into a `String` fails with `error[E0200]:
trait bound 'C: FromIterator[String]' is not
satisfied; 'String' implements
'FromIterator[char]', not 'FromIterator[String]';
collect the pieces into a 'Vec[String]' and join
them, 'pieces.join("")'`. No other feature gap
found.

All three arms print the same 3 lines: the two
examples above plus single `["5"]`, duplicates
`["12", "12"]`, the chain `["1", "12", "123"]`,
longer-first `["123", "12"]`, leading zero
`["012", "12"]` (distinct, `true`), `["0", "00"]`,
disjoint same-length `["111", "222", "333"]`,
prefix only via the longer string first
`["222", "91125", "911"]`, `["12", "1234", "999"]`,
shared first digit but no prefix `["12", "13",
"14"]`, `["0"]`, `["0", "1", "2"]`, `["10", "100",
"101"]`, `["100", "101", "102"]`, `["999", "99"]`,
`["01", "001", "0001"]`, a single length-15
string, that string with its length-14 prefix,
`["555", "556", "557"]` and `["5", "55", "555"]`
(flattened: `false true true false false false
true false true false false true true true false
true false true true false true false`); a big
case, `n = 2000` strings of length 8 with digits
drawn in order from the LCG (seed 1234567), sized
so the brute arm's pairwise scan (about 4M
`starts_with` checks) still finishes while the
star and solution arms handle far larger inputs,
which answers `big case: checksum 1` (the answer
is `true`); and 1000 random cases from the LCG
(seed 3491: `n` in `1..8` drawn first, then for
each string a length in `1..4` and digits from
`0..2`, a small alphabet so prefixes and
duplicates are common) (`1000 random cases:
checksum 280740380`). The checksums fold in each
answer as `check = (check * 131 + bit) %
1000000007` with `bit` 1 for `true` and 0 for
`false`. `phone_number_prefix.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: `a` is a prefix of `b`
exactly when `a` is no longer than `b` and every
character of `a` equals the character of `b` at
the same position, compared character by
character -- no `starts_with`, no trie, no
sorting. The answer is `true` exactly when no
ordered pair `i != j` has `numbers[i]` a prefix
of `numbers[j]`. 1000 random cases from the LCG
(seed 3491, the harness distribution: `n` in
`1..8`, lengths in `1..4`, digits from `0..2`).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | reversing the order keeps the answer |
| P3 | rotating the order keeps the answer |
| P4 | appending a duplicate of an existing number answers `false` |
| P5 | a single number answers `true` |
| P6 | appending an extension of an existing number answers `false` |
| P7 | prefixing every number with the same digit keeps the answer |
| P8 | doubling every character of every number keeps the answer |
| P9 | removing elements preserves a `true` answer (checked on the list without its last element; a `false` list is reproduced by restoring it) |
| P10 | shifting every digit by one (mod 10) keeps the answer |
| P11 | the sorted-adjacent characterisation agrees with the oracle |
| P12 | appending `"9"` keeps the answer (random digits are `0..2`, so nothing starts with or equals `"9"`) |
| P13 | the arms agree |

All 16,000 checks pass: `1000 cases: checksum
280740380, 16000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 200 cases of
`n = 5000` length-10 digit strings from the LCG
(seed 3491), folding each answer (as 1 or 0) into
the checksum. Equal-length strings can only
conflict by being equal, so prefix collisions are
rare and the full trie (up to 50,001 arena nodes)
is built for essentially every case. Every
implementation prints `200 random cases: checksum
379725857`; that sink was verified identical
across the Kara, Rust (including
overflow-checks), C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against
the mirrors before timing. Generation is inside
the timed region for every implementation; per
case it draws 50,000 digits and then inserts
5,000 strings into the trie, so generation and
the trie pass are the same order of magnitude.
The Go mirror is written but untested -- no Go
toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (waited 1021s behind bugs-c; load about 1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 446 ms, Rust 1026 ms (1048 ms overflow-checks), C 59 ms, Python 9.46 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.