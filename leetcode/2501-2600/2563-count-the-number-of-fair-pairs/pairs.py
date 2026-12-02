# LeetCode #2563: Count the Number of Fair Pairs -- Python mirror of the
# ★ arm: sort, then for each i two binary searches over the numbers after
# it bound the partners with a fair sum.
from bisect import bisect_left, bisect_right


def count_fair_pairs(nums, lower, upper):
    s = sorted(nums)
    count = 0
    for i in range(len(s)):
        start = bisect_left(s, lower - s[i], i + 1)
        end = bisect_right(s, upper - s[i], i + 1)
        count += end - start
    return count


seed = 2563


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    return next_random() * 32768 + next_random()


fixed = [
    ([0, 1, 7, 4, 4, 5], 3, 6),
    ([1, 7, 9, 2, 5], 11, 11),
    ([5], 0, 100),
    ([-3, 3, 0, 0], 0, 0),
    ([1000000000, -1000000000, 1000000000], -1000000000, 1000000000),
    ([2, 2, 2, 2], 4, 4),
    ([-5, -4, -3], -100, -8),
]
for nums, lower, upper in fixed:
    print(f"[{', '.join(map(str, nums))}], [{lower}, {upper}] -> {count_fair_pairs(nums, lower, upper)}")
for count, most, top in [(2000, 12, 20), (20, 2000, 1000000000)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        nums = [wide_random() % (2 * top + 1) - top for _ in range(n)]
        a = wide_random() % (2 * top + 1) - top
        b = wide_random() % (2 * top + 1) - top
        answer = count_fair_pairs(nums, min(a, b), max(a, b))
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} cases of up to {most} numbers: total {total}, checksum {check}")
