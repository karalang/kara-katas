# 2533. Number of Good Binary Strings

Given four integers `minLength`, `maxLength`, `oneGroup`
and `zeroGroup`, a binary string is good if its length is
in the range `[minLength, maxLength]`, the size of each
block of consecutive `1`s is a multiple of `oneGroup`, and
the size of each block of consecutive `0`s is a multiple
of `zeroGroup`. Return the number of good binary strings,
modulo `10^9 + 7`. Note that 0 is considered a multiple of
all numbers, so a string using only one of the two bits
is not ruled out by the other bit's group.
Constraints: `1 <= minLength <= maxLength <= 10^5`,
`1 <= oneGroup, zeroGroup <= maxLength`.

```
minLength = 2, maxLength = 3, oneGroup = 1, zeroGroup = 2  ->  5
minLength = 2, maxLength = 3, oneGroup = 2, zeroGroup = 2  ->  2
```

In the first, the good strings are `00` and `11` at
length 2 and `001`, `100` and `111` at length 3. In the
second, both groups are 2, so only even lengths can
occur: `00` and `11`, and nothing at length 3. The key
observation for the two counting arms is that a block
whose size is a multiple of its group is that many chunks
of `oneGroup` ones (or `zeroGroup` zeros) run together,
and chunk boundaries inside a block are invisible in the
string, so counting chunk sequences counts strings
exactly: the good strings of length `i` are those of
length `i - oneGroup` with a chunk of ones appended plus
those of length `i - zeroGroup` with a chunk of zeros
appended, with the empty string counting once at length
0. Every sum is reduced mod `10^9 + 7` and is below twice
the modulus before reduction, so no product ever forms.
Inputs outside the stated constraints (a length below 1,
`maxLength < minLength`, a group below 1) answer `0` in
all arms so the harnesses can exercise them.

Each arm is `fn good_binary_strings(min_length: i64,
max_length: i64, one_group: i64, zero_group: i64) -> i64`
(the solution arm as `Solution.good_binary_strings`; the
brute arm as `good_binary_strings_brute`).

## Approaches

| file | mechanism |
|---|---|
| `good_binary_strings.kara` ★ | rolling ring, counts pulled from shorter lengths: `ways[i] = ways[i - one_group] + ways[i - zero_group]` from `ways[0] = 1`, held in a ring of `max(one_group, zero_group) + 1` slots (the extra slot keeps the slot being written distinct from both slots being read), counts in the requested range added into the answer as produced. O(max_length) time, O(max(one_group, zero_group)) space |
| `good_binary_strings_solution.kara` | the Solution template's arm: counts pushed forward through a full table -- `dp[0] = 1`, each `dp[i]` added to `dp[i + one_group]` and `dp[i + zero_group]`, the answer the iterator sum of the table's tail from `min_length` on (`dp.iter().skip(min_length).sum() % 1000000007`; the unreduced sum is at most `10^5` terms below the modulus, inside `i64`). O(max_length) time and space |
| `good_binary_strings_brute.kara` | the definition literally: every binary string of every length in the range enumerated by its mask, its blocks measured run by run, counted exactly when every run of ones is a multiple of `one_group` and every run of zeros a multiple of `zero_group`. No chunk argument, no table. O(max_length * 2^max_length), harness keeps max_length <= 12 |
| `differential.kara` | the three arms against a character-by-character oracle (strings built one bit at a time, tracking the last bit and its run length, a run counting only when closed at a multiple of its group), seven more properties |

Probing notes: everything idiomatic worked as first
written, no feature gap found and no workaround needed:
`Vec.filled(w, 0)` for the zeroed ring and table,
inclusive ranges `0..=max_length` and
`min_length..=max_length`, `one_group.max(zero_group)`,
bit operations `1 << len`, `(mask >> i) & 1` for the
brute enumeration, `dp.iter().skip(min_length).sum()`
for the solution arm's tail sum, a four-tuple return
`(i64, i64, i64, i64)` for the harness's random case, and
the harness's `map`/`collect`/`join` shown line. One
thing the language does not offer, not needed here since
every sum stays below twice the modulus, is modular
arithmetic sugar: `println((2).pow_mod(10, 1000000007));`
fails `karac check` with `error[E0236]: no method
'pow_mod' on type 'i64'` (repro checked, same gap noted
in kata 2524; ledger row B-2026-12-24-11).

The three arms print the same 3 lines: the examples above
plus singletons with both groups 1, lengths 1..2 and
length 3 with both groups 1 (every string good), the
`2,4,2,1` walkthrough shape, both groups 2 at lengths
1..3 and at length 4, groups 2 and 3 at lengths 5 and 6,
lengths 1..10 with groups 1 and 2, both groups 3 at
lengths 10 (nothing) and 9, a singleton only the zero
group allows, a singleton neither group allows, the four
out-of-constraint inputs, and groups 3 and 5 at lengths
7..12 (`5 2 2 6 8 10 2 4 2 2 231 0 8 1 0 0 0 0 0 8`);
every `min_length` 1..6, `max_length` from there to 10
and both group sizes 1..4 (`big sweep: 720 combos, 37216
good in all, checksum 895584776`); and 2000 random cases
from the LCG (`min_length` 1..6, `max_length` up to 4
past it, group sizes mostly 1..4 with 7 and 6 mixed in
occasionally so some lengths have no good strings at
all) (`2000 random cases: 32105 good in all, checksum
202812459`). Every checksum folds in the answer via
`(check * 131 + got) % 1000000007`.
`good_binary_strings.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
the character-by-character oracle. 1500 random cases from
the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the character-by-character oracle |
| P2 | the answer always lands in `0..10^9 + 7` |
| P3 | swapping the two group sizes changes nothing |
| P4 | widening the range by one length never lowers the count (at these sizes nothing wraps the modulus) |
| P5 | the range splits at its top length: `f(min, max) = f(min, max - 1) + f(max, max)` |
| P6 | with both groups 1 every string is good: the count is the sum of `2^len` over the range |
| P7 | with both groups equal to `g`, only lengths that are multiples of `g` occur, `2^(len/g)` strings each |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 716844111,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 30 random cases from the LCG
(`max_length` 50000..82767 as drawn 50122..80148,
1,994,077 lengths in all, `min_length` half of
`max_length` plus up to 1023, both group sizes 1..64, so
the ring holds at most 65 slots and the loop is the
modulo reduction). Every implementation prints `30
random cases: checksum 70557690`; that sink was verified
identical across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation, though here it is four LCG draws per case
against tens of thousands of ring steps. BENCHTAB

Measured by hand under the build lock (load average about 1.6; mins in parentheses), medians of 5 runs after warmup, Python 3: Kara 22.4 ms (21.7), Rust 25.6 ms (23.2), C 29.3 ms (27.8), Python 597 ms -- the ring loop is a modulo per length, and Kara's compiled loop edges out both peers on this run, though individual runs were bimodal under load (up to about 55-74 ms) so the gaps are within the noise. The Go mirror is written but untested -- no Go toolchain on this machine.
