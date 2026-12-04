# LeetCode #1818: Minimum Absolute Sum Difference -- the bench in Python:
# the ★ arm over 100 calls on runs of 50000 to 99999 positions cut from two
# lists of 10^5 values from 1 to 10^5, built once, each run's length drawn
# from the checksum so far.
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


a = []
b = []
for _ in range(100000):
    a.append(1 + (next_random() * 32768 + next_random()) % 100000)
    b.append(1 + (next_random() * 32768 + next_random()) % 100000)
check = 0
for call in range(100):
    n = 50000 + (check + call) % 50000
    check = (check * 31 + min_absolute_sum_diff(a[:n], b[:n])) % 1000000007
print(f"100 calls: checksum {check}")
