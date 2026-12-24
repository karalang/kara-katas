#!/usr/bin/env python3
# LeetCode #1924: Erect the Fence II --
# Python mirror of the star arm: the minimum enclosing circle by
# the deterministic incremental (Welzl-style) nested loops, with
# the same formulas in the same order, so its output is
# byte-identical to erect_fence_ii.kara.
import math


def dist(px, py, cx, cy):
    dx = px - cx
    dy = py - cy
    return math.sqrt(dx * dx + dy * dy)


def pair_circle(ax, ay, bx, by):
    cx = (ax + bx) / 2.0
    cy = (ay + by) / 2.0
    r = dist(ax, ay, bx, by) / 2.0
    return [cx, cy, r]


def circum_circle(ax, ay, bx, by, px, py):
    d = 2.0 * (ax * (by - py) + bx * (py - ay) + px * (ay - by))
    if abs(d) < 0.000000000001:
        return [0.0, 0.0, -1.0]
    a2 = ax * ax + ay * ay
    b2 = bx * bx + by * by
    p2 = px * px + py * py
    cx = (a2 * (by - py) + b2 * (py - ay) + p2 * (ay - by)) / d
    cy = (a2 * (px - bx) + b2 * (ax - px) + p2 * (bx - ax)) / d
    r = dist(ax, ay, cx, cy)
    return [cx, cy, r]


def circle3(ax, ay, bx, by, px, py, trees, upto):
    circ = circum_circle(ax, ay, bx, by, px, py)
    ab2 = (ax - bx) * (ax - bx) + (ay - by) * (ay - by)
    ap2 = (ax - px) * (ax - px) + (ay - py) * (ay - py)
    bp2 = (bx - px) * (bx - px) + (by - py) * (by - py)
    obtuse = (bp2 > ab2 + ap2 + 0.000000000001
              or ap2 > ab2 + bp2 + 0.000000000001
              or ab2 > ap2 + bp2 + 0.000000000001)
    if circ[2] >= 0.0 and not obtuse:
        return circ
    best = [0.0, 0.0, -1.0]
    cand1 = pair_circle(ax, ay, bx, by)
    if dist(px, py, cand1[0], cand1[1]) <= cand1[2] + 0.000000001 and (best[2] < 0.0 or cand1[2] < best[2]):
        best = cand1
    cand2 = pair_circle(ax, ay, px, py)
    if dist(bx, by, cand2[0], cand2[1]) <= cand2[2] + 0.000000001 and (best[2] < 0.0 or cand2[2] < best[2]):
        best = cand2
    cand3 = pair_circle(bx, by, px, py)
    if dist(ax, ay, cand3[0], cand3[1]) <= cand3[2] + 0.000000001 and (best[2] < 0.0 or cand3[2] < best[2]):
        best = cand3
    if circ[2] < 0.0:
        return best
    for q in range(upto):
        if dist(trees[q][0], trees[q][1], best[0], best[1]) > best[2] + 0.000000001:
            return circ
    return best


def incremental(trees):
    if len(trees) == 0:
        return [0.0, 0.0, 0.0]
    cx = 0.0
    cy = 0.0
    r = 0.0
    for i in range(len(trees)):
        pi = trees[i]
        if dist(pi[0], pi[1], cx, cy) <= r + 0.000000001:
            continue
        cx = pi[0]
        cy = pi[1]
        r = 0.0
        for j in range(i):
            pj = trees[j]
            if dist(pj[0], pj[1], cx, cy) <= r + 0.000000001:
                continue
            pair = pair_circle(pi[0], pi[1], pj[0], pj[1])
            cx = pair[0]
            cy = pair[1]
            r = pair[2]
            for k in range(j):
                pk = trees[k]
                if dist(pk[0], pk[1], cx, cy) <= r + 0.000000001:
                    continue
                c = circle3(pi[0], pi[1], pj[0], pj[1], pk[0], pk[1], trees, j)
                cx = c[0]
                cy = c[1]
                r = c[2]
    return [cx, cy, r]


def erect_fence_ii(trees):
    return incremental(trees)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def show(v):
    return f"[{v[0]:.5f} {v[1]:.5f} {v[2]:.5f}]"


def scaled(v):
    return int(v * 1000.0 + 0.5)


def main():
    shown = [
        show(erect_fence_ii([(1.0, 1.0), (2.0, 2.0), (2.0, 0.0), (2.0, 4.0), (3.0, 3.0), (4.0, 2.0)])),
        show(erect_fence_ii([(1.0, 2.0), (2.0, 2.0), (4.0, 2.0)])),
        show(erect_fence_ii([(5.0, 5.0)])),
        show(erect_fence_ii([(0.0, 0.0), (2.0, 0.0)])),
        show(erect_fence_ii([(0.0, 0.0), (2.0, 0.0), (0.0, 2.0)])),
        show(erect_fence_ii([(0.0, 0.0), (0.0, 2.0), (2.0, 0.0), (2.0, 2.0)])),
        show(erect_fence_ii([(3.0, 3.0), (3.0, 3.0)])),
    ]
    print("; ".join(shown))
    seed = 1924
    big = []
    for _ in range(2000):
        seed, rx = next_random(seed)
        seed, ry = next_random(seed)
        big.append((float(rx % 1001), float(ry % 1001)))
    big_got = erect_fence_ii(big)
    big_check = 0
    for v in big_got:
        big_check = (big_check * 131 + scaled(v) + 100000) % 1000000007
    print(f"2000 points: {show(big_got)} checksum {big_check}")
    check = 0
    for _ in range(2000):
        seed, rn = next_random(seed)
        n = 1 + rn % 12
        trees = []
        for _ in range(n):
            seed, rx = next_random(seed)
            seed, ry = next_random(seed)
            trees.append((float(rx % 21), float(ry % 21)))
        for v in erect_fence_ii(trees):
            check = (check * 131 + scaled(v) + 100000) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
