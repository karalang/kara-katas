# LeetCode #2903: Find Indices With Index and Value Difference I -- the
# Python mirror of the ★ arm (indices.kara): every pair tried, `i` first,
# and the first pair far enough apart in index and value returned.


def find_indices(nums, index_difference, value_difference):
    for i in range(len(nums)):
        for j in range(i + index_difference, len(nums)):
            if abs(nums[i] - nums[j]) >= value_difference:
                return [i, j]
    return [-1, -1]


seed = 2903


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def judge(nums, d, v, got):
    n = len(nums)
    exists = any(abs(i - j) >= d and abs(nums[i] - nums[j]) >= v for i in range(n) for j in range(n))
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
    rising = list(range(100))
    print(" ".join(judge(rising, d, v, find_indices(rising, d, v)) for d, v in [(99, 99), (99, 100), (100, 0), (50, 50)]))
    tally = {}
    for _ in range(20000):
        n = next_random() % 100 + 1
        nums = [next_random() % 51 for _ in range(n)]
        d = next_random() % (n + 1)
        v = next_random() % 51
        verdict = judge(nums, d, v, find_indices(nums, d, v))
        tally[verdict] = tally.get(verdict, 0) + 1
    print("20000 random cases: " + ", ".join(f"{k} {tally[k]}" for k in sorted(tally)))


main()
