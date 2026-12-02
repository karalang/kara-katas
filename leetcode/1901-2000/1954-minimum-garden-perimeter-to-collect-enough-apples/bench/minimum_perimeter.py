# LeetCode #1954 bench: 10^6 calls of the ★ arm, each on the
# `neededApples` up to 10^15 the checksum so far picks.


def apples(n):
    # the apples on the square of half-side n
    return 2 * n * (n + 1) * (2 * n + 1)


def minimum_perimeter(needed):
    # the least half-side whose square holds enough, by binary search
    lo, hi = 1, 100000
    while lo < hi:
        mid = (lo + hi) // 2
        if apples(mid) >= needed:
            hi = mid
        else:
            lo = mid + 1
    return 8 * lo


def main():
    check = 0
    for _ in range(1000000):
        needed = 1 + check * 1000003 % 1000000000000000
        check = (check * 31 + minimum_perimeter(needed)) % 1000000007
    print(f"1000000 calls: checksum {check}")


main()
