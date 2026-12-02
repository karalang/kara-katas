# LeetCode #3077 bench -- the ★ arm: one pass, for every j the best
# strength with the jth subarray ending at the current value and ending
# anywhere so far.

NONE = -(2 ** 63) // 2


def maximum_strength(nums, k):
    open_ = [NONE] * (k + 1)
    best = [NONE] * (k + 1)
    best[0] = 0
    for x in nums:
        for j in range(k, 0, -1):
            weight = k - j + 1 if j % 2 == 1 else j - k - 1
            open_[j] = max(open_[j], best[j - 1]) + weight * x
            best[j] = max(best[j], open_[j])
    return best[k]


def main():
    count, size, k, rounds = 10, 10000, 99, 2
    seed = 3077

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        nums = []
        for _ in range(size):
            hi = nr()
            lo = nr()
            magnitude = (hi * 32768 + lo) % 1000000001
            nums.append(magnitude if nr() % 2 == 0 else -magnitude)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + maximum_strength(nums, k) % 1000000007 + rnd) % 1000000007
    print(f"{count} cases of {size} values with k = {k}, {rounds} rounds: checksum {check}")


main()
