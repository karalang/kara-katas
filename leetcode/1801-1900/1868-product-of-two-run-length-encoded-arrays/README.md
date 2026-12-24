# 1868. Product of Two Run-Length Encoded Arrays

Run-length encoding represents an array as `[val, freq]` pairs: the
value `val` repeated `freq` times, with adjacent values distinct.
Given `encoded1` and `encoded2`, the encodings of two arrays of the
same total length, return the encoding of their element-wise
product, merging adjacent equal products into one pair.

```
encoded1 = [[1,3],[2,3]],       encoded2 = [[6,3],[3,3]]   ->  [[6,6]]
encoded1 = [[1,3],[2,1],[3,2]], encoded2 = [[2,3],[3,3]]   ->  [[2,3],[6,1],[9,2]]
```

**Constraints:** `1 <= encoded1.length, encoded2.length <= 10^5`,
each pair has length 2, `1 <= val, freq <= 10^4`, adjacent values
distinct, and the two total lengths are equal. The harness stays
inside the pair-count constraint; its big line encodes two
100000-length arrays.

Each arm is `fn rle_product(encoded1: Vec[Vec[i64]], encoded2:
Vec[Vec[i64]]) -> Vec[Vec[i64]]` (the solution arm as
`Solution.rle_product`, taking `own Vec[Vec[i64]]`s; the brute arm
as `rle_product_brute`).

## Approaches

| file | mechanism |
|---|---|
| `rle_product.kara` ★ | two pointers walk both encodings, each step consuming the shorter remaining run and merging equal adjacent products. O(pairs) |
| `rle_product_solution.kara` | the Solution template's arm: each encoding expanded lazily by `flat_map` over its runs, the two streams zipped and folded into merged runs; the expansion is never materialised, but every position is visited. O(total length) |
| `rle_product_brute.kara` | expand both encodings into full arrays, multiply position by position, re-encode. O(total length) time and space |
| `differential.kara` | the three arms against the statement read literally, five more properties |

All three arms print the same 3 lines: LeetCode's two examples, a
single pair, a product that repeats non-adjacently
(`[[6,1],[4,1],[6,1]]`), a merge across a run boundary, and a split
run (`[[6,6]] [[2,3],[6,1],[9,2]] [[1,1]] [[6,1],[4,1],[6,1]]
[[3,2],[6,2]] [[5,1],[10,2]]`); two 100000-length arrays with
values 1 to 4, encoded then multiplied (`100000-length arrays:
87486 pairs, checksum 417419489`); and 2000 random cases of length
1 to 30 with values 1 to 4 (`2000 random cases: 27340 pairs in all,
checksum 544798174`). `rle_product.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: expand both encodings, multiply pointwise, encode.
1500 random cases of length 1 to 24 with values 1 to 4, each with a
scale factor drawn for P4. Every case is drawn before any arm
answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | adjacent values differ and the frequencies sum to the length |
| P3 | swapping the two encodings changes nothing |
| P4 | scaling one side's values scales the product's values |
| P5 | reversing both encodings reverses the product |
| P6 | the arms agree |

All 12,000 checks pass on every arm: `1500 cases: checksum
267933706, 12000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 20000 pairs of frequency
5 against 25000 pairs of frequency 4, values 1 to 100, so the run
boundaries interleave and the merged output has about 45000 pairs a
round. Every implementation prints `100 rounds of 20000x25000
pairs: checksum 389895437`, the checksum folding each round's pairs.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.7
at the start and 1.9 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 576 ms, Rust 205 ms (215 ms with overflow checks on),
C 110 ms, and Python 9.23 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
