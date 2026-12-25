# 3509. Maximum Product of Subsequences With an Alternating Sum Equal to K

You are given an integer array `nums`, and two
integers `k` and `limit`. Return the **maximum**
product of a **non-empty** subsequence of `nums`
whose alternating sum is exactly `k` and whose
product does not exceed `limit`. The alternating
sum of a subsequence adds the elements at even
positions within the subsequence and subtracts
those at odd positions. If no such subsequence
exists, return `-1`.

```
nums = [1,2,3],   k = 2,  limit = 10 -> 6
nums = [0,2,3],   k = -5, limit = 12 -> -1
nums = [2,2,3,3], k = 0,  limit = 9  -> 9
```

**Constraints:** `1 <= n == nums.length <= 150`;
`0 <= nums[i] <= 12`; `-10^5 <= k <= 10^5`;
`1 <= limit <= 5000`. Each arm is
`fn max_product(nums: ref Vec[i64], k: i64,
limit: i64) -> i64` (the solution arm as
`Solution.max_product`; the brute arm as
`max_product_brute`), keeping LeetCode's own
method name (`maxProduct`) for the question. The
arms also handle the out-of-constraint empty
array (answer `-1`: the empty subsequence never
counts, so `k = 0` does not answer `1` for free),
`limit = 0` (only product-0 subsequences
qualify), and `|k|` far beyond any alternating
sum (answer `-1`). Note an alternating sum of a
subsequence of an `n`-element array lies within
`12 * ceil(n / 2) <= 900`, whatever `k` says.

## Approaches

The state that matters while scanning is
(product so far, length parity, alternating sum
so far): parity decides whether the next element
taken is added or subtracted. Three values make
the problem trap-prone. A product over `limit`
must not be discarded, because a later `0`
brings it back to `0` (`[6,0]`, `k = 6`,
`limit = 5` answers `0`, via the subsequence
`[6,0]` whose running product passes through
`6`); every arm therefore keeps a sentinel
bucket `limit + 1` for "over limit". A `0`
collapses every product to `0` without moving
the sum, and a `1` keeps the product while
moving the sum by one; both map states onto
states of the same product, so an in-place
update that re-reads its own output would take
the same element twice (`[5,0,3]`, `k = 2`,
`limit = 10` answers `-1`: taking the `0` twice
would fake a product-0 subsequence `[5,0,0,3]`
with sum `2`, while the real `[5,3]` has product
`15 > 10`). The arms differ in how they keep the
state set; the brute arm does not keep one at
all.

| file | mechanism |
|---|---|
| `max_product.kara` ★ | DP over products whose states are bitsets of alternating sums: `dp[p][par]` has bit `s + bound` set when some subsequence achieves sum `s` with product `p` and parity `par`; taking `x` maps `p` to `p * x` (or the sentinel) and shifts the bitset by `+x`/`-x`, flipping parity, and `[x]` starts fresh after the transitions; `x = 0` ORs every reachable bitset into product `0`, gathered before writing; source bitsets are snapshotted (for `x = 1`, `p = 0`, the sentinel) and products are visited descending over a reachable-product list (only a few hundred products of values in `2..=12` stay under 5000), touching only the words the prefix so far can reach; O(n · P · bound/64) word operations for P reachable products, O(limit · bound/64) space |
| `max_product_solution.kara` | the Solution template's arm: an explicit set of `(product, parity, sum)` states, extended element by element over a snapshot length (so no element is taken twice) with a visited table keeping each triple once; `0` and `1` are ordinary transitions, no bitsets; O(n · S) transitions for S reachable states, O(limit · bound) visited space |
| `max_product_brute.kara` | the statement literally: every non-empty subset is enumerated by mask in index order, accumulating its alternating sum and its product capped at `limit + 1` (capping is exact: a later `0` still brings it to `0`, a later `x >= 1` keeps it over); no DP, no pruning; O(2^n · n) time, O(1) space |
| `differential.kara` | the three arms against a backward memoized-recursion oracle (best final product from a suffix given parity, sum, capped product and whether anything is taken; skip/take both tried, states in a `Map`), fourteen more properties |

Idiomatic probing notes. The gaps: there is no
bitset type -- the natural `BitSet` spelling is
rejected with ``error[E0104]: undefined type
'BitSet'`` (and `error[E0100]: undefined name
'BitSet'` for `BitSet.new()`), so the star arm
rolls its own bitsets as flat `Vec[u64]` words
(ledger row B-2026-12-24-6);
likewise `HashSet[i64]` is rejected with
``error[E0104]: undefined type 'HashSet', did
you mean 'Set'?``, and on the `Map` the oracle
uses, `memo.contains(key)` is rejected with
``error[E0236]: no method 'contains' on type
'Map'`` -- the spelling is `contains_key`, with
`get` returning an `Option` to `unwrap()`. A
struct state cannot be copied out of a vector by
index: `let st = states[i]` is rejected with
``error[E_INDEX_MOVE_NON_COPY]: cannot move
`states[i]` out of an index: it evaluates to a
`ref State`, and `State` is not `Copy` ``, so
the solution arm copies the three fields into
locals before extending. Everything else probed
worked as written: `1u64 << (pos % 64)` and
`u64` shifts by an `i64` amount for the bitset
words, `Vec.filled(n, 0)` inferred as `Vec[u64]`
and `Vec.filled(n, false)` for the reach/visited
tables, `(0..products.len()).rev()` for the
descending product walk, `products.sort()` after
merging pending products, `Vec[Vec[i64]]` case
literals with parallel `ks`/`limits` arrays
(negative literals included), `limit.max(x)`,
`skip.max(take)`, mask bit tests
`(mask >> i) & 1`, and elementwise `clone()` +
`push` for the append/prepend properties.

All three arms print the same 3 lines: the three
examples above plus `[0]` k 0 limit 1, `[0]` k 1
limit 1, `[1]` k 1 limit 1, `[1,1]` k 0 limit 1,
`[1,1]` k 2 limit 5, `[6,0]` k 6 limit 5,
`[5,0,3]` k 2 limit 10, `[12]` k 12 limit 5,
`[12,0]` k 12 limit 5, `[2,3]` k -1 limit 6,
`[3,3,3]` k 3 limit 27, `[0,0]` k 0 limit 7,
`[10,10]` k 0 limit 99, `[4,1,4]` k 4 limit 16,
`[7]` k 100000 limit 5000 and `[7]` k -100000
limit 5000, in order (`6 -1 9 0 -1 1 1 -1 0 -1
-1 0 6 27 0 -1 4 -1 -1`); a big case, 20 values
in `0..=12`, then `k` in `-20..=20`, then `limit`
in `1..=5000`, from the LCG (seed 1234567),
which answers `big case: checksum 2161` (the
answer itself is 2160); and 1000 random cases
from the LCG (seed 3509: length in `1..=10`
drawn first, then values in `0..=6` so 0s and 1s
are common, then `k` in `-12..=12`, then `limit`
in `1..=60`) (`1000 random cases: checksum
412822965`). Small `n` in both lines keeps the
brute arm's subset enumeration feasible on the
identical generation. Because answers can be
`-1`, the checksums fold in each answer as
`check = (check * 131 + (got + 1)) % 1000000007`,
which also keeps `-1` distinct from `0`.
`max_product.py` mirrors the ★ arm (bitsets as
Python ints) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a backward memoized-recursion oracle:
`oracle_rec(i, par, sum, prod, taken)` is the
best final product obtainable from `nums[i..]`
given the parity the next taken element will
have, the alternating sum and capped product
accumulated so far, and whether anything has
been taken; both skipping and taking `nums[i]`
are tried and states are memoized in a `Map`. No
bitsets, no state set, no mask enumeration. 1000
random cases from the LCG (seed 3509, the same
generation as the harness: length in `1..=10`,
values in `0..=6`, `k` in `-12..=12`, `limit` in
`1..=60`).

| | property |
|---|---|
| P1 | the three arms equal the recursion oracle |
| P2 | bounds: `-1`, or a product within `limit` |
| P3 | a larger limit never hurts |
| P4 | `k = ±100000` answers `-1` |
| P5 | a single element answers itself at its own sum (within limit), `-1` at any other sum |
| P6 | no elements answer `-1` (the empty subsequence does not count) |
| P7 | appending an element never hurts; an appended `0` can only add a `0` answer where there was none |
| P8 | prepending a `1` answers at least the old answer and at least the answer for `1 - k`; at `k = 1` at least `1` |
| P9 | all zeros answer `0` at `k = 0`, `-1` elsewhere; all ones answer `1` at `k = 0`, never `2` from `[1,1]` |
| P10 | `limit = 0` admits only product-0 subsequences |
| P11 | the answer is its own tight limit |
| P12 | a single element equal to `k` within limit is a lower bound |
| P13 | prepending a `0` never hurts, and can only add a `0` answer where there was none |
| P14 | appending a `1` never hurts |
| P15 | the arms agree |

All 26,000 checks pass: `1000 cases: checksum
412822965, 26000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 60 random cases of
150 values in `0..=12` with `k` in `-100..=100`
and `limit = 5000` from the LCG (seed 3509; per
case the 150 values are drawn first, then `k`),
folding every answer `+ 1` into the checksum.
Every implementation prints `60 random cases:
checksum 689489959`; that sink was verified
identical across the Kara, Rust (including
overflow-checks), C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against
the mirrors before timing. Generation is inside
the timed region for every implementation; per
case it draws 150 values and then runs the
product-bitset DP over them (a few hundred
reachable products, up to 29 words per bitset),
so the DP dominates. The Go mirror is written
but untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.5--3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 333 ms, Rust 275 ms (344 ms overflow-checks), C 192 ms, Python 1.83 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
