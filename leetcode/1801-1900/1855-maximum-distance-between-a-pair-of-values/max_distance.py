# LeetCode #1855: Maximum Distance Between a Pair of Values -- the ★ arm in
# Python


def max_distance(nums1, nums2):
    best = 0
    i = 0
    j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] > nums2[j]:
            i += 1
        else:
            best = max(best, j - i)
            j += 1
    return best


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def falling(n, top, step):
    v = []
    at = top
    for _ in range(n):
        at = max(at - next_random() % step, 1)
        v.append(at)
    return v


def main():
    global seed
    print(f"{max_distance([55, 30, 5, 4, 2], [100, 20, 10, 10, 5])} {max_distance([2, 2, 2], [10, 10, 1])} {max_distance([30, 29, 19, 5], [25, 25, 25, 25, 25])}")
    print(f"{max_distance([5, 4], [3, 2])} {max_distance([1], [1])} {max_distance([3, 2, 1], [9])} {max_distance([7, 7, 7, 7], [7, 7, 7, 7])} {max_distance([1, 1], [5, 4, 3, 2, 1])} {max_distance([9, 6, 3], [9, 6, 3])}")
    seed = 1855
    slow1 = falling(100000, 100000, 2)
    slow2 = falling(100000, 100000, 2)
    fast1 = falling(100000, 100000, 5)
    fast2 = falling(100000, 100000, 3)
    ones = [1] * 100000
    tops = [100000] * 100000
    print(f"the most: {max_distance(slow1, slow2)} {max_distance(fast1, fast2)} {max_distance(ones, tops)}")
    check = 0
    for _ in range(3000):
        n1 = 1 + next_random() % 12
        top1 = 1 + next_random() % 12
        a = falling(n1, top1, 3)
        n2 = 1 + next_random() % 12
        top2 = 1 + next_random() % 12
        b = falling(n2, top2, 3)
        check = (check * 31 + max_distance(a, b)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
