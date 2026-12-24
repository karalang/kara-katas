#!/usr/bin/env python3
# LeetCode #3480 bench -- Python: the star arm (bucket
# normalised pairs by smaller end, sweep the left end
# right to left maintaining the smallest and second-
# smallest larger ends, base count plus the largest
# per-pair removal credit) on 50 random instances of
# n = 30000 with m = 60000 = 2n pairs from the LCG
# (each pair two distinct values in 1..n: a drawn
# first, then b in 1..n-1 shifted past a). The
# checksum folds in each answer.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3480
    check = 0
    for _case in range(50):
        pairs = []
        for _i in range(60000):
            seed, r = next_random(seed)
            a = 1 + r % 30000
            seed, r = next_random(seed)
            b = 1 + r % 29999
            if b >= a:
                b += 1
            pairs.append([a, b])
        check = (check * 131 + max_subarrays(30000, pairs)) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
