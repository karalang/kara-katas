# LeetCode #2560 bench, Python: the ★ arm (a binary search on the
# capability, each test a greedy count) over 20 streets of 20000 houses,
# 3 passes.


def robs(nums, cap):
    count = 0
    i = 0
    n = len(nums)
    while i < n:
        if nums[i] <= cap:
            count += 1
            i += 2
        else:
            i += 1
    return count


def min_capability(nums, k):
    lo, hi = min(nums), max(nums)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if robs(nums, mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo


seed = 2560


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    a = next_random()
    return a * 32768 + next_random()


streets = [[wide_random() % 1000000000 + 1 for _ in range(20000)] for _ in range(20)]
n = len(streets)
check = 0
for p in range(3):
    start = check % n
    k = 2000 + p * 3000
    for i in range(n):
        a = min_capability(streets[(start + i) % n], k)
        check = (check * 31 + a + p) % 1000000007
print(f"3 passes over 20 streets of 20000 houses: checksum {check}")
