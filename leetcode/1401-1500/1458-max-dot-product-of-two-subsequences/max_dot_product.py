# LeetCode #1458 Max Dot Product of Two Subsequences: a mirror of
# max_dot_product.kara.
INT_MIN = -(2**31)


def max_dot_product(nums1, nums2):
    n = len(nums1)
    m = len(nums2)
    # best[i][j]: the largest dot product of non-empty subsequences of the
    # first i values of nums1 and the first j of nums2, INT_MIN while there
    # is none
    best = [[INT_MIN] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            pair = nums1[i - 1] * nums2[j - 1]
            with_ = pair + max(best[i - 1][j - 1], 0)
            best[i][j] = max(with_, best[i - 1][j], best[i][j - 1])
    return best[n][m]


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(n, top):
    return [next_random() % (2 * top + 1) - top for _ in range(n)]


def main():
    global seed
    f = max_dot_product
    e1 = f([2, 1, -2, 5], [3, 0, -6])
    e2 = f([3, -2], [2, -6, 7])
    e3 = f([-1, -1], [1, 1])
    e4 = f([-7], [3])
    e5 = f([-3, -1, -4], [2, 5, 1])
    high = [1000] * 500
    low = [-1000] * 500
    print(f"{e1} {e2} {e3} {e4} {e5} {f(high, low)} {f(high, high)}")
    seed = 1458
    a = draw(500, 1000)
    b = draw(500, 1000)
    print(f"500 and 500: {f(a, b)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 60
        m = 1 + next_random() % 60
        top = next_random() % 1001
        got = f(draw(n, top), draw(m, top))
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random pairs: total {total}, checksum {check}")


main()
