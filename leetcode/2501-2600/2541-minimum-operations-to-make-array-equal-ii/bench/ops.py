# LeetCode #2541: Minimum Operations to Make Array Equal II -- Python twin
# of bench/ops.kara: the ★ arm, one pass over the differences.


def min_operations(nums1, nums2, k):
    if k == 0:
        return 0 if nums1 == nums2 else -1
    up = 0
    down = 0
    for i in range(len(nums1)):
        d = nums1[i] - nums2[i]
        if d % k != 0:
            return -1
        if d > 0:
            down += d // k
        else:
            up += -d // k
    return down if up == down else -1


seed = 2541


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    x = next_random()
    return x * 32768 + next_random()


cases = []
for _ in range(40):
    k = wide_random() % 100000 + 1
    nums1 = []
    nums2 = []
    shift = 0
    for i in range(100000):
        target = wide_random() % 400000000
        shift = next_random() % 7 - 3 if i % 2 == 0 else -shift
        nums1.append(target + 3 * k + shift * k)
        nums2.append(target + 3 * k)
    cases.append((nums1, nums2, k))
check = 0
for p in range(10):
    start = check % 40
    for i in range(40):
        nums1, nums2, k = cases[(start + i) % 40]
        check = (check * 131 + min_operations(nums1, nums2, k) + p) % 1000000007
print(f"10 passes over 40 cases of 100000 values: checksum {check}")
