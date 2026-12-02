# LeetCode #3098 bench -- the ★ arm's mirror: for each distinct gap d, the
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
    count, size = 30, 50
    cases = []
    for c in range(count):
        nums = []
        for _ in range(size):
            high = next_random()
            low = next_random()
            nums.append((high * 32768 + low) % 200000001 - 100000000)
        cases.append((nums, 2 + c))
    check = 0
    for nums, k in cases:
        check = (check * 31 + sum_of_powers(nums, k)) % 1000000007
    print(f"{count} arrays of {size} values: checksum {check}")


main()
