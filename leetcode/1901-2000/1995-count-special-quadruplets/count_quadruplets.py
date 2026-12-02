# LeetCode #1995: Count Special Quadruplets -- the ★ arm in Python


def count_quadruplets(nums):
    n = len(nums)
    gaps = [0] * 101
    total = 0
    for b in range(n - 3, 0, -1):
        c = b + 1
        for d in range(c + 1, n):
            gap = nums[d] - nums[c]
            if gap > 0:
                gaps[gap] += 1
        for a in range(b):
            s = nums[a] + nums[b]
            if s <= 100:
                total += gaps[s]
    return total


# ---- test harness ----------------------------------------------------------

seed = 1995


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{count_quadruplets([1, 2, 3, 6])} {count_quadruplets([3, 3, 6, 4, 5])} {count_quadruplets([1, 1, 1, 3, 5])}")
    edges = [
        count_quadruplets([6, 1, 2, 3]),
        count_quadruplets([1, 1, 1, 3]),
        count_quadruplets([98, 1, 1, 100]),
        count_quadruplets([1, 1, 1, 1]),
        count_quadruplets([1, 2, 3, 1, 2, 3, 6]),
    ]
    print(" ".join(str(x) for x in edges))
    ones = [1] * 49 + [3]
    repeated = [[1, 1, 1, 3][i % 4] for i in range(50)]
    rnd = [1 + next_random() % 100 for _ in range(50)]
    print(f"the most: {count_quadruplets(ones)} {count_quadruplets(repeated)} {count_quadruplets(rnd)}")
    found = 0
    check = 0
    for _ in range(3000):
        n = 4 + next_random() % 9
        nums = [1 + next_random() % 12 for _ in range(n)]
        got = count_quadruplets(nums)
        found += got
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {found} quadruplets, checksum {check}")


main()
