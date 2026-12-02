# LeetCode #1856: Maximum Subarray Min-Product -- the bench in Python: the
# ★ arm over 100 calls on 20 lists of 10^5 numbers up to 10^7, built once,
# each call's list drawn from the checksum so far. Each call is handed the
# list itself, not a copy.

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


seed = 1856


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


lists = [[1 + wide_random() % 10000000 for _ in range(100000)] for _ in range(20)]
check = 0
for call in range(100):
    check = (check * 31 + max_sum_min_product(lists[(check * 7 + call) % 20])) % 1000000007
print(f"100 calls: checksum {check}")
