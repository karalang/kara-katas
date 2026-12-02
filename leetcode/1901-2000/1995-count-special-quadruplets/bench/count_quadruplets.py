# LeetCode #1995: Count Special Quadruplets -- bench, the ★ arm in Python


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


seed = 1995


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = []
    for _ in range(10):
        lists.append([1 + next_random() % 30 for _ in range(50)])
    check = 0
    for _ in range(30000):
        check = (check * 31 + count_quadruplets(lists[check % 10])) % 1000000007
    print(f"30000 calls: checksum {check}")


main()
