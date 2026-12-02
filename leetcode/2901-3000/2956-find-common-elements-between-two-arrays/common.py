# LeetCode #2956: Find Common Elements Between Two Arrays -- mirror of
# common.kara (★): each array made a set, and the other's numbers counted
# by membership.


def find_intersection_values(nums1, nums2):
    in1 = set(nums1)
    in2 = set(nums2)
    return [sum(1 for x in nums1 if x in in2), sum(1 for x in nums2 if x in in1)]


seed = 2956


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fmt(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{fmt(find_intersection_values([2, 3, 2], [1, 2]))} {fmt(find_intersection_values([4, 3, 2, 3, 1], [2, 2, 5, 2, 3, 6]))} {fmt(find_intersection_values([3, 4, 2, 3], [1, 5]))}")
    low = list(range(1, 101))
    high = [min(x, 100) for x in range(51, 151)]
    print(f"{fmt(find_intersection_values(low, high))} {fmt(find_intersection_values(high, high))}")
    total = 0
    check = 0
    for _ in range(20000):
        top = [5, 30, 100][next_random() % 3]
        n = 1 + next_random() % 100
        m = 1 + next_random() % 100
        a = [1 + next_random() % top for _ in range(n)]
        b = [1 + next_random() % top for _ in range(m)]
        found = find_intersection_values(a, b)
        total += found[0] + found[1]
        check = ((check * 31 + found[0]) * 31 + found[1]) % 1000000007
    print(f"20000 random cases: {total} found, checksum {check}")


main()
