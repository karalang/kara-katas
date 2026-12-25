# 3549. Multiply Two Polynomials

You are given two integer arrays
`poly1` and `poly2`, where the element
at index `i` in each array represents
the coefficient of `x^i` in a
polynomial. Let `A(x)` and `B(x)` be
the polynomials represented by `poly1`
and `poly2`, respectively. Return an
integer array `result` of length
`poly1.length + poly2.length - 1`
representing the coefficients of the
product polynomial `R(x) = A(x) * B(x)`,
where `result[i]` denotes the
coefficient of `x^i` in `R(x)`. Zero
coefficients are kept: the length is
always `n + m - 1`, trailing zeros
included.

```
poly1 = [3,2,5], poly2 = [1,4]
    -> [3,14,13,20]
poly1 = [1,0,-2], poly2 = [-1]
    -> [-1,0,2]
poly1 = [1,5,-3], poly2 = [-4,2,0]
    -> [-4,-18,22,-6,0]
```

In the first example
`(3 + 2x + 5x^2)(1 + 4x)` is
`3 + 14x + 13x^2 + 20x^3`. In the
second, multiplying by `-1` flips
every sign and keeps the zero. In the
third, `poly2`'s trailing zero makes
the product's last coefficient zero,
and it is still returned.

**Constraints:**
`1 <= poly1.length, poly2.length
<= 5 * 10^4`,
`-10^3 <= poly1[i], poly2[i] <= 10^3`,
and each polynomial contains at least
one non-zero coefficient. Each arm is
`fn multiply(poly1: ref Vec[i64],
poly2: ref Vec[i64]) -> Vec[i64]` (the
solution arm as `Solution.multiply`;
the brute arm as `multiply_brute`),
keeping LeetCode's own method name
(`multiply`) for the question. An
answer coefficient sums at most
`5 * 10^4` products of coefficients up
to `10^3`, so it reaches about
`5 * 10^10` and fits in `i64`. The
arms also handle an empty factor
(answer `[]`) and a zero factor
(zeros of length `n + m - 1`) as a
generality.

## Approaches

The product's coefficients are the
convolution of the two arrays:
`result[k]` is the sum of
`poly1[i] * poly2[j]` over `i + j = k`.
At the constraint maximum the direct
double loop is `2.5 * 10^9` pair
products, so the three arms compute
the same convolution three ways: by
FFT, by Karatsuba splitting, and by
the definition literally. The FFT arm
is the fastest mechanism but rounds
`f64` transform values back to
integers; at the full constraint
maximum (answer coefficients to about
`5 * 10^10`, transform size 131072)
one `f64` FFT does not recover every
coefficient exactly by rounding in
general, so the harness, differential
and bench keep coefficients small
enough that rounding is exact, while
the Karatsuba and brute arms are exact
integer arithmetic at the maximum.

| file | mechanism |
|---|---|
| `multiply.kara` ★ | iterative FFT convolution: both polynomials zero-padded to the next power of two at least `n + m - 1`, transformed in place (bit-reversal permutation, then butterfly stages of length 2, 4, ...), multiplied pointwise, inverse-transformed, each real part rounded to the nearest integer; complex values in parallel `f64` real/imaginary `Vec`s, O(N log N) time and space for N the padded size |
| `multiply_solution.kara` | the Solution template's arm: Karatsuba recursion -- split at half the longer length into low and high halves, three half-size products `z0 = a0 b0`, `z2 = a1 b1`, `z1 = (a0 + a1)(b0 + b1) - z0 - z2` assembled at shifts 0, `h` and `2h`, bottoming out in the direct double loop below a shorter side of 16; slices ride as (offset, length) pairs, exact integer arithmetic, O(n^log2(3)) coefficient multiplications |
| `multiply_brute.kara` | the statement literally: a plain double loop scatters every pair product `poly1[i] * poly2[j]` into `ans[i + j]`; no transform, no splitting identity, O(n * m) time and O(n + m) space, exact integer arithmetic |
| `differential.kara` | the three arms against an independent per-output-coefficient convolution oracle (each `result[k]` gathered from scratch over `i + j == k`), and fourteen more properties |

Idiomatic probing notes. Everything
probed worked as written, and no
feature gap was found: the star arm
needs only `f64.PI`, `cos`/`sin`/
`round` on `f64`, `Vec.filled` and
`mut ref Vec[f64]` parameters for the
in-place transforms, with complex
values riding in parallel real and
imaginary `Vec`s; the Solution arm
passes slices as (offset, length)
pairs into the original `Vec`s, so
splitting copies nothing. The C bench
mirror is the one place that bends:
`bench.sh` links it without `-lm`, so
it carries each stage twiddle by the
half-angle recurrence with a Newton
square root instead of calling
`cos`/`sin`.

All three arms print the same 3
lines: the three examples above plus
`[1]*[1] = [1]`, `[-2]*[-3] = [6]`,
`[1,1,1]^2 = [1,2,3,2,1]`,
`[0,1]*[0,1] = [0,0,1]`,
`[5,-5]*[5,5] = [25,0,-25]`,
`[1,2,0]*[3] = [3,6,0]` (trailing zero
kept) and
`[1,0,0,1]*[1,-1] = [1,-1,0,1,-1]`,
all answers flattened in order:
`3 14 13 20 -1 0 2 -4 -18 22 -6 0 1 6
1 2 3 2 1 0 0 1 25 0 -25 3 6 0 1 -1
0 1 -1`; a big case with lengths 512
and 384 and coefficients
`((37i + 11) % 19) - 9` and
`((53i + 7) % 19) - 9`, so every
answer coefficient is at most
`384 * 81 = 31104` in magnitude
(`big case: checksum 361270457`); and
1000 random cases from the LCG (seed
`3549`: lengths in `1..=40` drawn
first, poly1 then poly2, then
coefficients in `-5..=5`, poly1 then
poly2, an all-zero draw's first
coefficient set to 1, so every answer
coefficient is at most `40 * 25 =
1000` in magnitude) (`1000 random
cases: checksum 445764814`). Every
checksum folds each answer coefficient
in order as `check = (check * 131 +
got + 1000000) % 1000000007`; the
`1000000` offset exceeds every `|got|`
above, so each folded term is
positive. `multiply.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: each output coefficient is
computed from scratch as the sum over
`i + j == k`, gathered per `k`. No FFT
(the star arm), no Karatsuba splitting
(the Solution arm), no scatter into
the answer (the brute arm). 1000
random cases from the LCG (seed
`3549`, the same generation as the
harness), plus the three examples and
the empty/zero generality cases, each
checked on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the per-coefficient convolution oracle |
| P2 | the answer has length `n + m - 1`, and nonzero leading coefficients on both sides give a nonzero leading coefficient |
| P3 | commutativity: swapping the factors changes nothing |
| P4 | evaluation at `x = 1`: coefficient sums multiply |
| P5 | evaluation at `x = -1`: alternating sums multiply |
| P6 | evaluation at `x = 2` and `x = 3` modulo 1000003 multiplies |
| P7 | the constant and leading coefficients are the products of the factors' |
| P8 | identity and shift: multiplying by `[1]` changes nothing, by `[0,1]` shifts by one zero |
| P9 | scaling either factor scales the product |
| P10 | reversing both factors reverses the product |
| P11 | associativity against the fixed third factor `2 - x + x^2` |
| P12 | distributivity: adding 1 to `poly2`'s constant term adds `poly1` (zero-padded) to the product |
| P13 | each answer coefficient is at most `min(n, m) * 25` in magnitude |
| P14 | the three examples, on every arm |
| P15 | empty and zero generality: an empty factor gives `[]`, a zero factor gives zeros of length `n + m - 1`, on every arm |

All 20,015 checks pass: `1000 cases:
checksum 445764814, 20,015 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer
coefficient as in the harness.

## Benchmarks

The bench runs the ★ arm on 100
polynomial pairs generated in the loop
from the LCG (seed `3549`). Each pair
has two length-1024 polynomials with
coefficients in `-5..=5` (poly1 drawn
first, then poly2), so the transform
size is 2048 and every answer
coefficient is at most
`1024 * 25 = 25600` in magnitude, well
inside exact `f64` FFT rounding.
Generation is inside the timed region
for every implementation. Every
implementation prints
`100 cases: checksum 79806377`; that
sink was verified on the Kara bench
(`__mir-run`), the Rust mirror
(`rustc -O`), the C mirror
(`clang -O3`, no `-lm`; see the
half-angle twiddle note above) and
the Python mirror, and `bench.sh`
checks the compiled Kara sink against
the Rust, C and Go mirrors before
timing. The Go mirror is untested, no
Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 2.2-3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 23 ms, Rust 23 ms (27 ms overflow-checks), C 48 ms, Python 2998 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
