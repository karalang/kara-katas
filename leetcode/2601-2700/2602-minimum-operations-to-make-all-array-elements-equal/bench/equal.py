# LeetCode #2602: Minimum Operations to Make All Array Elements Equal --
# the ★ arm in Python, benched: the same sort, prefix sums and binary
# search (bisect), and the same workload as equal.kara.

from bisect import bisect_left


def min_operations(nums, queries):
    s = sorted(nums)
    n = len(s)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + s[i]
    answers = []
    for q in queries:
        k = bisect_left(s, q)
        answers.append((k * q - prefix[k]) + ((prefix[n] - prefix[k]) - (n - k) * q))
    return answers


seed = 2602


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    return hi * 32768 + next_random()


def main():
    nums = [wide() % 1000000000 + 1 for _ in range(100000)]
    check = 0
    for pass_ in range(200):
        for _ in range(10):
            i = wide() % 100000
            nums[i] = wide() % 1000000000 + 1
        queries = [wide() % 1000000000 + 1 for _ in range(1000)]
        for answer in min_operations(nums, queries):
            check = (check * 31 + answer % 1000000007 + pass_) % 1000000007
    print(f"200 passes over 100000 numbers, 1000 queries each: checksum {check}")


main()
