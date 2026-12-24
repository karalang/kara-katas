"""LeetCode #2613: Beautiful Pairs -- the Python mirror
of the star arm: divide and conquer closest pair in
rotated coordinates u = x + y, v = x - y, where Manhattan
distance is max(|du|, |dv|). Points are sorted by u and
split in half; a cross pair that could match or beat the
best distance has both points within that distance of the
dividing line in u and of each other in v, so the strip
around the line needs each point checked only against
the few following it in v; the recursion leaves each
segment sorted by v, merged through an auxiliary list,
so the strip is in v order without re-sorting. Pruning is <=
against the current best, never <, and the answer key is
the whole (distance, i, j), so a tying pair with smaller
indices still wins. Duplicated points are settled by a
scan of the sorted order first. O(n log n)."""


def _consider(best, p, q):
    d = abs(p[0] - q[0]) + abs(p[1] - q[1])
    a, b = (p[2], q[2]) if p[2] < q[2] else (q[2], p[2])
    if (d, a, b) < best:
        return (d, a, b)
    return best


def _duplicate_pair(points):
    found = None
    start = 0
    while start < len(points):
        end = start + 1
        while (end < len(points)
               and points[end][0] == points[start][0]
               and points[end][1] == points[start][1]):
            end += 1
        if end - start >= 2:
            cand = (0, points[start][2],
                    points[start + 1][2])
            if found is None or cand < found:
                found = cand
        start = end
    return found



def _v_key(p):
    return (p[0] - p[1], p[0] + p[1], p[2])


def _closest(points, aux, lo, hi, best):
    # points[lo:hi] enters sorted by u, leaves sorted
    # by v.
    if hi - lo <= 3:
        for a in range(lo, hi):
            for b in range(a + 1, hi):
                best = _consider(best, points[a], points[b])
        points[lo:hi] = sorted(points[lo:hi], key=_v_key)
        return best
    mid = (lo + hi) // 2
    line = points[mid][0] + points[mid][1]
    best = _closest(points, aux, lo, mid, best)
    best = _closest(points, aux, mid, hi, best)
    i, j, k = lo, mid, lo
    while i < mid and j < hi:
        if _v_key(points[j]) < _v_key(points[i]):
            aux[k] = points[j]
            j += 1
        else:
            aux[k] = points[i]
            i += 1
        k += 1
    while i < mid:
        aux[k] = points[i]
        i += 1
        k += 1
    while j < hi:
        aux[k] = points[j]
        j += 1
        k += 1
    points[lo:hi] = aux[lo:hi]
    strip = [p for p in points[lo:hi]
             if abs(p[0] + p[1] - line) <= best[0]]
    for a in range(len(strip)):
        b = a + 1
        while (b < len(strip)
               and (strip[b][0] - strip[b][1])
               - (strip[a][0] - strip[a][1]) <= best[0]):
            best = _consider(best, strip[a], strip[b])
            b += 1
    return best


def beautiful_pair(nums1, nums2):
    points = [(nums1[i], nums2[i], i)
              for i in range(len(nums1))]
    points.sort(key=lambda p: (p[0] + p[1], p[0] - p[1],
                               p[2]))
    dup = _duplicate_pair(points)
    if dup is not None:
        return [dup[1], dup[2]]
    aux = [None] * len(points)
    best = _closest(points, aux, 0, len(points),
                    (1 << 62, 0, 0))
    return [best[1], best[2]]


def _next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def _fold(check, value):
    return (check * 131 + value + 1) % 1000000007


def main():
    fixed = [
        ([1, 2, 3, 2, 4], [2, 3, 1, 2, 3]),
        ([1, 2, 4, 3, 2, 5], [1, 4, 2, 3, 5, 1]),
        ([0, 5, 0, 5, 0], [0, 5, 0, 5, 0]),
        ([5, 0, 5, 0], [5, 0, 5, 0]),
        ([0, 0, 2, 2], [0, 2, 0, 2]),
        ([3, 0, 0, 3], [3, 0, 1, 4]),
        ([2, 2, 4, 0], [2, 4, 2, 0]),
        ([2, 0], [0, 2]),
        ([0, 1, 2, 3], [0, 0, 0, 0]),
        ([1, 1, 1], [2, 2, 2]),
        ([0, 4, 4, 4], [0, 0, 4, 3]),
    ]
    parts = []
    for nums1, nums2 in fixed:
        ans = beautiful_pair(nums1, nums2)
        parts.append(f"[{ans[0]},{ans[1]}]")
    print(" ".join(parts))
    check = 0
    total = 0
    for code in range(59049):
        nums1 = []
        nums2 = []
        rest = code
        for _ in range(5):
            d = rest % 9
            nums1.append(d % 3)
            nums2.append(d // 3)
            rest //= 9
        ans = beautiful_pair(nums1, nums2)
        check = _fold(check, ans[0])
        check = _fold(check, ans[1])
        total += ans[0] + ans[1]
    print(f"big sweep: 59049 cases, {total} in all, "
          f"checksum {check}")
    seed = [2613]
    check = 0
    total = 0
    for _ in range(2000):
        n = 2 + _next_random(seed) % 39
        nums1 = []
        nums2 = []
        for _ in range(n):
            nums1.append(_next_random(seed) % (n + 1))
            nums2.append(_next_random(seed) % (n + 1))
        ans = beautiful_pair(nums1, nums2)
        d = (abs(nums1[ans[0]] - nums1[ans[1]])
             + abs(nums2[ans[0]] - nums2[ans[1]]))
        check = _fold(check, n)
        check = _fold(check, ans[0])
        check = _fold(check, ans[1])
        check = _fold(check, d)
        total += ans[0] + ans[1] + d
    print(f"2000 random cases: {total} in all, "
          f"checksum {check}")
    check = 0
    total = 0
    for _ in range(100):
        n = 160
        nums1 = []
        nums2 = []
        for _ in range(n):
            nums1.append(_next_random(seed) % (n + 1))
            nums2.append(_next_random(seed) % (n + 1))
        ans = beautiful_pair(nums1, nums2)
        d = (abs(nums1[ans[0]] - nums1[ans[1]])
             + abs(nums2[ans[0]] - nums2[ans[1]]))
        check = _fold(check, ans[0])
        check = _fold(check, ans[1])
        check = _fold(check, d)
        total += ans[0] + ans[1] + d
    print(f"100 larger cases: {total} in all, "
          f"checksum {check}")


if __name__ == "__main__":
    main()
