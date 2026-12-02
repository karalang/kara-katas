# LeetCode #2541: Minimum Operations to Make Array Equal II -- Python
# mirror of the ★ arm (ops.kara): one pass over the differences.


def min_operations(nums1, nums2, k):
    if k == 0:
        return 0 if nums1 == nums2 else -1
    up = 0
    down = 0
    for a, b in zip(nums1, nums2):
        d = a - b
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


def case(n, top, k, balanced):
    nums2 = [wide_random() % top for _ in range(n)]
    if not balanced:
        return [wide_random() % top for _ in range(n)], nums2
    shifts = [next_random() % 7 - 3 for _ in range(n)]
    shifts[n - 1] -= sum(shifts)
    lift = 3 * n * k
    nums1 = [b + lift + k * s for b, s in zip(nums2, shifts)]
    return nums1, [b + lift for b in nums2]


def show(v):
    return "[" + ", ".join(map(str, v)) + "]"


fixed = [
    ([4, 3, 1, 4], [1, 3, 7, 1], 3),
    ([3, 8, 5, 2], [2, 4, 1, 6], 1),
    ([5, 5], [5, 5], 0),
    ([5, 6], [6, 5], 0),
    ([1, 2], [2, 2], 1),
    ([7], [7], 4),
    ([1000000000, 0], [0, 1000000000], 1),
    ([10, 0, 5], [4, 6, 5], 3),
]
for a, b, k in fixed:
    print(f"{show(a)} to {show(b)}, k = {k} -> {min_operations(a, b, k)}")
for count, most, top, kmax in [(2000, 6, 10, 4), (20, 1000, 400000000, 100001)]:
    possible = 0
    total = 0
    check = 0
    for t in range(count):
        n = next_random() % most + 1
        k = wide_random() % kmax
        a, b = case(n, top, k, t % 4 != 0)
        ans = min_operations(a, b, k)
        if ans >= 0:
            possible += 1
            total += ans
        check = (check * 31 + ans + 2) % 1000000007
    print(f"{count} cases of up to {most} values: {possible} possible, {total} operations, checksum {check}")
