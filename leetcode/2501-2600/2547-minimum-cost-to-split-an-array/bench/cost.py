# LeetCode #2547: Minimum Cost to Split an Array -- Python twin of
# bench/cost.kara: the ★ arm, the last subarray grown leftwards from each
# end with its trimmed length kept as it grows.


def min_cost(nums, k):
    n = len(nums)
    best = [0] * (n + 1)
    for end in range(1, n + 1):
        seen = [0] * n
        trimmed = 0
        least = None
        for start in range(end - 1, -1, -1):
            v = nums[start]
            seen[v] += 1
            if seen[v] == 2:
                trimmed += 2
            elif seen[v] > 2:
                trimmed += 1
            c = best[start] + k + trimmed
            if least is None or c < least:
                least = c
        best[end] = least
    return best[n]


seed = 2547


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


arrays = [[next_random() % 200 for _ in range(1000)] for _ in range(20)]
n = len(arrays)
check = 0
for p in range(10):
    start = check % n
    k = p * 3 + 1
    for i in range(n):
        a = min_cost(arrays[(start + i) % n], k)
        check = (check * 31 + a + p) % 1000000007
print(f"10 passes over 20 arrays of 1000 values: checksum {check}")
