# 3460. Longest Common Prefix After at Most One Removal

Given two strings `s` and `t`, return the length of the
longest common prefix between `s` and `t` after removing
at most one character from `s`. `s` can be left without
any removal. The removal is from `s` only, never from
`t`.

```
s = "madxa", t = "madam"     ->  4   (remove s[3]: "mada")
s = "leetcode", t = "eetcode" ->  7   (remove s[0])
s = "one", t = "one"         ->  3   (no removal needed)
s = "a", t = "b"             ->  0
```

**Constraints:** `1 <= s.length <= 10^5`;
`1 <= t.length <= 10^5`; `s` and `t` contain only
lowercase English letters. Each arm is
`fn longest_common_prefix(s: String, t: String) -> i64`
(the solution arm as `Solution.longest_common_prefix`;
the brute arm as `longest_common_prefix_brute`), keeping
LeetCode's own method name for the question.

## Approaches

| file | mechanism |
|---|---|
| `longest_common_prefix_after_one_removal.kara` ★ | two pointers, one skip: walk `i` through `s` and `j` through `t` together, matching letters advancing both; the first mismatch spends the one removal on `s[i]` (removing an earlier letter would break the prefix already matched, and removing a later one cannot fix this mismatch), and a second mismatch ends the prefix, so the answer is how far `j` got |
| `longest_common_prefix_after_one_removal_solution.kara` | the Solution template's arm: binary search on the answer length with rolling-hash feasibility -- a length `len` is feasible when `t[0..len]` can be matched after removing at most one letter from `s`, either with no removal (the prefixes are equal) or with the removal at some `s[k]`, `k < len` (`s[0..k] = t[0..k]` and `s[k + 1..len + 1] = t[k..len]`), each equality tested in O(1) by base-31 prefix hashes modulo 1000000007; feasibility is monotone in `len`, so binary search finds the largest feasible length. No pointer walk and no greedy skip: every removal position is weighed at every probed length (the single modulus makes this arm probabilistic in principle, with collision odds negligible at these lengths) |
| `longest_common_prefix_after_one_removal_brute.kara` | try every choice literally: for `skip = -1` (remove nothing) and for each index of `s`, walk the two strings counting the common prefix of `t` with `s` minus that letter, and keep the largest count, with no observation about where the removal has to sit |
| `differential.kara` | the three arms against a literal slicing oracle, ten more properties |

Idiomatic probing notes. Indexing a string directly is
rejected, with the diagnostic pointing at the byte view
the arms use: `error[E0268]: String does not support
indexing with []` -- "s[i] would hide an O(n) scan --
Strings are UTF-8 encoded and characters are
variable-width", help: "use s.char_at(i) for the i-th
character (O(n)) ... or s.bytes()[i] for raw byte access
(O(1))". Slicing works but yields a `Str` view, not an
owned `String`: building the oracle's modified string as
`s[0..r] + s[r + 1..n]` is rejected with
`error[E0208]: '+' on 'Str' needs an owned 'String' on
its left`, and fixing only the left operand is rejected
again with `error[E0208]: '+' on 'String' requires a
'String' right operand, found 'Str'`; passing a slice
where an arm takes `String` is
`error[E0200]: expected 'ref String', found 'Str'`. The
diagnostics name the fix (`.to_string()`), and the
oracle, the differential's dropped/truncated strings and
the bench's inserted-letter construction all take owned
copies that way -- a deliberate view/owned distinction
with an exact diagnostic, not a silent workaround. The
oracle's `if r < 0 { s } else { ... }` also drew
`error[E0212]: type mismatch in branches: expected
'ref String', found 'String'` (the parameter is a `ref
String`), fixed with `s.clone()`, and an explicit
`as i64` on the hash's byte term drew a
`warning[lossless_cast]` (u8 widens to i64 implicitly),
so it was dropped. What works as written: comparing a
slice with a literal (`s[0..1] == "a"`), `s.starts_with`
and `s[0..3]` in probes, the `-1..n` range over "remove
nothing, or remove index r", `ref Vec[u8]` helper
parameters, `"a".repeat(100000)`, and the usual
`s.bytes().iter().collect()`. No feature gap found;
nothing here needs a ledger row.

All three arms print the same 3 lines: the examples above
plus `"a"/"a"`, `"ab"/"b"` and `"ba"/"a"` (remove the
first letter), `"ab"/"a"`, `"abc"/"bc"` and `"abc"/"ac"`,
`"abc"/"adc"` (no removal beats the plain prefix 1),
`"aaaa"/"aaa"` and `"aaaa"/"aaaa"`, `"zyx"/"xyz"` (no
single removal from `s` brings an `x` to the front),
`"aab"/"aaab"` (removing only helps `t`'s side, so the
plain prefix 2 stands), `"aaab"/"aab"`, `"abcd"/"abxd"`,
and `"abxcd"/"abcd"`
(`4 7 3 0 1 1 1 1 2 2 1 3 4 0 2 3 2 4`);
a big case, `s` = `"b"` followed by 99999 copies of `"a"`
against `t` = 100000 copies of `"a"` (both at the
constraint maximum), removing `s[0]` to match 99999
letters (`big case: 99999`) -- the removal sits at the
front so the brute arm's every-removal scan also
finishes, every other removal leaving the leading `"b"`
facing an `"a"` and stopping at once; and 2000 random
cases from the LCG (`s` and `t` of 1..40 letters over
the first 1..4 letters of the alphabet, a small alphabet
so that matches and the one removal actually matter)
(`2000 random cases: checksum 726331589`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`longest_common_prefix_after_one_removal.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal oracle: for every choice (remove nothing, or
remove `s[r]`) it builds the modified string by slicing
and counts its common prefix with `t` letter by letter,
exactly as the statement reads. No skip observation, no
hashing, no binary search. 1500 random cases from the
same LCG generation as the harness.

| | property |
|---|---|
| P1 | the three arms equal the literal slicing oracle |
| P2 | the answer is at least the plain common prefix and at most the shorter length |
| P3 | against itself the answer is the whole string |
| P4 | against `s` with its first letter dropped, the answer is `n - 1` |
| P5 | shifting every letter of both strings up the alphabet preserves the answer |
| P6 | appending the same letter to both strings extends the answer by at most one |
| P7 | prepending the same letter to both strings extends the answer by exactly one |
| P8 | against `"a"` the answer is 1 exactly when `s` starts with `a` or removing `s[0]` brings an `a` to the front |
| P9 | constant strings match up to the shorter one |
| P10 | truncating `t` cannot increase the answer |
| P11 | the arms agree |

All 22,500 checks pass: `1500 cases: checksum 392352073,
22500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 500 random cases from the
LCG: `t` is 6..10 blocks of 2000..4000 copies of one
letter drawn from `a`..`d`, and `s` is `t` with one extra
letter from `a`..`d` inserted at a random position, so
the scan runs the full length of both strings, folding
each case's answer into the checksum. Every
implementation prints
`500 random cases: checksum 140302032`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation; building the block strings and the
inserted copy is the same order of magnitude as the scan
itself.

BENCHTAB

Measured by hand under the build lock (1-minute load
average about 1.5 at the start and 1.1 at the end, with
sibling katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 whole-process
runs: Kara 90 ms, Rust 32 ms (31 ms with overflow checks
on), C 26 ms, and Python 4.5 s (median of 3). The Go
mirror is written but untested -- no Go toolchain on this
machine.
