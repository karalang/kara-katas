# LeetCode #3077 -- the ★ arm's mirror: one pass, for every j the best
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
    seed = 3077

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def random_value(top):
        hi = nr()
        lo = nr()
        size = (hi * 32768 + lo) % (top + 1)
        return size if nr() % 2 == 0 else -size

    print(f"{maximum_strength([1, 2, 3, -1, 2], 3)} {maximum_strength([12, -2, -2, -2, -2], 5)} {maximum_strength([-1, -2, -3], 1)}")
    wide = [random_value(1000000000) for _ in range(10000)]
    narrow = [random_value(1000000000) for _ in range(1000)]
    low = [-1000000000] * 1000
    print(f"{maximum_strength(wide, 1)} {maximum_strength(narrow, 999)} {maximum_strength(low, 999)}")
    total = 0
    check = 0
    for _ in range(3000):
        top = [3, 20, 1000000000][nr() % 3]
        n = 1 + nr() % 12
        nums = [random_value(top) for _ in range(n)]
        k = 1 + 2 * (nr() % ((n + 1) // 2))
        s = maximum_strength(nums, k)
        total += s
        check = (check * 31 + s % 1000000007 + 1000000007) % 1000000007
    print(f"3000 random cases: strength sum {total}, checksum {check}")


main()
