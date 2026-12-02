# LeetCode #1848: Minimum Distance to the Target Element -- the ★ arm in
# Python


def get_min_distance(nums, target, start):
    n = len(nums)
    d = 0
    while True:
        if start - d >= 0 and nums[start - d] == target:
            return d
        if start + d < n and nums[start + d] == target:
            return d
        d += 1


seed = 1848


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    f = get_min_distance
    print(f"{f([1, 2, 3, 4, 5], 5, 3)} {f([1], 1, 0)} {f([1] * 10, 1, 0)}")
    print(f"{f([4, 7, 4], 7, 1)} {f([9, 1, 1, 1, 1, 1], 9, 5)} {f([1, 1, 1, 1, 1, 9], 9, 0)} {f([3, 1, 1, 1, 1, 1, 3], 3, 2)} {f([3, 1, 1, 1, 1, 1, 3], 3, 4)} {f([2, 5, 5, 5], 2, 3)}")
    far = [10000] * 1000
    far[0] = 1
    wide = [1 + next_random() % 10000 for _ in range(1000)]
    total = 0
    for s in range(1000):
        total += f(wide, wide[(s * 7) % 1000], s)
    print(f"the most: {f(far, 1, 999)} {total}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 20
        nums = [1 + next_random() % 6 for _ in range(n)]
        target = nums[next_random() % n]
        start = next_random() % n
        check = (check * 31 + f(nums, target, start)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
