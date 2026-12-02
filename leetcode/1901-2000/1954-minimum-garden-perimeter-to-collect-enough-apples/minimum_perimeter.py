# LeetCode #1954: Minimum Garden Perimeter to Collect Enough Apples -- the ★ arm in Python


def apples(n):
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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw():
    digits = 1 + next_random() % 15
    needed = 0
    for _ in range(digits):
        needed = needed * 10 + next_random() % 10
    if needed == 0:
        needed = 1
    if next_random() % 2 == 0:
        n = 1 + next_random() % 60000
        needed = apples(n) + next_random() % 2
    return needed


def main():
    global seed
    print(minimum_perimeter(1), minimum_perimeter(13), minimum_perimeter(1000000000))
    print(minimum_perimeter(12), minimum_perimeter(60), minimum_perimeter(61), minimum_perimeter(168))
    most = 0
    p = 1
    for _ in range(16):
        most = (most * 31 + minimum_perimeter(p)) % 1000000007
        p *= 10
    print(f"the most: {minimum_perimeter(10**15)}, powers of ten checksum {most}")
    seed = 1954
    check = 0
    for _ in range(3000):
        check = (check * 31 + minimum_perimeter(draw())) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
