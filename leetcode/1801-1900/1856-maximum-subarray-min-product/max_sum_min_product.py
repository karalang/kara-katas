# LeetCode #1856: Maximum Subarray Min-Product -- the ★ arm in Python


def max_sum_min_product(nums):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    left = [-1] * n
    right = [n] * n
    stack = []
    for i in range(n):
        while stack and nums[stack[-1]] >= nums[i]:
            stack.pop()
        if stack:
            left[i] = stack[-1]
        stack.append(i)
    stack.clear()
    for i in range(n - 1, -1, -1):
        while stack and nums[stack[-1]] >= nums[i]:
            stack.pop()
        if stack:
            right[i] = stack[-1]
        stack.append(i)
    best = 0
    for i in range(n):
        best = max(best, nums[i] * (prefix[right[i]] - prefix[left[i] + 1]))
    return best % 1000000007


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


def main():
    global seed
    print(f"{max_sum_min_product([1, 2, 3, 2])} {max_sum_min_product([2, 3, 3, 1, 2])} {max_sum_min_product([3, 1, 5, 6, 4, 2])}")
    print(f"{max_sum_min_product([7])} {max_sum_min_product([4, 4, 4, 4])} {max_sum_min_product([1, 2, 3, 4, 5])} {max_sum_min_product([5, 4, 3, 2, 1])} {max_sum_min_product([9, 9, 1, 9, 9])} {max_sum_min_product([1, 1, 100, 1, 1])}")
    top = [10000000] * 92000
    seed = 1856
    wide = [1 + wide_random() % 10000000 for _ in range(100000)]
    rising = list(range(1, 100001))
    print(f"the most: {max_sum_min_product(top)} {max_sum_min_product(wide)} {max_sum_min_product(rising)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        nums = [1 + next_random() % 10 for _ in range(n)]
        check = (check * 31 + max_sum_min_product(nums)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
