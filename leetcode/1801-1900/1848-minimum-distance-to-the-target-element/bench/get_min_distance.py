# LeetCode #1848: Minimum Distance to the Target Element -- the bench in
# Python: the ★ arm over 2 * 10^6 calls on one list of 1000 numbers from 1
# to 100, built once, each call's target and start drawn from the checksum
# so far. Each call is handed the list itself, not a copy.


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


nums = [1 + next_random() % 100 for _ in range(1000)]
check = 0
for call in range(2000000):
    target = nums[(check * 7 + call) % 1000]
    start = (check + call * 13) % 1000
    check = (check * 31 + get_min_distance(nums, target, start)) % 1000000007
print(f"2000000 calls: checksum {check}")
