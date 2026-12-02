# LeetCode #2941: Maximum GCD-Sum of a Subarray -- mirror of gcd.kara
# (★): for each end, the runs of starts sharing a gcd, each with its
# earliest start, the longest subarray for that gcd.
from math import gcd


def max_gcd_sum(nums, k):
    n = len(nums)
    before = [0] * (n + 1)
    for i in range(n):
        before[i + 1] = before[i] + nums[i]
    best = 0
    runs = []
    for r in range(n):
        nxt = []
        for g, start in runs:
            h = gcd(g, nums[r])
            if nxt and nxt[-1][0] == h:
                continue
            nxt.append((h, start))
        if not nxt or nxt[-1][0] != nums[r]:
            nxt.append((nums[r], r))
        runs = nxt
        for g, start in runs:
            if r - start + 1 >= k:
                best = max(best, (before[r + 1] - before[start]) * g)
    return best


seed = 2941


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_nums(n, spread):
    base = [1, 2, 3, 6, 12][next_random() % 5]
    return [min(base * (1 + next_random() % spread), 1000000) for _ in range(n)]


def main():
    print(f"{max_gcd_sum([2, 1, 4, 4, 4, 2], 2)} {max_gcd_sum([7, 3, 9, 4], 1)}")
    tops = [1000000] * 100000
    wide = random_nums(100000, 100000)
    print(f"{max_gcd_sum(tops, 1)} {max_gcd_sum(wide, 50000)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 80
        spread = [3, 20, 100000][next_random() % 3]
        nums = random_nums(n, spread)
        k = 1 + next_random() % n
        check = (check * 31 + max_gcd_sum(nums, k) % 1000000007) % 1000000007
    print(f"3000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
