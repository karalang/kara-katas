# LeetCode #2926: Maximum Balanced Subsequence Sum -- the bench's Python
# mirror (balanced.kara here): the ★ arm, a prefix-maximum Fenwick tree
# over the ranks of the keys nums[i] - i, over the same 30 arrays.
from bisect import bisect_right

seed = 2926


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def max_balanced_subsequence_sum(nums):
    n = len(nums)
    largest = max(nums)
    if largest <= 0:
        return largest
    keys = [nums[i] - i for i in range(n)]
    srt = sorted(set(keys))
    tree = [0] * (len(srt) + 1)
    best = 0
    for i in range(n):
        if nums[i] <= 0:
            continue
        rank = bisect_right(srt, keys[i])
        before = 0
        r = rank
        while r > 0:
            before = max(before, tree[r])
            r -= r & -r
        here = nums[i] + before
        best = max(best, here)
        w = rank
        while w < len(tree):
            tree[w] = max(tree[w], here)
            w += w & -w
    return best


def main():
    count, rounds, n = 30, 3, 100000
    cases = []
    for c in range(count):
        top = [1000, 1000000000][c % 2]
        slope = c % 3
        nums = []
        for i in range(n):
            hi = next_random()
            x = (hi * 32768 + next_random()) % (2 * top + 1) - top
            nums.append(min(x + slope * i, 1000000000))
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            best = max_balanced_subsequence_sum(nums)
            check = (check * 31 + best % 1000000007 + 1000000007 + rnd) % 1000000007
    print(f"{count} arrays of {n}, {rounds} rounds: checksum {check}")


main()
