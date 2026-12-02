# LeetCode #2547: Minimum Cost to Split an Array -- Python mirror of the
# ★ arm (cost.kara): the last subarray grown leftwards from each end, its
# trimmed length kept as it grows.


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


def wide_random():
    a = next_random()
    return a * 32768 + next_random()


fixed = [
    ([1, 2, 1, 2, 1, 3, 3], 2),
    ([1, 2, 1, 2, 1], 2),
    ([1, 2, 1, 2, 1], 5),
    ([0], 1),
    ([0, 0], 1),
    ([0, 0], 3),
    ([0, 1, 2, 3], 1000000000),
    ([2, 2, 2, 2, 2, 2], 1000000000),
]
for nums, k in fixed:
    print(f"[{', '.join(map(str, nums))}], k = {k} -> {min_cost(nums, k)}")
for count, most in [(2000, 8), (20, 200)]:
    total = 0
    check = 0
    for c in range(count):
        n = next_random() % most + 1
        k = wide_random() % 1000000000 + 1 if c % 5 == 4 else next_random() % 6 + 1
        nums = [next_random() % n for _ in range(n)]
        answer = min_cost(nums, k)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} cases of up to {most} values: total {total}, checksum {check}")
