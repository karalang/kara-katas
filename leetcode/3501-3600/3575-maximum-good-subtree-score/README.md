# 3575. Maximum Good Subtree Score

You are given a tree rooted at node `0` with
`n` nodes. Each node `i` has a value
`vals[i]` and a parent `par[i]`, with
`par[0] = -1`. A subset of the nodes in the
subtree of a node is good if every digit
from `0` to `9` appears at most once across
the decimal representations of the selected
values; a value with a repeated digit, such
as `22`, can therefore never be selected,
and the empty subset is allowed with score
`0`. For each node, its score is the maximum
sum of a good subset within its subtree.
Return the sum of the scores over all nodes,
modulo `1000000007`.


```
vals = [2,3], par = [-1,0] -> 8
vals = [1,5,2], par = [-1,0,0] -> 15
vals = [34,1,2], par = [-1,0,1] -> 42
vals = [3,22,5], par = [-1,0,1] -> 18
```

In the first example the root can take both
values (digits `2` and `3` differ) for `5`,
and the leaf scores `3`, totalling `8`. In
the second, the root takes all three values
for `8` and the leaves score `5` and `2`. In
the third, a chain, the scores from the root
down are `37` (all three values, digits
`3,4,1,2`), `3` and `2`. In the fourth, `22`
has a repeated digit and can never be
selected, so the scores are `8` (`3 + 5`),
`5` and `5`, totalling `18`.


**Constraints:** `n <= 500`, `1 <= vals[i]
<= 10^9`, and `par` describes a valid tree
rooted at `0`. Each arm is `fn
max_good_subtree_score(vals: ref Vec[i64],
par: ref Vec[i64]) -> i64` (the solution arm
as `Solution.max_good_subtree_score`; the
brute arm as
`max_good_subtree_score_brute`). A single
score is at most the sum of ten values of at
most `10^9` with disjoint digits, and the
total is reduced modulo `1000000007` as it
accumulates, so everything fits comfortably
in `i64`.


## Approaches

One observation drives two of the three
arms: a selected value contributes exactly
the set of its decimal digits, so a good
subset is a set of values whose digit masks
(10-bit masks over the digits `0` to `9`)
are pairwise disjoint, and a value with a
repeated digit has no mask and is simply
unselectable. There are only `1024` masks,
so the best sum for each mask is a complete
summary of a subtree. The star arm computes
that summary bottom-up in one depth-first
pass, merging child maps small-to-large; the
Solution arm recomputes a flat mask DP from
scratch for every node; the brute arm
ignores masks entirely and counts digits
literally over every subset, so the
differential can check all three against an
independent recursive-enumeration oracle.


| file | mechanism |
|---|---|
| `max_good_subtree_score.kara` ★ | one DFS returning a `Map[i64, i64]` from digit mask to best good-subset sum for the subtree (at most 1024 entries); children merged small-to-large, the largest child map becoming the base and each other child folded in by combining disjoint mask pairs from a snapshot of the base; the node's own value offered the same way; the map's largest sum is the node's score |
| `max_good_subtree_score_solution.kara` | the Solution template's arm: for each node separately, collect its subtree with an explicit stack and run a flat DP array of 1024 entries indexed by digit mask over the collected values, snapshotting the whole array before each item so no value is used twice; nothing is shared between nodes, `O(n^2 * 1024)` worst case |
| `max_good_subtree_score_brute.kara` | the statement literally: each node's subtree is found by walking parent pointers up from every node, every subset is enumerated as a bitmask, and a subset is good exactly when counting its values' decimal digits one by one never reaches two of any digit; no masks, no DP; `O(n^2 * 2^n)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (for each node, recursively enumerate every subset of its subtree maintaining a literal per-digit count as values are chosen and unchosen; no masks), thirteen more properties, and an exhaustive sweep of every length-5 value assignment over `[3,12,22,34]` on a fixed tree plus the structured harness cases |

Idiomatic probing notes. The mask-to-sum
summary is a `Map[i64, i64]`, and the
natural spellings all work as written:
`Map.new()`, `insert`, `get_or(mask, -1)`
for the absent case, `len()`, and
`entries()` yielding `(mask, sum)` pairs
that destructure in a `for (k, v) in
m.entries()` loop; `get` returns an `Option`
(`Some(20)` when present). The C++/Java
spelling does not exist: `HashMap[i64, i64]`
with `HashMap.new()` fails with
`error[E0100]: undefined name 'HashMap', did
you mean 'Map'?` and `error[E0104]:
undefined type 'HashMap', did you mean
'Map'?`, so `Map` is used throughout. For
the Solution arm's flat array,
`Vec.filled(1024, -1)` is the spelling: a
`[0; 1024]` literal assigned to a `Vec[i64]`
fails with `error[E0200]: a `[v; n]` literal
builds an `Array`, not a `Vec`: write
`Vec.filled(1024, 0)``, naming the fix.
Likewise `a.max()` on a `Vec[i64]` fails
with `error[E0236]: no method 'max' on a
collection: `max` is an iterator method, so
write `.iter().max()``; the arms take their
maxima with explicit loops over map entries
or DP cells instead. Probed and working as
written: recursion returning a `Map[i64,
i64]` while carrying `total: mut ref i64`;
`Vec[Vec[i64]]` children lists built by
pushing an empty `Vec[i64]` per node and
then `ch[par[i]].push(i)`; `dp.clone()`
snapshots; `stack.pop()` bound to `_popped`;
a `Vec[(Vec[i64], Vec[i64])]` of harness
cases read as `cases[i].0` and `cases[i].1`;
tuple returns `(Vec[i64], Vec[i64])` for
generated cases; `and` / `or` / `not`
spellings; and the
`Solution.max_good_subtree_score(vals, par)`
call on the empty `struct Solution {{}}`.
Digit extraction is arithmetic (`v % 10`, `v
/ 10`) in every arm; `(12345).to_string()`
and iterating its `chars()` also work, but
the arithmetic form needs no character-to-
digit conversion. No silent workarounds were
needed.


All three arms print the same 3 lines. The
first line is the answers of the four
examples above (`8`, `15`, `42`, `18`) plus
extras, in order: the unselectable singleton
`[22]`; `[10]`, whose zero digit is fine;
`[101]`, unselectable; `[12,34]` with `par =
[-1,0]`, whose digits are disjoint;
`[12,23]`, which share the digit `2`; a root
with three leaf children `[1,2,3,4]`; a
chain of three `5`s, where every node scores
`5`; the ceiling value `10^9` alone,
unselectable because its zeros repeat;
`123456789` alone, all of whose digits
differ; `[20,3]`; a chain of three
unselectable values `[11,22,33]`; and a root
with three two-digit leaves `[19,28,37,46]`
whose eight digits are all different: `8 15
42 18 0 10 0 80 46 19 15 0 123456789 26 0
241`; a big case folding the answer for
every length-5 value assignment over
`[3,12,22,34]` (1024 assignments, including
the unselectable `22` and several digit
conflicts) on the fixed tree with `par =
[-1,0,0,1,2]` (`big case: checksum
661111785`); and 1000 random cases from the
LCG (seed `3575`: `n` uniform in `1..8`,
values uniform in `1..99` so digit conflicts
are frequent, `par[i]` uniform in `0..i-1`,
small enough for the brute arm's subset
enumeration) (`1000 random cases: checksum
51234223`). Every checksum folds each answer
as `check = (check * 131 + got % 1000000007)
% 1000000007`. `max_good_subtree_score.py`
mirrors the ★ arm and its output is byte-
identical.


## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with the star or
Solution arms: for each node it collects the
subtree by recursion and then recursively
enumerates every subset of it, maintaining a
literal count of each decimal digit as
values are chosen and unchosen (where the
brute arm enumerates subsets as bitmasks and
recounts from scratch), accepting a subset
at the leaf exactly when no count exceeds
one. No digit masks anywhere in the oracle.
Cases are 1000 random cases from the LCG
(seed `3575`, the same generation as the
harness), plus an exhaustive sweep of every
length-5 value assignment over
`[3,12,22,34]` on the fixed tree `par =
[-1,0,0,1,2]`, the structured harness cases,
and singletons, each checked on all three
arms.


| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the four examples, `8`, `15`, `42` and `18`, on the star arm |
| P6 | bounds: the answer is a residue in `[0, 1000000007)`, at most `n` times the sum of all values, and at least the largest selectable single value |
| P7 | renumbering the non-root nodes in reverse order (root fixed) preserves the answer |
| P8 | appending a leaf under the root never hurts |
| P9 | appending an unselectable leaf (`22`) changes nothing |
| P10 | swapping one unselectable root value for another (`22` for `33`) changes nothing |
| P11 | a singleton scores its value when its digits differ and `0` when they do not, including `123456789`, `987654321` and `10^9` |
| P12 | if every value is unselectable (`11` everywhere) the answer is `0` |
| P13 | with distinct single-digit values `1..n` every subset is good, so value `i + 1` is counted once per ancestor including itself |
| P14 | no arm mutates the caller's `vals` or `par` |
| P15 | each generated case is in the valid domain: `n` in `1..8`, values in `1..99`, `par[0] = -1`, `par[i]` in `0..i-1` |
| P16 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P17 | every length-5 assignment over `[3,12,22,34]` on the fixed tree, plus the structured cases, all arms against the oracle |

All 18,132 checks pass: `1000 cases:
checksum 51234223, 18132 checks over 3 arms:
0 failures`. The checksum folds in each
oracle answer as in the harness.


## Benchmarks

The bench runs the ★ arm on 40 cases of `n =
500` generated in the loop from the LCG
(seed `3575`, continuing across cases): each
value combines two draws as `1 + (hi * 32768
+ lo) % 10000`, then `par[i]` is one draw
modulo `i`, a random recursive tree. Values
are capped at four digits on purpose: near
`10^9` almost every value has a repeated
digit or a nine-digit mask, the DP maps stay
under a dozen entries, and the bench would
measure generation rather than merging; at
four digits the maps grow to several hundred
entries and the small-to-large merges do the
work. Generation is inside the timed region
for every implementation. The sink folds
every answer as `check = (check * 131 + got
% 1000000007) % 1000000007`. Every
implementation prints `40 cases: checksum
282520573`; that sink was verified on the
Kara bench source (via `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`clang
-O3`) and the Python mirror. The Go mirror
is untested, no Go toolchain.


BENCHTAB

Measured by hand under the build lock (load
about 2.7-3.3, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 55 ms, Rust 48 ms (37 ms overflow-
checks), C 27 ms, Python 701 ms. Sinks
identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
