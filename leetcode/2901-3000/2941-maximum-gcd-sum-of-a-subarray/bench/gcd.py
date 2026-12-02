# LeetCode #2941 bench -- mirror of gcd.kara: for each end, the runs of
# starts sharing a gcd, each with its earliest start.


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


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


def main():
    count, rounds = 20, 4
    cases = []
    for c in range(count):
        base = [1, 2, 6, 12][c % 4]
        nums = [base * (1 + next_random() % 30000) for _ in range(100000)]
        k = 1 + next_random() % 1000
        cases.append((nums, k))
    check = 0
    for rnd in range(rounds):
        for nums, k in cases:
            check = (check * 31 + max_gcd_sum(nums, k) % 1000000007 + rnd) % 1000000007
    print(f"{count} arrays of 100000, {rounds} rounds: checksum {check}")


main()
