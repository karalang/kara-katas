#!/usr/bin/env python3
# LeetCode #3549 bench -- Python: the star
# arm (iterative FFT convolution) on 100
# polynomial pairs generated in the loop
# from the LCG (seed 3549). Each pair has
# two length-1024 polynomials with
# coefficients in -5..=5 (poly1 drawn
# first, then poly2), so the transform
# size is 2048 and every answer
# coefficient is at most 1024 * 25 =
# 25600 in magnitude, well inside exact
# float FFT rounding. Generation is
# inside the timed region. The checksum
# folds every answer coefficient in
# order as check = (check * 131 + got +
# 1000000) % 1000000007.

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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_poly(seed, n):
    poly = []
    for _ in range(n):
        seed, draw = next_random(seed)
        poly.append(draw % 11 - 5)
    return seed, poly


def main():
    seed = 3549
    check = 0
    for _case in range(100):
        seed, poly1 = random_poly(seed, 1024)
        seed, poly2 = random_poly(seed, 1024)
        for c in multiply(poly1, poly2):
            check = (check * 131 + c + 1000000) % 1000000007
    print(f"100 cases: checksum {check}")


if __name__ == "__main__":
    main()
