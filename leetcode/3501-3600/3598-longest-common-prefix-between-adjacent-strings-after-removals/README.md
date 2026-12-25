# 3598. Longest Common Prefix Between Adjacent Strings After Removals

You are given an array `words` of
strings. For each index `i`, remove
`words[i]` from the array and look at the
adjacent pairs in what remains:
`answer[i]` is the length of the longest
common prefix (LCP) among those pairs, or
`0` if fewer than two words remain (so
there is no adjacent pair). Return the
array `answer`.

```
["jump", "run", "run", "jump", "run"]
    -> [3, 0, 0, 3, 3]
["dog", "racer", "car"] -> [0, 0, 0]
```

In the first example the adjacent LCPs
are `0, 3, 0, 0` (`run`/`run` sharing all
three letters). Removing either `run` of
that pair leaves no shared prefix at all,
while removing any other word leaves the
`run`/`run` pair -- or, removing the
second `jump`, creates a new `run`/`run`
adjacency -- so those answers are `3`. In
the second example no two neighbours, and
no bridge pair (`dog`/`car`), share a
first letter.

**Constraints:** `1 <= n <= 10^5`,
`1 <= words[i].length <= 10^4`, lowercase
English letters, and the sum of lengths
is at most `10^5`. Each arm is `fn
longest_common_prefix(words: Vec[String])
-> Vec[i64]` (the solution arm as
`Solution.longest_common_prefix`; the
brute arm as
`longest_common_prefix_brute`). Removing
a word when `n <= 2` leaves at most one
word, so every answer is `0`; the empty
array, below the constraint floor,
answers the empty array in every arm.

## Approaches

Write `adj[i]` for the LCP length of
`words[i]` and `words[i + 1]`. Removing
`words[i]` destroys `adj[i - 1]` and
`adj[i]`, keeps every other adjacent
pair, and creates at most one new pair:
the bridge `words[i - 1]` / `words[i +
1]`, for interior `i`. So `answer[i]` is
the max of the best surviving pair to the
left, the best surviving pair to the
right, and the bridge LCP. The star arm
precomputes prefix maxima `pref[k] =
max(adj[0..=k])` and suffix maxima
`suff[k] = max(adj[k..])`, making the
left part `pref[i - 2]` and the right
part `suff[i + 1]`, each `O(1)`. The
Solution arm stores `adj` in an iterative
segment tree instead and queries the
range maximum over each surviving side
per removal, `O(log n)` a query, with no
prefix or suffix maxima anywhere. The
brute arm assumes none of this: it builds
the remaining array for each removal and
recomputes every adjacent pair's LCP from
scratch, so the differential can check
all three against an independent oracle
that never computes an LCP length at all.

| file | mechanism |
|---|---|
| `longest_common_prefix.kara` ★ | prefix/suffix maxima of the adjacent LCPs plus the bridge: `answer[i] = max(pref[i - 2], suff[i + 1], lcp(words[i - 1], words[i + 1]))` with missing parts read as `0`; `O(total length + n)` time |
| `longest_common_prefix_solution.kara` | the Solution template's arm: an iterative segment tree over `adj` (leaves at `size..size + m`, internal nodes the max of their children), queried for the range maximum over each surviving side `[0, i - 1)` and `[i + 1, m)` per removal, raised by the bridge LCP; no prefix/suffix maxima; `O(total length + n log n)` time |
| `longest_common_prefix_brute.kara` | the statement literally: for each `i`, build the array with `words[i]` removed and recompute every remaining adjacent pair's LCP from scratch, keeping the largest, `0` if fewer than two words remain; no pair is ever reused between removals; `O(n^2)` pair scans, small inputs only |
| `differential.kara` | the three arms against an independent oracle (for each removal, try candidate lengths from the longest remaining word downwards and test by prefix-slice equality whether any remaining adjacent pair shares a prefix of that length -- no LCP computation, no surviving-pair reasoning, no segment tree), eighteen properties in all, an exhaustive sweep of every array of 1..3 words over `{a, b, aa, ab, ba, bb}`, and the structured harness cases |

Idiomatic probing notes. Words are
collected once with
`words[i].chars().collect()` into a
`Vec[Vec[char]]` and LCPs scan those;
bare parameters borrow, so `cases[i]` and
`chars[i]` pass straight into the arms
and `lcp_len` with no `ref` at the call
site and no clone, while pushing a word
out of a collection does need
`words[j].clone()` (the brute arm's
remaining array). Random letters are
built with `char.try_from(97 +
pick).unwrap()` pushed onto a `String`:
the direct cast `(97 + pick) as char` is
rejected with `error[E_INT_AS_CHAR]:
cannot cast i64 to char directly because
not every integer is a valid Unicode
scalar ...; help: char.try_from(n)
returns Result[char, _]`, and the
differential's appended-word helper
takes its extra word as `own String`
after the bare-parameter diagnostic
pointed at exactly that. Both are the
language working as designed, with the
diagnostic naming the intended idiom; no
silent workarounds were needed; gaps:
none.

All three arms print the same 3 lines.
The first line is the answer vectors of
the two examples above plus extras, each
bracketed: a single word (`[0]`); a pair
(`[0 0]`); a strong pair on the left and
on the right with a bridge that does not
reproduce it (`[0 0 2]`) and one that
does (`[0 2 0]`); a descending run of
adjacent LCPs `3, 2, 0` (`[2 2 3 3]`);
equal adjacent LCPs with a dead last pair
(`[3 3 3 3]`); three identical words
(`[2 2 2]`); a one-letter word among its
extensions (`[1 1 1 1]`);
`flower`/`flow`/`flight` (`[2 2 4]`); and
the empty array (`[]`): `[3 0 0 3 3] [0 0
0] [0] [0 0] [0 0 2] [0 2 0] [2 2 3 3]
[3 3 3 3] [2 2 2] [1 1 1 1] [2 2 4] []`;
a big case of 400 words, word `i` being
`(i * 7) % 13` copies of `a`, then a
letter cycling `b`/`c`/`d`, then `i % 5`
copies of `c`, so adjacent and bridge
LCPs vary with the run lengths (`big
case: checksum 797582846`); and 1000
random cases from the LCG (seed `3598`:
`n` uniform in `1..9`, an alphabet of
`2..4` letters from `a`, word lengths
uniform in `1..7`, so shared prefixes are
common and the `n <= 2` all-zero cases
recur) (`1000 random cases: checksum
349941667`). Every checksum folds the
answer length first and then each answer
as `check = (check * 131 + ans + 1) %
1000000007`. The constraint ceilings are
not in the harness because the brute arm
is quadratic in `n`; the differential
checks them on the star and Solution
arms. `longest_common_prefix.py` mirrors
the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
for each removal it tries candidate
lengths from the longest remaining word
downwards and asks, by direct
prefix-slice equality (`words[a][0..len]
.to_string() == words[b][0..len]
.to_string()`), whether any two words
adjacent in the remaining array share a
prefix of that length; the first length
that succeeds is the answer, `0` if none
does. No LCP length is ever computed, no
surviving pair is reasoned about, and
there is no segment tree. Cases are 1000
random cases from the LCG (seed `3598`,
the same generation as the harness), an
exhaustive sweep of every array of 1..3
words over `{a, b, aa, ab, ba, bb}` (258
arrays), the structured harness cases,
and the constraint ceilings, each checked
on all three arms where applicable (the
brute arm and the oracle are not fed the
ceilings).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `[3, 0, 0, 3, 3]` and `[0, 0, 0]`, on the star arm |
| P6 | one answer per word |
| P7 | every answer is between `0` and the longest word |
| P8 | with at most two words every answer is `0` |
| P9 | reversing the array reverses the answers |
| P10 | appending `"z"` leaves the first `n` answers unchanged, and removing the appended word answers the original best adjacent LCP |
| P11 | appending the same letter to every word raises each answer by at most one and never lowers it |
| P12 | truncating every word to two letters truncates each answer to exactly its minimum with `2` |
| P13 | each answer is at least its bridge pair's LCP and at most the better of the original best adjacent LCP and the bridge |
| P14 | each generated case is in the valid domain: `n` in `1..9`, lengths in `1..7`, letters in `a`..`d` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every array of 1..3 words over `{a, b, aa, ab, ba, bb}`, all arms against the oracle |
| P17 | the structured harness cases, all arms against the oracle |
| P18 | at the ceilings, on the star and Solution arms: ten words of length `10^4` (total length `10^5`), all `a`, answer `10^4` at every removal; `10^4` one-letter words cycling `a`/`b`/`c` answer `0` everywhere; `10^4` copies of `"a"` answer `1` everywhere |

All 13,819 checks pass: `1000 cases:
checksum 349941667, 13819 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer vector as in the
harness.

## Benchmarks

The bench runs the ★ arm on 4000 cases
generated in the loop: each case draws
`n` uniform in `48..79` from the LCG
seeded `3598` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`), then a 24-letter base
over `a`..`d`; each word is a prefix of
the base truncated to `8..23` letters
plus a random suffix of `4..15` letters
over `a`..`d`, so adjacent and bridge
pairs share long prefixes and the LCP
scans do real work rather than dying on
the first letter. Generation is inside
the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + ans +
1) % 1000000007`. The sink is `4000
cases: checksum 814142096`; it was
verified on the Rust mirror (`rustc -O`),
the C mirror (`clang -O3`) and the Python
mirror, and the Kara bench source passes
`karac check` (its sink is verified by
the coordinator's `karac build
--release` run). The Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.0-1.3, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python
3): Kara 95 ms, Rust 68 ms (68 ms
overflow-checks), C 28 ms, Python 3009
ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no
Go toolchain.
