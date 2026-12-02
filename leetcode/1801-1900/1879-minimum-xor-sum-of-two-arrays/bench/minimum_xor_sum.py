# LeetCode #1879: Minimum XOR Sum of Two Arrays -- the bench in Python: the
# same ★ algorithm and workload as minimum_xor_sum.kara.


def minimum_xor_sum(nums1, nums2):
    n = len(nums1)
    full = 1 << n
    best = [float("inf")] * full
    best[0] = 0
    for mask in range(1, full):
        i = bin(mask).count("1") - 1
        for j in range(n):
            if mask & (1 << j):
                best[mask] = min(best[mask], best[mask ^ (1 << j)] + (nums1[i] ^ nums2[j]))
    return best[full - 1]


seed = 1879


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lefts = []
    rights = []
    for _ in range(50):
        a = []
        b = []
        for _ in range(14):
            a.append(next_random() % 10000001)
            b.append(next_random() % 10000001)
        lefts.append(a)
        rights.append(b)
    check = 0
    for call in range(400):
        k = (check * 7 + call) % 50
        check = (check * 31 + minimum_xor_sum(lefts[k], rights[k])) % 1000000007
    print(f"400 calls: checksum {check}")


main()
