# LeetCode #2537 bench, Python: the ★ arm (a sliding window over a count
# of each value) over 40 arrays of 100000 values, 10 passes.


def count_good(nums, k):
    counts = {}
    pairs = 0
    left = 0
    good = 0
    for x in nums:
        c = counts.get(x, 0)
        pairs += c
        counts[x] = c + 1
        while pairs >= k:
            y = nums[left]
            counts[y] -= 1
            pairs -= counts[y]
            left += 1
        good += left
    return good


seed = 2537


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


cases = []
for _ in range(40):
    nums = [next_random() % 2000 + 1 for _ in range(100000)]
    k = (next_random() * 32768 + next_random()) % 200000 + 1
    cases.append((nums, k))
check = 0
for p in range(10):
    start = check % 40
    for i in range(40):
        nums, k = cases[(start + i) % 40]
        check = (check * 131 + count_good(nums, k) + p) % 1000000007
print(f"10 passes over 40 arrays of 100000 values: checksum {check}")
