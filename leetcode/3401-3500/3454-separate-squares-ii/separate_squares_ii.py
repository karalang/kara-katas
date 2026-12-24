#!/usr/bin/env python3
# LeetCode #3454: Separate Squares II --
# Python mirror of the star arm: a sweep line over y-events
# backed by a segment tree over the compressed x-coordinates.
# Between two consecutive event heights the active squares are
# fixed, so the tree root's union width is constant across the
# slab and its union area is width times height, overlaps
# counted once via coverage counts. A second walk over the
# recorded slabs interpolates inside the slab where the running
# area reaches half the total, landing on a slab's top edge
# when half is reached exactly there (the minimum line).


def seg_update(cnt, cov, xs, node, l, r, ql, qr, delta):
    if ql <= l and r <= qr:
        cnt[node] += delta
    else:
        mid = (l + r) // 2
        if ql < mid:
            seg_update(cnt, cov, xs, node * 2, l, mid, ql, qr, delta)
        if qr > mid:
            seg_update(cnt, cov, xs, node * 2 + 1, mid, r, ql, qr, delta)
    if cnt[node] > 0:
        cov[node] = xs[r] - xs[l]
    elif r - l == 1:
        cov[node] = 0
    else:
        cov[node] = cov[node * 2] + cov[node * 2 + 1]


def x_index(xs, x):
    lo = 0
    hi = len(xs) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if xs[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def separate_squares_ii(squares):
    xs = []
    for sq in squares:
        xs.append(sq[0])
        xs.append(sq[0] + sq[2])
    xs = sorted(set(xs))
    # events: (y, x1 index, x2 index, delta), sorted by height
    events = []
    for sq in squares:
        x1 = x_index(xs, sq[0])
        x2 = x_index(xs, sq[0] + sq[2])
        events.append((sq[1], x1, x2, 1))
        events.append((sq[1] + sq[2], x1, x2, -1))
    events.sort()
    m = len(xs) - 1
    cnt = [0] * (4 * m + 4)
    cov = [0] * (4 * m + 4)
    # slabs: (bottom, top, union width) with constant width
    slabs = []
    total = 0.0
    i = 0
    while i < len(events):
        y = events[i][0]
        while i < len(events) and events[i][0] == y:
            seg_update(cnt, cov, xs, 1, 0, m,
                       events[i][1], events[i][2], events[i][3])
            i += 1
        if i < len(events):
            width = cov[1]
            next_y = events[i][0]
            if width > 0 and next_y > y:
                slabs.append((y, next_y, width))
                total += width * (next_y - y)
    target = total / 2.0
    seen = 0.0
    for y0, y1, width in slabs:
        area = width * (y1 - y0)
        if seen + area >= target:
            return y0 + (target - seen) / width
        seen += area
    return 0.0


def scaled(ans):
    return int(ans * 100000.0 + 0.5)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        separate_squares_ii([[0, 0, 1], [2, 2, 1]]),
        separate_squares_ii([[0, 0, 2], [1, 1, 1]]),
        separate_squares_ii([[0, 0, 2]]),
        separate_squares_ii([[0, 0, 1], [0, 1, 1]]),
        separate_squares_ii([[0, 0, 1], [1, 0, 1]]),
        separate_squares_ii([[0, 0, 3], [1, 1, 1]]),
        separate_squares_ii([[0, 0, 2], [2, 0, 2], [1, 2, 2]]),
        separate_squares_ii([[0, 0, 1], [0, 5, 1]]),
        separate_squares_ii([[0, 0, 2], [1, 1, 2]]),
        separate_squares_ii([[0, 0, 2], [0, 2, 1]]),
        separate_squares_ii([[0, 0, 1], [0, 0, 1], [0, 2, 1]]),
        separate_squares_ii([[0, 0, 3], [3, 0, 1]]),
    ]
    print(" ".join(f"{x:.5f}" for x in shown))
    # the big line: 300 squares (i * 37) % 500, (i * 91) % 500,
    # 1 + (i * 13) % 50 for i in 0..300, plus a constraint-scale
    # pair of side 10^7 offset by half a side.
    big = [[(i * 37) % 500, (i * 91) % 500, 1 + (i * 13) % 50]
           for i in range(300)]
    big_ans = separate_squares_ii(big)
    wide_ans = separate_squares_ii(
        [[0, 0, 10000000], [5000000, 5000000, 10000000]])
    print(f"big case: 300 squares -> {big_ans:.5f}, "
          f"constraint case -> {wide_ans:.5f}")
    # 2000 random cases: 1..10 squares, x and y in 0..8, side
    # in 1..7, so overlaps are common.
    seed = 3454
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 10
        squares = []
        for _v in range(n):
            seed, r = next_random(seed)
            x = r % 9
            seed, r = next_random(seed)
            y = r % 9
            seed, r = next_random(seed)
            l = 1 + r % 7
            squares.append([x, y, l])
        check = fold_check(check, scaled(separate_squares_ii(squares)))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
