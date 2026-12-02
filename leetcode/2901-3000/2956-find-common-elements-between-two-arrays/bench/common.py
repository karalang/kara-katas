# LeetCode #2956: Find Common Elements Between Two Arrays -- Python mirror of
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


def main():
    count, rounds = 100000, 2
    cases = []
    for _ in range(count):
        a = [1 + next_random() % 100 for _ in range(100)]
        b = [1 + next_random() % 100 for _ in range(100)]
        cases.append((a, b))
    check = 0
    for rnd in range(rounds):
        for a, b in cases:
            found = find_intersection_values(a, b)
            check = ((check * 31 + found[0]) * 31 + found[1] + rnd) % 1000000007
    print(f"{count} pairs of 100 numbers, {rounds} rounds: checksum {check}")


main()
