# 3456. Find Special Substring of Length K

Given a string `s` and an integer `k`, determine whether
there exists a substring of length exactly `k` in `s` such
that all the characters in the substring are the same, the
character immediately before the substring (if it exists) is
different from those characters, and the character
immediately after the substring (if it exists) is also
different. Return `true` if such a substring exists, and
`false` otherwise.

```
s = "aaabaaa", k = 3   ->  true
s = "abc", k = 2       ->  false
```

**Constraints:** `1 <= s.length <= 100`; `s` consists only of
lowercase English letters; `1 <= k <= s.length`. The arms
also honour `k > s.length` (no substring fits, so `false`),
which the harness and the differential both exercise. Each
arm is `fn has_special_substring(s: String, k: i64) -> bool`
(the solution arm as `Solution.has_special_substring`; the
brute arm as `has_special_substring_brute`).

## Approaches

| file | mechanism |
|---|---|
| `find_special_substring_of_length_k.kara` ★ | a run-length scan: a special substring is exactly a maximal run of one letter whose length is `k` (a longer run spoils every length-`k` piece of it with a same-letter neighbour on at least one side), so one `chunk_by` chain over the bytes, grouping adjacent equal bytes, asks whether any run has length `k` |
| `find_special_substring_of_length_k_solution.kara` | the Solution template's arm: every length-`k` window from the `windows(k)` iterator, kept when all its bytes are equal and the bytes just before and just after the window (where they exist) differ from it, with the boundary probes spelled out per window |
| `find_special_substring_of_length_k_brute.kara` | every substring checked literally: for each pair of endpoints the substring between them is tested against the statement as written -- length `k`, all letters the same, neighbours different -- O(n^3) where the other arms do O(n) and O(n k) |
| `differential.kara` | the three arms against a change-point oracle, eight more properties |

Idiomatic probing notes. `group_by` was probed first for the
star arm and does not exist on the byte slice (`no method
'group_by' on type 'Slice'`); `chunk_by`, the Rust name for
grouping adjacent equal elements, is the surface that works:
`s.bytes().chunk_by(|a, b| a == b).into_iter().any(|run| run.len() == k)`
as written, so no feature gap is filed -- the grouping the
arm wants is there under its Rust name. The solution arm's
`b.windows(k).iter().enumerate().any(...)` with the
destructured `(i, w)` pattern, `w.iter().all(|c| c == w[0])`
inside it, and the boundary probes indexing the collected
byte vector also work as written; collecting the bytes needs
`s.bytes().iter().collect()`, the bare
`s.bytes().collect()` being rejected with a hint to insert
`.iter()`. The harness's `String.from_utf8((0..n).map(...).collect()).unwrap()`
random-string builder, `"aaab".repeat(2500)`, and the
differential's `s.bytes().iter().rev().collect()`,
letter-shift `map`, and `s + "z" + s` concatenation also work
as written. No other feature gap found; nothing here needs a
ledger row.

All three arms print the same 3 lines: the examples above
plus `"a"` at `k = 1`, `"aaa"` at `k = 3`, `2` and `1`,
`"ab"` at `k = 1`, `"aaab"` at `k = 2` and `1`, `"aabbaa"` at
`k = 2` and `1`, `"abc"` at `k = 3`, `"abcaaa"` at `k = 3`,
and `"aa"` at `k = 3` (past the end)
(`true false true true false false true false true true false false true false`);
a big case, `"aaab"` repeated 2500 times (10000 letters) at
`k = 3` (`big case: true`); and 2000 random cases from the
LCG (1..100 letters over the first 1..3 letters of the
alphabet, `k` in `1..n`)
(`2000 random cases: checksum 161296850`). The checksum folds
each answer in as `check = (check * 131 + got) % 1000000007`
with `got` 1 for `true` and 0 for `false`.
`find_special_substring_of_length_k.py` mirrors the ★ arm,
`itertools.groupby` and all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
change-point oracle: list `0`, every index whose letter
differs from its predecessor's, and `n`, and ask whether any
two consecutive points are exactly `k` apart -- the gaps are
the maximal runs, but no arm builds the boundary list.
1500 random cases from the same LCG generation as the
harness.

| | property |
|---|---|
| P1 | the three arms equal the change-point oracle |
| P2 | reversing the string preserves the answer |
| P3 | shifting every letter up the alphabet preserves the answer |
| P4 | with `k = n + 1` every arm answers `false` |
| P5 | at `k = n` the answer is whether the string is one letter throughout |
| P6 | a constant string answers `true` exactly at `k = n` |
| P7 | an alternating string answers `true` exactly at `k = 1` |
| P8 | a `true` answer survives doubling the string around a separator letter |
| P9 | the arms agree |

All 21,000 checks pass: `1500 cases: checksum 297301184,
21000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random strings from the LCG
(8000..12000 letters over `a`/`b`, `k` in `14..18`, long
enough that a run of exactly `k` is uncommon so most cases
scan the whole string), folding each case's answer into the
checksum. Every implementation prints
`2000 random cases: checksum 844720673`; that sink was verified
identical across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation, and at ~20 million LCG steps per run it
dominates: the run scan itself is one sequential sweep over
each string, so the compiled implementations cluster together
and the numbers mostly price the generator.

BENCHTAB

Measured by hand under the build lock (load average about
1.2 at the start, rising to about 6.2 by the end with sibling
katas benching on the same VM, so the medians are soft), one
warmup run then medians of 5 runs: Kara 484 ms, Rust 341 ms
(487 ms with overflow checks on), C 423 ms, and Python
26.1 s (median of 3). The Go mirror is written but untested
-- no Go toolchain on this machine.
