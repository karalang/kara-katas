#!/usr/bin/env python3
# LeetCode #3454 bench -- Python: the star arm (sweep line over
# y-events, segment tree over compressed x-coordinates for the
# union width, exact piecewise interpolation) on 500 random
# cases from the LCG: 800..1200 squares each, x and y in
# 0..999, side in 1..200. The checksum folds in each answer
# rounded to five decimals, scaled by 10^5.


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



def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3454
    check = 0
    for _ in range(500):
        seed, r = next_random(seed)
        n = 800 + r % 401
        squares = []
        for _v in range(n):
            seed, r = next_random(seed)
            x = r % 1000
            seed, r = next_random(seed)
            y = r % 1000
            seed, r = next_random(seed)
            l = 1 + r % 200
            squares.append([x, y, l])
        ans = separate_squares_ii(squares)
        check = (check * 131 + int(ans * 100000.0 + 0.5)) % 1000000007
    print(f"500 random cases: checksum {check}")


if __name__ == "__main__":
    main()
