#!/usr/bin/env python3
# LeetCode #1891: Cutting Ribbons -- Python mirror of the star arm:
# binary search the piece length, counting pieces with an early stop
# at k.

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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536

def main():
    shown = [
        max_length([9, 7, 5], 3),
        max_length([7, 5, 9], 4),
        max_length([5, 7, 9], 22),
        max_length([1], 1),
        max_length([1], 2),
        max_length([10], 3),
        max_length([4, 4], 4),
    ]
    print(" ".join(str(k) for k in shown))
    seed = 1891
    big = []
    for _ in range(100000):
        seed, r = next_random(seed)
        big.append(1 + r % 100)
    print(f"100000 ribbons, k=100000: {max_length(big, 100000)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        ribbons = []
        for _ in range(n):
            seed, r = next_random(seed)
            ribbons.append(1 + r % 20)
        seed, r = next_random(seed)
        k = 1 + r % 30
        got = max_length(ribbons, k)
        total += got
        check = (check * 131 + got + 1) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
