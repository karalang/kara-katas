# LeetCode #2926: Maximum Balanced Subsequence Sum -- the Python mirror of
# the ★ arm (balanced.kara): a prefix-maximum Fenwick tree over the
# ranks of the keys nums[i] - i.
from bisect import bisect_right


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
    seed = 2926

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{max_balanced_subsequence_sum([3, 3, 5, 6])} {max_balanced_subsequence_sum([5, -1, -3, 8])} {max_balanced_subsequence_sum([-2, -1])}")
    print(f"{max_balanced_subsequence_sum([1000000000] * 100000)} {max_balanced_subsequence_sum([-1000000000] * 100000)}")
    check = 0
    for c in range(2003):
        n = 1 + next_random() % 300 if c < 2000 else 100000
        top = [10, 1000, 1000000000][next_random() % 3]
        slope = next_random() % 3
        nums = []
        for i in range(n):
            hi = next_random()
            x = (hi * 32768 + next_random()) % (2 * top + 1) - top
            nums.append(min(x + slope * i, 1000000000))
        best = max_balanced_subsequence_sum(nums)
        check = (check * 31 + best % 1000000007 + 1000000007) % 1000000007
    print(f"2003 random arrays: checksum {check}")


main()
