# LeetCode #1959 bench: ten lists of 200 random counts up to 10^6 built
# once, then 400 calls of the ★ arm, each on the list and with the 1 to 25
# resizes the checksum so far picks.


def min_space_wasted_k_resizing(nums, k):
    # `best[j][i]` is the least waste over the first `i` times in `j`
    # stretches, the last stretch grown backward with its largest and sum
    n = len(nums)
    unreachable = 2**63 - 1
    best = [[unreachable] * (n + 1) for _ in range(k + 2)]
    best[0][0] = 0
    for j in range(1, k + 2):
        prev = best[j - 1]
        row = best[j]
        for i in range(1, n + 1):
            largest = 0
            s = 0
            l = i
            while l > 0:
                l -= 1
                if nums[l] > largest:
                    largest = nums[l]
                s += nums[l]
                if prev[l] != unreachable:
                    w = prev[l] + largest * (i - l) - s
                    if w < row[i]:
                        row[i] = w
    return min(best[j][n] for j in range(1, k + 2))


seed = 1959


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


lists = []
for _ in range(10):
    nums = []
    for _ in range(200):
        a = next_random()
        b = next_random()
        nums.append(1 + (a * 32768 + b) % 1000000)
    lists.append(nums)
check = 0
for _ in range(400):
    k = 1 + check % 25
    check = (check * 31 + min_space_wasted_k_resizing(lists[check % 10], k)) % 1000000007
print(f"400 calls: checksum {check}")
