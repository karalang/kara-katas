# LeetCode #1885: Count Pairs in Two Arrays -- the bench in Python: the same
# ★ algorithm and workload as count_pairs.kara.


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


seed = 1885


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for _ in range(20):
        a = [1 + next_random() % 100000 for _ in range(100000)]
        b = [1 + next_random() % 100000 for _ in range(100000)]
        cases.append((a, b))
    check = 0
    for call in range(200):
        a, b = cases[(check * 7 + call) % 20]
        check = (check * 31 + count_pairs(a, b)) % 1000000007
    print(f"200 calls: checksum {check}")


main()
