#!/usr/bin/env python3
# LeetCode #1891 bench -- Python: the star arm (binary search the
# piece length, counting with an early stop at k) on 50 rounds of
# 20000 ribbons of length 1 to 100000 from the LCG, k = 30000.

def pieces(ribbons, length, cap):
    count = 0
    for r in ribbons:
        count += r // length
        if count >= cap:
            return count
    return count


def max_length(ribbons, k):
    lo, hi = 0, max(ribbons)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if pieces(ribbons, mid, k) >= k:
            lo = mid
        else:
            hi = mid - 1
    return lo


def main():
    seed = 1891
    check = 0
    for _ in range(50):
        ribbons = []
        for _ in range(20000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            ribbons.append(1 + (seed // 65536) % 100000)
        got = max_length(ribbons, 30000)
        check = (check * 131 + got + 1) % 1000000007
    print(f"50 rounds of 20000 ribbons: checksum {check}")


if __name__ == "__main__":
    main()
