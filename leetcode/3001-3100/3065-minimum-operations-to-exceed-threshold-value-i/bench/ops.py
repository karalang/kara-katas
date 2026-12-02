# LeetCode #3065 -- the bench twin of ops.kara: the count of values below
# k, each array asked again every round with k raised by 1000.


def min_operations(nums, k):
    return sum(1 for v in nums if v < k)


seed = 3065


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size, rounds = 20000, 50, 20
    cases = []
    ks = []
    for _ in range(count):
        nums = []
        for _ in range(size):
            hi = nr()
            nums.append(1 + (hi * 32768 + nr()) % 1000000)
        cases.append(nums)
        ks.append(1 + nr() % 980000)
    check = 0
    for rnd in range(rounds):
        for c in range(count):
            ops = min_operations(cases[c], ks[c] + rnd * 1000)
            check = (check * 31 + ops + rnd) % 1000000007
    print(f"{count} arrays of {size} values, {rounds} rounds: checksum {check}")


main()
