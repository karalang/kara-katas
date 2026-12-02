# LeetCode #3065 -- the ★ arm's mirror: the count of values below k.


def min_operations(nums, k):
    return sum(1 for v in nums if v < k)


seed = 3065


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    ex1 = min_operations([2, 11, 10, 1, 3], 10)
    ex2 = min_operations([1, 1, 2, 4, 9], 1)
    ex3 = min_operations([1, 1, 2, 4, 9], 9)
    print(f"{ex1} {ex2} {ex3}")
    rising = list(range(1, 50)) + [1000000000]
    falling = rising[::-1]
    print(f"{min_operations(rising, 1000000000)} {min_operations(falling, 1)}")
    total = 0
    check = 0
    for _ in range(20000):
        top = [5, 100, 1000000000][nr() % 3]
        n = 1 + nr() % 50
        nums = []
        for _ in range(n):
            hi = nr()
            nums.append(1 + (hi * 32768 + nr()) % top)
        hi = nr()
        k = 1 + (hi * 32768 + nr()) % top
        if all(v < k for v in nums):
            nums.append(k)
        ops = min_operations(nums, k)
        total += ops
        check = (check * 31 + ops) % 1000000007
    print(f"20000 random lists: {total} operations, checksum {check}")


main()
