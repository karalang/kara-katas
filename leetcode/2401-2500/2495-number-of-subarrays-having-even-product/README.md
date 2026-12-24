# 2495. Number of Subarrays Having Even Product

Given a **0-indexed** integer array `nums`, return the
number of subarrays of `nums` having an even product.
Constraints: `1 <= nums.length <= 10^5`,
`1 <= nums[i] <= 10^5`.

```
nums = [9,6,7,13]  ->  6
nums = [7,3,5]     ->  0
```

In the first, the even-product subarrays are exactly the
ones reaching the `6`: two choices of start at or before it
times three choices of end at or after it. In the second
every value is odd, so every product is odd. That is the
whole problem: a product is even exactly when at least one
factor is even, so the count is the number of subarrays
containing an even value, and no product ever has to be
formed -- which matters, since the products themselves
overflow any fixed width almost immediately, while the
answer, at most every subarray of `100000` elements, is
about `5 * 10^9` and fits `i64` (but not `i32`). The empty
array, outside the stated constraints, answers `0` in all
arms so the harnesses can exercise it.

The two linear arms count the same subarrays from opposite
sides. The star arm subtracts: the odd-product subarrays
are precisely the subarrays of the maximal runs of odd
values, a run of length `L` holding `L * (L + 1) / 2` of
them, so the answer is the total subarray count minus the
runs' contributions, each flushed when an even value ends
the run and once more at the end of the array. The solution
arm adds: scanning with the index of the most recent even
value, the subarrays ending at the current position with an
even product are those starting at or before that index.

Each arm is `fn even_product(nums: Vec[i64]) -> i64` (the
solution arm as `Solution.even_product`; the brute arm as
`even_product_brute`).

## Approaches

| file | mechanism |
|---|---|
| `even_product.kara` ★ | total minus all-odd runs: one pass measures each maximal run of odd values and subtracts its `L * (L + 1) / 2` subarrays from `n * (n + 1) / 2`. O(n) |
| `even_product_solution.kara` | the Solution template's arm: scan state, the index of the most recent even value; at each position add `last + 1`, the starts whose subarray ending here reaches an even value. O(n) |
| `even_product_brute.kara` | the definition literally: every subarray by its left end, extended rightwards carrying the running product's parity, counting each extension whose parity is 0. O(n^2), harness keeps n <= 9 |
| `differential.kara` | the three arms against a literal-product oracle (every subarray's product multiplied out in full), seven more properties |

Probing notes: the only gap is parity sugar -- Kara has no
`is_even` or `is_odd` on `i64`, so every arm writes the
test out as `x % 2 == 0` / `x % 2 != 0`. Repro:
`if x.is_even() { ans += 1; }` over `nums.iter()` fails
`karac check` with `error[E0236]: no method 'is_even' on
type 'i64'` (and likewise `is_odd`). Everything else
idiomatic works as written: `nums.iter().enumerate()`
binding `(i, x)` in the solution arm, `nums.iter()` in the
star arm, a `Vec[i64]` literal passed straight where one is
expected, `Vec.new()` for the empty case, `nums.clone()`
then `push` for the append property, and the harness's
`map`/`collect`/`join` shown line. Probes beyond the arms
also check and run: `nums.iter().filter(|x| x % 2 == 0)
.count()`, `nums.iter().any(|x| x % 2 == 0)`, and a `fold`
carrying a `(run, odd_subarrays)` tuple pair. No silent
workaround was needed anywhere; the only gap is the missing
parity methods.

The three arms print the same 3 lines: the examples above
plus an even and an odd singleton, all-even and all-odd
arrays, the even value at each end in turn and in the
middle of odd runs, the empty array, the constraint
extremes `100000` and `99999` alone and together, and three
longer cases (`6 0 1 0 6 0 4 3 3 12 0 1 0 5 2 15 25 6`);
every array of length 0..6 over `{1, 2, 3, 4}` (`big sweep:
5461 combos, 78758 subarrays in all, checksum 287865782`);
and 2000 random cases from the LCG (1..9 elements, values
1..12, half of them even) (`2000 random cases: 27447
subarrays in all, checksum 853460467`). Every checksum folds
in the answer via `(check * 131 + got) % 1000000007`.
`even_product.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
literal-product oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the literal-product oracle |
| P2 | the answer is 0 exactly when no element is even, the full subarray count exactly when none is odd, and always between |
| P3 | reversing the array changes nothing |
| P4 | adding 2 to every element changes nothing (only parity is read) |
| P5 | appending an even value adds `n + 1` |
| P6 | prepending an even value adds `n + 1` |
| P7 | doubling every element gives the full subarray count |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 21529285,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 random cases from the LCG
(1..32768 elements each -- the LCG's output range -- values
1..32768, about 1.7 million elements in all, half of them
even). Every implementation prints `100 random cases:
checksum 591173178`.

BENCHTAB

Measured by hand under the build lock (load average about
2.9 from sibling kata work; mins in parentheses), medians
of 5 runs after warmup: Kara 18.3 ms (min 18.0 ms), Rust
19.2 ms (min 18.5 ms; 22.0 ms with overflow checks on), C
22.6 ms (min 18.8 ms; two of its five runs caught sibling
load at about 37-39 ms, and its array is a fixed buffer
where the others allocate a vector per case), and Python
748 ms (min 735 ms). Generation is inside the timed region
for every implementation, so these numbers are as much
about building a 1.7-million-element workload from the LCG
as about the odd-run scan itself. The Go mirror is written
but untested -- no Go toolchain on this machine.
