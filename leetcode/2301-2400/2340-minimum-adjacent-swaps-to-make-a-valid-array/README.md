# 2340. Minimum Adjacent Swaps to Make a Valid Array

You are given a **0-indexed** integer array `nums`. Swaps of
adjacent elements are allowed. An array is **valid** if it meets
the following conditions:

- The **largest** element (any of the largest elements if there
  are multiple) is at the **rightmost** position in the array.
- The **smallest** element (any of the smallest elements if
  there are multiple) is at the **leftmost** position in the
  array.

Return *the **minimum** swaps required to make `nums` a valid
array*.

```
nums = [3,4,5,5,3,1]  ->  6
nums = [9]            ->  0
nums = [1,2,3]        ->  0
```

The first needs the `1` bubbled from index 5 to the front (5
swaps, crossing a `5` on the way, which leaves a `5` one step
closer to the back) and then a `5` one more step right: 6 in
all. Only the ends matter -- the middle can end up in any order
-- so the whole problem is choosing which copy of the minimum
goes left and which copy of the maximum goes right. The first
minimum and the last maximum are the closest copies to their
ends, and when the minimum starts to the right of the maximum
the two journeys cross and share the crossing swap, saving one:

```
answer = first_min + (n - 1 - last_max) - (1 if first_min > last_max else 0)
```

Each arm is `fn minimum_swaps(nums: Vec[i64]) -> i64` (the
solution arm as `Solution.minimum_swaps`; the brute arm as
`minimum_swaps_brute`). The empty array, outside the stated
constraints, returns 0 in all three arms so they agree on it
too.

## Approaches

| file | mechanism |
|---|---|
| `minimum_swaps.kara` ★ | one pass: strict `<` keeps the first minimum, `>=` keeps the last maximum, then the index arithmetic above with the crossing correction. O(n) |
| `minimum_swaps_solution.kara` | the Solution template's arm: `iter().min()` / `.max()` for the values, `position()` for the first minimum and `rposition()` for the last maximum, same arithmetic |
| `minimum_swaps_brute.kara` | BFS over arrays, one adjacent swap per step, states keyed directly in a `Set[Vec[i64]]`, equal neighbours never swapped; the depth at which a valid array first appears is the answer, no formula assumed. Exponential, harness keeps n <= 8 |
| `differential.kara` | the three arms against a literal bubble oracle (bubble the first minimum left swap by swap, then the last maximum of the result right), seven more properties |

Probing notes: the iterator idiom is complete as written --
`min()` / `max()` / `position(|x| x == lo)` /
`rposition(|x| x == hi)` with the closure capturing the bound,
`Vec.swap(i, i + 1)`, and even `Set[Vec[i64]]` keying BFS
states by the array itself all work, and the set-of-arrays
brute runs the harness about five times faster under the MIR
interpreter than a comma-joined `Set[String]` encoding of the
same states did. The one friction is the standing one: there
is no turbofish, so
`shown.iter().map(...).collect::<Vec[String]>()` is rejected
(with a diagnostic that names the fix) in favour of a typed
binding. The BFS queue is walked with a head index rather than
`remove(0)`, which exists but shifts the whole queue.

The three arms print the same 3 lines: the examples above plus
`[3,2,1]`, `[2,1]`, `[1,3,2]`, `[2,3,1]`, all-equal, maximum
already last with the minimum inside, minimum last behind
maximums, duplicates at both ends, and the empty array
(`6 0 0 3 1 1 2 0 1 2 2 2 2 0`); every array of length 1..6
over `{1, 2, 3}` enumerated in base 3, so duplicate
tie-breaking decides most cases (`big sweep: 1092 combos, 2547
swaps in all, checksum 234804674`); and 2000 random cases from
the LCG (length 1..8, values 1..4) (`2000 random cases: 3971
swaps in all, checksum 784516659`). Every checksum folds in the
answer via `(check * 131 + got) % 1000000007`.
`minimum_swaps.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
literal bubble oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the literal bubble oracle |
| P2 | the cheapest pair of copies (every minimum occurrence priced against every maximum occurrence, crossing correction included) costs the same |
| P3 | reversing and negating the array changes nothing |
| P4 | shifting every value by a constant changes nothing |
| P5 | prepending the minimum and appending the maximum gives 0 |
| P6 | zero exactly when the first element is the minimum and the last is the maximum |
| P7 | bounds: never negative, and at most `2n - 3` unless all elements are equal |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 418278733, 16500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20000 random cases from the LCG
(length 1..100, values 1..100). Every implementation prints
`20000 random cases: checksum 204987355`.

BENCHTAB

Measured by hand under the build lock (load average about
1.1-2.4 from sibling kata work; mins in parentheses), medians
of 15 runs: Kāra 6.9 ms (min 6.3 ms), Rust 8.8 ms (min
8.4 ms; 8.7 ms with overflow checks on), C 5.3 ms (min
5.1 ms; its cases live in a fixed stack array where the others
allocate a vector per case), and Python 497 ms (min 417 ms,
median of 5). The Go mirror is written but untested -- no Go
toolchain on this machine.
