#!/usr/bin/env python3
# LeetCode #3549: Multiply Two
# Polynomials -- Python mirror of the
# star arm: iterative FFT convolution.
# Both polynomials are zero-padded to
# the next power of two at least
# n + m - 1, transformed in place
# (bit-reversal, then butterfly stages),
# multiplied pointwise and
# inverse-transformed; each real part
# is rounded to the nearest integer.
# Complex values ride in parallel
# float real/imaginary lists, as in
# the Kara arm. Output is
# byte-identical to multiply.kara.

import math


def fft(re, im, invert):
    n = len(re)
    j = 0
    for i in range(1, n):
        bit = n // 2
        while j & bit:
            j ^= bit
            bit //= 2
        j ^= bit
        if i < j:
            re[i], re[j] = re[j], re[i]
            im[i], im[j] = im[j], im[i]
    length = 2
    while length <= n:
        ang = 2.0 * math.pi / length
        if not invert:
            ang = -ang
        wlen_re = math.cos(ang)
        wlen_im = math.sin(ang)
        for i in range(0, n, length):
            w_re, w_im = 1.0, 0.0
            for k in range(length // 2):
                u_re, u_im = re[i + k], im[i + k]
                v_re = (re[i + k + length // 2] * w_re
                        - im[i + k + length // 2] * w_im)
                v_im = (re[i + k + length // 2] * w_im
                        + im[i + k + length // 2] * w_re)
                re[i + k] = u_re + v_re
                im[i + k] = u_im + v_im
                re[i + k + length // 2] = u_re - v_re
                im[i + k + length // 2] = u_im - v_im
                w_re, w_im = (w_re * wlen_re - w_im * wlen_im,
                              w_re * wlen_im + w_im * wlen_re)
        length *= 2
    if invert:
        for i in range(n):
            re[i] /= n
            im[i] /= n


def multiply(poly1, poly2):
    if not poly1 or not poly2:
        return []
    need = len(poly1) + len(poly2) - 1
    size = 1
    while size < need:
        size *= 2
    fa_re = [0.0] * size
    fa_im = [0.0] * size
    for i, c in enumerate(poly1):
        fa_re[i] = float(c)
    fb_re = [0.0] * size
    fb_im = [0.0] * size
    for i, c in enumerate(poly2):
        fb_re[i] = float(c)
    fft(fa_re, fa_im, False)
    fft(fb_re, fb_im, False)
    for i in range(size):
        prod_re = fa_re[i] * fb_re[i] - fa_im[i] * fb_im[i]
        fa_im[i] = fa_re[i] * fb_im[i] + fa_im[i] * fb_re[i]
        fa_re[i] = prod_re
    fft(fa_re, fa_im, True)
    return [round(fa_re[i]) for i in range(need)]


def fold_check(check, got):
    return (check * 131 + got + 1000000) % 1000000007


def fold_poly(check, ans):
    for c in ans:
        check = fold_check(check, c)
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_poly(seed, n):
    poly = []
    any_nonzero = False
    for _ in range(n):
        seed, draw = next_random(seed)
        c = draw % 11 - 5
        if c != 0:
            any_nonzero = True
        poly.append(c)
    if not any_nonzero:
        poly[0] = 1
    return seed, poly


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 40
    seed, draw = next_random(seed)
    m = 1 + draw % 40
    seed, poly1 = random_poly(seed, n)
    seed, poly2 = random_poly(seed, m)
    return seed, (poly1, poly2)


def main():
    cases = [
        ([3, 2, 5], [1, 4]),
        ([1, 0, -2], [-1]),
        ([1, 5, -3], [-4, 2, 0]),
        ([1], [1]),
        ([-2], [-3]),
        ([1, 1, 1], [1, 1, 1]),
        ([0, 1], [0, 1]),
        ([5, -5], [5, 5]),
        ([1, 2, 0], [3]),
        ([1, 0, 0, 1], [1, -1]),
    ]
    shown = []
    for poly1, poly2 in cases:
        shown.extend(multiply(poly1, poly2))
    print(" ".join(str(x) for x in shown))
    big1 = [(i * 37 + 11) % 19 - 9 for i in range(512)]
    big2 = [(i * 53 + 7) % 19 - 9 for i in range(384)]
    print(f"big case: checksum {fold_poly(0, multiply(big1, big2))}")
    seed = 3549
    check = 0
    for _case in range(1000):
        seed, (poly1, poly2) = random_case(seed)
        check = fold_poly(check, multiply(poly1, poly2))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
