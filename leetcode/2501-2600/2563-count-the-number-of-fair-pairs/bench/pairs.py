# LeetCode #2563 bench, Python: the ★ arm (sort, then two binary searches
# over the numbers after each one) over 300 arrays of 2000 numbers, 10
# passes.
from bisect import bisect_left, bisect_right


def count_fair_pairs(nums, lower, upper):
    s = sorted(nums)
    count = 0
    for i in range(len(s)):
        count += bisect_right(s, upper - s[i], i + 1) - bisect_left(s, lower - s[i], i + 1)
    return count


seed = 2563


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    return next_random() * 32768 + next_random()


arrays = [[wide_random() % 2000000001 - 1000000000 for _ in range(2000)] for _ in range(300)]
n = len(arrays)
check = 0
for p in range(10):
    for arr in arrays:
        arr[next_random() % 2000] += p
    start = check % n
    for i in range(n):
        a = wide_random() % 2000000001 - 1000000000
        b = wide_random() % 2000000001 - 1000000000
        v = count_fair_pairs(arrays[(start + i) % n], min(a, b), max(a, b))
        check = (check * 31 + v + p) % 1000000007
print(f"10 passes over 300 arrays of 2000 numbers: checksum {check}")
