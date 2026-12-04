# LeetCode #1458 bench in Python: the ★ arm (the table of the best dot
# product over each pair of prefixes, filled row by row) on the same 200
# pairs of 500 values.
INT_MIN = -(2**31)


def max_dot_product(nums1, nums2):
    n = len(nums1)
    m = len(nums2)
    best = [[INT_MIN] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            pair = nums1[i - 1] * nums2[j - 1]
            with_ = pair + max(best[i - 1][j - 1], 0)
            best[i][j] = max(with_, best[i - 1][j], best[i][j - 1])
    return best[n][m]


seed = 1458


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    pairs = []
    for _ in range(200):
        a = [next_random() % 2001 - 1000 for _ in range(500)]
        b = [next_random() % 2001 - 1000 for _ in range(500)]
        pairs.append((a, b))
    check = 0
    for p in range(200):
        a = list(pairs[p][0])
        b = pairs[p][1]
        a[check % 500] = check % 2001 - 1000
        best = max_dot_product(a, b)
        check = (check * 31 + best + 1000000000) % 1000000007
    print(f"200 pairs of 500 values: checksum {check}")


main()
