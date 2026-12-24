# 2330. Valid Palindrome IV

Given a string `s` of lowercase English letters, return `true`
if it can be made a palindrome by changing characters in
exactly one or two operations (one character per operation),
and `false` otherwise.

```
s = "abcdeca"  ->  true
s = "abbab"    ->  true
s = "abca"     ->  true
```

`"abcdeca"` has two mismatched mirror pairs (`b`/`c` and
`c`/`e`), `"abbab"` has two (`a`/`b` and `b`/`a`), and `"abca"`
has one (`b`/`c`).

Each arm is `fn make_palindrome(s: Str) -> bool` (the solution
arm as `Solution.make_palindrome`; the brute arm as
`make_palindrome_brute`). A mismatched mirror pair costs exactly
one change -- rewrite either side to match the other -- and a
matched pair costs none, so the answer is `true` exactly when at
most two pairs mismatch. That also covers the statement's
"exactly one or two": zero mismatches can still spend a
wasteful change (the centre character of an odd length, or both
sides of one pair), one or two mismatches are fixed directly,
and three or more cannot be fixed in two changes. The centre
character of an odd length never matters.

## Approaches

| file | mechanism |
|---|---|
| `make_palindrome.kara` ★ | two pointers over `s.bytes()`, counting mismatched mirror pairs and stopping at the third |
| `make_palindrome_solution.kara` | the Solution template's arm in iterator form: `s.chars().zip(s.chars().rev())`, `take(s.len() / 2)` pairs so the mirrored second half is not double-counted, `filter` the differing pairs and `count() <= 2` |
| `make_palindrome_brute.kara` | try every choice of up to two positions to change (sentinel index `n` = change nothing), accepting a choice when every mirror pair it leaves untouched already matches; O(n^3) |
| `differential.kara` | the three arms against a direct mismatch-count oracle, seven more properties |

Probing notes: the iterator arm is written exactly as it would
be in Rust -- `chars().zip(chars().rev())` with
`take`/`filter`/`count` all compose, and a `take(3)` after the
`filter` (stop at the third mismatch) also checks and runs.
`s.bytes()` gives an indexable byte vector for the two-pointer
arm, and `bytes().iter().zip(bytes().iter().rev())` works too.
One thing to know rather than a gap: `s.len()` counts bytes,
which equals the character count only because the input is
lowercase ASCII; the solution arm's `take(s.len() / 2)` relies
on that. No idiomatic gaps or compiler bugs surfaced, so no
ledger entry.

The three arms print the same 3 lines: the examples above plus
`"a"`, `"aa"`, `"ab"`, `"abc"`, `"abcd"` and `"abcde"` (all at
most two mismatches), `"abcdef"` and `"xyzabc"` (three
mismatches each), and `"racecar"` (`1 1 1 1 1 1 1 1 1 0 1 0`);
a big sweep of every string over `abc` of length 1..7,
enumerated by base-3 code (`big sweep: 3279 combos, 2415
palindromable, checksum 106966713`); and 2000 random cases from
the LCG (length 1..16 over `abcd`) (`2000 random cases: 896
palindromable, checksum 136515107`). Every checksum folds in
the answer as 1/0 via `(check * 131 + got) % 1000000007`.
`make_palindrome.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
mismatch-count oracle (every mirror pair counted by index, no
early stop). 1500 random cases from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the mismatch-count oracle |
| P2 | reversing the string changes nothing |
| P3 | rotating every letter `a->b->c->d->a` changes nothing |
| P4 | mirroring the left half over the right is always palindromable |
| P5 | fixing the first mismatched pair never breaks a palindromable string |
| P6 | wrapping in a matched pair `a...a` changes nothing |
| P7 | replacing the centre character of an odd length changes nothing |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 859113994, 16500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100000 random cases from the LCG
(length 1..48 over `abcd`). Every implementation prints
`100000 random cases: checksum 477353202`.

BENCHTAB

Measured by hand under the build lock (load average about 2
from sibling kata work), medians of 15 runs: Kāra 12.4 ms (min
11.1 ms), Rust 22.4 ms (min 14.6 ms), C 11.0 ms (min 10.2 ms),
and Python 1529 ms (min 1438 ms, median of 5). Most of the
compiled time is case generation (the LCG and string building),
which every mirror does identically; the two-pointer scan
itself exits at the third mismatch, usually within a few pairs.
The Go mirror is written but untested -- no Go toolchain on
this machine.
