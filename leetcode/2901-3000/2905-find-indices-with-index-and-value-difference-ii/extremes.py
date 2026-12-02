# LeetCode #2905: Find Indices With Index and Value Difference II -- the
# Python mirror of the ★ arm (extremes.kara): one sweep, keeping where
# the smallest and largest number of the growing prefix are.


def find_indices(nums, index_difference, value_difference):
    low = high = 0
    for j in range(index_difference, len(nums)):
        i = j - index_difference
        if nums[i] < nums[low]:
            low = i
        if nums[i] > nums[high]:
            high = i
        if nums[j] - nums[low] >= value_difference:
            return [low, j]
        if nums[high] - nums[j] >= value_difference:
            return [high, j]
    return [-1, -1]


seed = 2905


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def judge(nums, d, v, got):
    n = len(nums)
    exists = False
    low, high = float("inf"), float("-inf")
    for j in range(d, n):
        low = min(low, nums[j - d])
        high = max(high, nums[j - d])
        if nums[j] - low >= v or high - nums[j] >= v:
            exists = True
    if len(got) != 2:
        return "malformed"
    i, j = got
    if i == -1 and j == -1:
        return "missed" if exists else "none"
    works = 0 <= i < n and 0 <= j < n and abs(i - j) >= d and abs(nums[i] - nums[j]) >= v
    return "found" if works else "wrong"


def main():
    examples = [([5, 1, 4, 1], 2, 4), ([2, 1], 0, 0), ([1, 2, 3], 2, 4)]
    print(" ".join(judge(nums, d, v, find_indices(nums, d, v)) for nums, d, v in examples))
    rising = [i * 10000 for i in range(100000)]
    gaps = [(99999, 999990000), (99999, 999990001), (100000, 0), (50000, 1000000000)]
    print(" ".join(judge(rising, d, v, find_indices(rising, d, v)) for d, v in gaps))
    tally = {}
    for c in range(3005):
        n = next_random() % 1000 + 1 if c < 3000 else 100000
        top = 1 + next_random() % 1000000000
        nums = [(next_random() * 32768 + next_random()) % top for _ in range(n)]
        d = next_random() % (n + 1)
        v = (next_random() * 32768 + next_random()) % (top + 1)
        verdict = judge(nums, d, v, find_indices(nums, d, v))
        tally[verdict] = tally.get(verdict, 0) + 1
    print("3005 random cases: " + ", ".join(f"{k} {tally[k]}" for k in sorted(tally)))


main()
