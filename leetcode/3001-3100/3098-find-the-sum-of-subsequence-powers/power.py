# LeetCode #3098 -- the ★ arm's mirror: for each distinct gap d, the
# subsequences of length k with every neighbour at least d apart counted
# by a prefix-summed DP, the power-exactly-d count the difference of
# neighbouring thresholds.

MOD = 1000000007


def at_least(sorted_nums, k, d):
    n = len(sorted_nums)
    ways = [1] * n
    for _ in range(1, k):
        longer = [0] * n
        reach = 0
        prefix = 0
        for i in range(n):
            while reach < i and sorted_nums[i] - sorted_nums[reach] >= d:
                prefix = (prefix + ways[reach]) % MOD
                reach += 1
            longer[i] = prefix
        ways = longer
    total = 0
    for w in ways:
        total = (total + w) % MOD
    return total


def sum_of_powers(nums, k):
    s = sorted(nums)
    n = len(s)
    gaps = sorted(set(s[j] - s[i] for i in range(n) for j in range(i + 1, n)))
    total = 0
    above = 0
    for d in reversed(gaps):
        here = at_least(s, k, d)
        total = (total + d % MOD * ((here - above + MOD) % MOD)) % MOD
        above = here
    return total


seed = 3098


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{sum_of_powers([1, 2, 3, 4], 3)} {sum_of_powers([2, 2], 2)} {sum_of_powers([4, 3, -1], 2)}")
    wide = []
    for _ in range(30):
        high = next_random()
        low = next_random()
        wide.append((high * 32768 + low) % 200000001 - 100000000)
    print(f"{sum_of_powers(wide, 2)} {sum_of_powers(wide, 5)} {sum_of_powers(wide, 10)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random() % 9
        nums = [next_random() % 101 - 50 for _ in range(n)]
        k = 2 + next_random() % (n - 1)
        power = sum_of_powers(nums, k)
        total += power
        check = (check * 31 + power) % 1000000007
    print(f"2000 random arrays: power sum {total}, checksum {check}")


main()
