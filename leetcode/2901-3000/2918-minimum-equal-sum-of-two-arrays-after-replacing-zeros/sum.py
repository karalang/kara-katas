# LeetCode #2918: Minimum Equal Sum of Two Arrays After Replacing Zeros
# -- the Python mirror of the ★ arm (sum.kara): each array's smallest sum
# is its sum plus its zeros.


def min_sum(nums1, nums2):
    low1 = zeros1 = 0
    for x in nums1:
        low1 += x
        if x == 0:
            low1 += 1
            zeros1 += 1
    low2 = zeros2 = 0
    for x in nums2:
        low2 += x
        if x == 0:
            low2 += 1
            zeros2 += 1
    if low1 < low2 and zeros1 == 0 or low2 < low1 and zeros2 == 0:
        return -1
    return max(low1, low2)


def main():
    seed = 2918

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def random_array(n, top, zero_odds):
        return [0 if zero_odds > 0 and next_random() % zero_odds == 0 else 1 + next_random() % top for _ in range(n)]

    print(f"{min_sum([3, 2, 0, 1, 0], [6, 5, 0])} {min_sum([2, 0, 2, 0], [1, 4])}")
    print(min_sum([1000000] * 100000, [0] * 100000))
    bounds = [3, 50, 1000000]
    odds = [2, 5, 0]
    none = 0
    check = 0
    for _ in range(20000):
        n1 = 1 + next_random() % 100
        n2 = 1 + next_random() % 100
        top = bounds[next_random() % 3]
        z1 = odds[next_random() % 3]
        z2 = odds[next_random() % 3]
        nums1 = random_array(n1, top, z1)
        nums2 = random_array(n2, top, z2)
        answer = min_sum(nums1, nums2)
        if answer < 0:
            none += 1
        check = (check * 31 + answer + 1) % 1000000007
    print(f"20000 random pairs: {none} with no equal sum, checksum {check}")


main()
