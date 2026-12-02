# LeetCode #2560: House Robber IV -- Python mirror of the ★ arm
# (robber.kara): a binary search on the capability, each test a greedy
# count of the houses robbed as early as possible.


def robs(nums, cap):
    count = 0
    i = 0
    while i < len(nums):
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


fixed = [
    ([2, 3, 5, 9], 2),
    ([2, 7, 9, 3, 1], 2),
    ([4], 1),
    ([5, 1, 5], 2),
    ([1, 100, 1, 100, 1], 3),
    ([9, 8, 7, 6, 5, 4], 3),
    ([1000000000, 1, 1000000000], 1),
]
for nums, k in fixed:
    print(f"[{', '.join(map(str, nums))}], k = {k} -> {min_capability(nums, k)}")
for count, most, top in [(2000, 10, 20), (20, 300, 1000000000)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        k = next_random() % ((n + 1) // 2) + 1
        nums = [wide_random() % top + 1 for _ in range(n)]
        answer = min_capability(nums, k)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} cases of up to {most} houses: total {total}, checksum {check}")
