# LeetCode #1818: Minimum Absolute Sum Difference -- the ★ arm in Python
import bisect


def min_absolute_sum_diff(nums1, nums2):
    s = sorted(nums1)
    total = 0
    gain = 0
    for a, b in zip(nums1, nums2):
        diff = abs(a - b)
        total += diff
        at = bisect.bisect_left(s, b)
        if at < len(s):
            gain = max(gain, diff - (s[at] - b))
        if at > 0:
            gain = max(gain, diff - (b - s[at - 1]))
    return (total - gain) % 1000000007


seed = 1818


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


f = min_absolute_sum_diff
print(f([1, 7, 5], [2, 3, 5]), f([2, 4, 6, 8, 10], [2, 4, 6, 8, 10]), f([1, 10, 4, 4, 2, 7], [9, 3, 5, 1, 7, 4]))
print(f([5], [3]), f([4, 4, 4], [1, 9, 4]), f([1, 50, 100], [49, 2, 51]), f([3, 7], [5, 5]))
n = 100000
print(f"the most: {f([1] * n, [100000] * n)} {f(list(range(1, n + 1)), list(range(n, 0, -1)))}")
check = 0
for _ in range(3000):
    ln = 1 + next_random() % 12
    a = []
    b = []
    for _ in range(ln):
        a.append(1 + next_random() % 20)
        b.append(1 + next_random() % 20)
    check = (check * 31 + f(a, b)) % 1000000007
print(f"3000 random cases: checksum {check}")
