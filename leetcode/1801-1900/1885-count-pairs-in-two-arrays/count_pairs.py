# LeetCode #1885: Count Pairs in Two Arrays -- the ★ arm in Python


def count_pairs(nums1, nums2):
    d = sorted(a - b for a, b in zip(nums1, nums2))
    lo = 0
    hi = len(d) - 1
    count = 0
    while lo < hi:
        if d[lo] + d[hi] > 0:
            count += hi - lo
            hi -= 1
        else:
            lo += 1
    return count


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{count_pairs([2, 1, 2, 1], [1, 2, 1, 2])} {count_pairs([1, 10, 6, 2], [1, 4, 1, 5])}")
    a = count_pairs([5], [1])
    b = count_pairs([3, 1], [1, 3])
    c = count_pairs([3, 2], [1, 3])
    e = count_pairs([3, 1], [2, 3])
    f = count_pairs([5, 6, 7, 8], [1, 1, 1, 1])
    g = count_pairs([1, 1, 1, 1], [5, 6, 7, 8])
    h = count_pairs([4, 4, 4], [4, 4, 4])
    print(f"{a} {b} {c} {e} {f} {g} {h}")
    seed = 1885
    x = [1 + next_random() % 100000 for _ in range(100000)]
    y = [1 + next_random() % 100000 for _ in range(100000)]
    r = count_pairs(x, y)
    al = count_pairs([100000] * 100000, [1] * 100000)
    s = count_pairs([2 + i % 2 for i in range(100000)], [3 - i % 2 for i in range(100000)])
    print(f"the most: {r} {al} {s}")
    check = 0
    none = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        p = [1 + next_random() % 6 for _ in range(n)]
        q = [1 + next_random() % 6 for _ in range(n)]
        k = count_pairs(p, q)
        if k == 0:
            none += 1
        check = (check * 31 + k) % 1000000007
    print(f"3000 random cases: {none} with no pair, checksum {check}")


main()
