#!/usr/bin/env python3
# LeetCode #3480: Maximize Subarrays After Removing
# One Conflicting Pair -- Python mirror of the star
# arm: bucket normalised pairs by their smaller end,
# sweep the left end right to left maintaining the
# smallest and second-smallest larger ends, sum the
# all-pairs base count, and credit each left end's
# removal gain to the pair supplying the smallest.


def max_subarrays(n, conflicting_pairs):
    m = len(conflicting_pairs)
    buckets = [[] for _ in range(n + 2)]
    for pid, (x, y) in enumerate(conflicting_pairs):
        buckets[min(x, y)].append((max(x, y), pid))
    credit = [0] * m
    b1 = b2 = n + 1
    id1 = -1
    base = 0
    for l in range(n, 0, -1):
        for b, pid in buckets[l]:
            if b < b1:
                b2 = b1
                b1 = b
                id1 = pid
            elif b < b2:
                b2 = b
        base += min(b1, n + 1) - l
        if id1 >= 0:
            credit[id1] += min(b2, n + 1) - min(b1, n + 1)
    return base + (max(credit) if credit else 0)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        max_subarrays(4, [[2, 3], [1, 4]]),
        max_subarrays(5, [[1, 2], [2, 5], [3, 5]]),
        max_subarrays(2, [[1, 2]]),
        max_subarrays(2, [[2, 1]]),
        max_subarrays(3, [[1, 2]]),
        max_subarrays(3, [[1, 3]]),
        max_subarrays(3, [[2, 3]]),
        max_subarrays(4, [[1, 2], [3, 4]]),
        max_subarrays(4, [[1, 4], [2, 3]]),
        max_subarrays(4, [[1, 2], [1, 2]]),
        max_subarrays(4, [[1, 3], [2, 3]]),
        max_subarrays(5, [[1, 5]]),
        max_subarrays(5, [[1, 2], [2, 3], [3, 4], [4, 5]]),
        max_subarrays(6, [[1, 6], [2, 5], [3, 4]]),
        max_subarrays(6, [[3, 4], [3, 4], [1, 6]]),
        max_subarrays(10, [[1, 10], [2, 9], [3, 8], [4, 7], [5, 6]]),
        max_subarrays(7, [[7, 1], [7, 2], [7, 3]]),
        max_subarrays(7, [[1, 7], [2, 7], [3, 7]]),
        max_subarrays(8, [[4, 5]]),
        max_subarrays(8, [[1, 2], [1, 3], [1, 4], [1, 5]]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 600 with 300 formula pairs
    # a = 1 + (i * 197) % 600, b = 1 + (i * 389 + 17)
    # % 600 (nudged off a when they collide), sized so
    # the brute arm's removal-by-removal scan still
    # finishes; the star and solution arms are linear
    # at the n = 100000 constraint maximum.
    pairs = []
    for i in range(300):
        a = 1 + (i * 197) % 600
        b = 1 + (i * 389 + 17) % 600
        if b == a:
            b = b % 600 + 1
        pairs.append([a, b])
    print(f"big case: {max_subarrays(600, pairs)}")
    # 2000 random cases from the LCG, within the
    # constraints: n in 2..20, m in 1..2n pairs, each
    # pair two distinct values in 1..n (a drawn first,
    # then b in 1..n-1 shifted past a), drawn in that
    # order.
    seed = 3480
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 19
        seed, r = next_random(seed)
        m = 1 + r % (2 * n)
        pairs = []
        for _i in range(m):
            seed, r = next_random(seed)
            a = 1 + r % n
            seed, r = next_random(seed)
            b = 1 + r % (n - 1)
            if b >= a:
                b += 1
            pairs.append([a, b])
        check = fold_check(check, max_subarrays(n, pairs))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
