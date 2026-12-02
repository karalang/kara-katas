"""LeetCode #2604: Minimum Time to Eat All Grains -- the ★ arm in Python,
benched: the same binary search and greedy sweep, and the same workload
as grains.kara."""


def every_grain_eaten(hens, grains, t):
    j = 0
    m = len(grains)
    for h in hens:
        if j == m:
            break
        reach = h + t
        if grains[j] < h:
            d = h - grains[j]
            if d > t:
                return False
            reach = max(h + t - 2 * d, h + (t - d) // 2)
        while j < m and grains[j] <= reach:
            j += 1
    return j == m


def minimum_time(hens, grains):
    hens = sorted(hens)
    grains = sorted(grains)
    lo = 0
    hi = abs(hens[0] - grains[0]) + grains[-1] - grains[0]
    while lo < hi:
        mid = (lo + hi) // 2
        if every_grain_eaten(hens, grains, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def main():
    seed = 2604

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def wide():
        hi = next_random()
        return hi * 32768 + next_random()

    hens = [wide() % 1000000001 for _ in range(20000)]
    grains = [wide() % 1000000001 for _ in range(20000)]
    check = 0
    for p in range(60):
        for _ in range(10):
            i = wide() % 20000
            hens[i] = wide() % 1000000001
            j = wide() % 20000
            grains[j] = wide() % 1000000001
        check = (check * 31 + minimum_time(hens, grains) + p) % 1000000007
    print(f"60 passes over 20000 hens and 20000 grains: checksum {check}")


if __name__ == "__main__":
    main()
